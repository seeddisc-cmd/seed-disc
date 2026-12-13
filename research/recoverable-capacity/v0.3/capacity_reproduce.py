#!/usr/bin/env python3
"""Reproduce the paper's area-budget example with Python 3.10+ (standard library).

Run: python3 capacity_reproduce.py

Source: Seed Disc Capacity Model.xlsx, Git commit
38794cbe5a5090f86fcbdb137f644f3d8c3b5711, workbook blob
9b6e2b6657fac39913d67e849dad6e7a1a69c325. Inputs are analytical
hypotheses, not measurements. Fixture counts are alternative area relaxations.
"""

from dataclasses import dataclass, replace
from math import floor, pi


FACES = 2
DIAMETER_MM = 200
EDGE_RESERVE_MM = 3
FIXED_RESERVE = 0.10
TIER_SHARES = (0.28, 0.42, 0.30)
CAPTION_SHARES = (0.20, 0.40, 0.50)
COPIES = (2, 1, 1)
HEIGHT_FACTOR = 7
CELL_WIDTH_FACTOR = 0.85
ROW_PITCH_FACTOR = 1.80
PAGE_EQUIVALENT_CELLS = 2000
FIXTURES_MM = {
    'calendar': ((80, 50), (52, 36), (32, 24)),
    'geometry': ((70, 44), (46, 32), (28, 20)),
    'lever': ((66, 42), (48, 32), (30, 20)),
}


@dataclass(frozen=True)
class Scenario:
    name: str
    stroke_um: float
    gap_um: float
    unavailable: float
    utilization: float
    readout_floors_mm: tuple[float, float, float]


SCENARIOS = (
    Scenario('coarse', 100, 100, 0.15, 0.65, (2.00, 0.75, 0.350)),
    Scenario('finer', 35, 35, 0.08, 0.75, (2.00, 0.50, 0.245)),
    Scenario('specialist', 10, 10, 0.03, 0.85, (2.00, 0.30, 0.080)),
)


def usable_area_mm2(scenario):
    radius = DIAMETER_MM / 2 - EDGE_RESERVE_MM
    return (
        FACES * pi * radius**2 * (1 - FIXED_RESERVE)
        * (1 - scenario.unavailable) * scenario.utilization
    )


def evaluate(scenario, tier_shares=TIER_SHARES, *, height_factor=HEIGHT_FACTOR):
    area = usable_area_mm2(scenario)
    zones = tuple(share * area for share in tier_shares)
    feature_mm = max(scenario.stroke_um, scenario.gap_um) / 1000
    x_heights = tuple(
        max(readout, height_factor * feature_mm)
        for readout in scenario.readout_floors_mm
    )
    captions = tuple(
        floor(zone * caption_share / (
            CELL_WIDTH_FACTOR * ROW_PITCH_FACTOR * height**2 * copies
        ))
        for zone, caption_share, height, copies in zip(
            zones, CAPTION_SHARES, x_heights, COPIES
        )
    )
    tier_slots = {
        name: tuple(
            floor(zone / (width * height * copies))
            for zone, (width, height), copies in zip(zones, envelopes, COPIES)
        )
        for name, envelopes in FIXTURES_MM.items()
    }
    return {
        'area': area,
        'zones': zones,
        'heights': x_heights,
        'captions': captions,
        'tier_slots': tier_slots,
        'sets': {name: min(slots) for name, slots in tier_slots.items()},
    }


def shares_with_entry(entry):
    foundation, extended = TIER_SHARES[1:]
    return (
        entry,
        (1 - entry) * foundation / (foundation + extended),
        (1 - entry) * extended / (foundation + extended),
    )


def main():
    print('AREA BUDGET ONLY | nominal cells and candidate fixture sets')
    print('All areas are mm^2 and all x-heights are mm.')
    print('Cell and fixture views are alternatives, not additive.')
    print()
    print('scenario,usable_area,entry_area,foundation_area,extended_area,', end='')
    print('entry_height,foundation_height,extended_height,', end='')
    print('entry_cells,foundation_cells,extended_cells,total_cells,', end='')
    print('text_page_equivalents,calendar_sets,geometry_sets,lever_sets')
    for scenario in SCENARIOS:
        r = evaluate(scenario)
        total = sum(r['captions'])
        print(','.join([
            scenario.name, f"{r['area']:.6f}",
            *(f'{zone:.6f}' for zone in r['zones']),
            *(f'{height:.3f}' for height in r['heights']),
            *map(str, r['captions']), str(total),
            f'{total / PAGE_EQUIVALENT_CELLS:.3f}',
            *(str(r['sets'][name]) for name in FIXTURES_MM),
        ]))

    finer = SCENARIOS[1]
    r = evaluate(finer)
    print('\nFINER BASELINE | calendar entry,foundation,extended tier slots')
    print(','.join(map(str, r['tier_slots']['calendar'])))
    print('\nFINER SENSITIVITY | only stroke and gap varied together')
    print('stroke_and_gap_um,extended_x_height_mm,extended_caption_cells')
    for feature_um in (10, 25, 35, 50, 75, 100):
        alt = evaluate(replace(finer, stroke_um=feature_um, gap_um=feature_um))
        print(f"{feature_um},{alt['heights'][2]:.3f},{alt['captions'][2]}")

    print('\nFINER SENSITIVITY | entry share varied, remaining ratio fixed')
    print('entry_share,entry_area_mm2,calendar_candidate_sets')
    for entry_share in (0.20, 0.28, 0.35, 0.44, 0.50):
        alt = evaluate(finer, shares_with_entry(entry_share))
        print(f"{entry_share:.2f},{alt['zones'][0]:.6f},{alt['sets']['calendar']}")
    calendar_entry_area = FIXTURES_MM['calendar'][0][0] * FIXTURES_MM['calendar'][0][1]
    minimum_entry_for_two = 2 * COPIES[0] * calendar_entry_area / r['area']
    print(f'minimum_entry_share_for_two_entry_allocations,{minimum_entry_for_two:.9f}')

    print('\nMULTIPLIER SENSITIVITY | vary height factor only within each case')
    print('scenario,feature_um,height_factor,extended_x_height_mm,extended_cells,total_cells,calendar_area_bound')
    for scenario in SCENARIOS:
        for multiplier in (5, 7, 9):
            alt = evaluate(scenario, height_factor=multiplier)
            print(f"{scenario.name},{max(scenario.stroke_um, scenario.gap_um):g},"
                  f"{multiplier},{alt['heights'][2]:.3f},{alt['captions'][2]},"
                  f"{sum(alt['captions'])},{alt['sets']['calendar']}")



if __name__ == '__main__':
    main()
