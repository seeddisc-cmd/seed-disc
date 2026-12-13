#!/usr/bin/env python3
"""Independently check the nine multiplier rows using Decimal arithmetic.

Run alongside capacity_reproduce.py and capacity_results.txt. No third-party
packages are required. The placement bound remains analytical.
"""
from csv import DictReader
from decimal import Decimal as D, getcontext
from pathlib import Path
from subprocess import check_output
from sys import executable

getcontext().prec = 45
BASE = Path(__file__).resolve().parent
pi = D("3.141592653589793238462643383279502884197169399")
edge_area = 2 * pi * (100 - 3)**2
shares = tuple(map(D, ('.28', '.42', '.30')))
fractions = tuple(map(D, ('.20', '.40', '.50')))
copies = (2, 1, 1)
envelope_areas = (80*50, 52*36, 32*24)
assumptions = {
    'coarse': (100, '.15', '.65', ('2.00', '.75', '.350')),
    'finer': (35, '.08', '.75', ('2.00', '.50', '.245')),
    'specialist': (10, '.03', '.85', ('2.00', '.30', '.080')),
}
expected_baseline = {'coarse':11753, 'finer':76253, 'specialist':725731}

actual = check_output([executable, str(BASE/'capacity_reproduce.py')])
actual = actual.replace(b'\r\n', b'\n')
assert actual == (BASE/'capacity_results.txt').read_bytes().replace(b'\r\n', b'\n'), 'Saved output is stale'
_, sweep = actual.decode().split('MULTIPLIER SENSITIVITY | vary height factor only within each case\n', 1)
rows = list(DictReader(sweep.splitlines()))
assert len(rows) == 9
verified = set()
for row in rows:
    scenario, k = row['scenario'], int(row['height_factor'])
    assert k in (5,7,9) and (scenario,k) not in verified
    verified.add((scenario,k))
    feature, d, u, floors = assumptions[scenario]
    assert int(row['feature_um']) == feature
    area = edge_area * D('.90') * (1-D(d)) * D(u)
    xheight = tuple(max(D(floor), D(k*feature)/1000) for floor in floors)
    cells = tuple(int(area*s*t/(D('.85')*D('1.8')*h*h*r))
                  for s,t,h,r in zip(shares,fractions,xheight,copies))
    bound = min(int(area*s/(r*e)) for s,r,e in zip(shares,copies,envelope_areas))
    assert xheight[-1] == D(row['extended_x_height_mm'])
    assert cells[-1] == int(row['extended_cells'])
    assert sum(cells) == int(row['total_cells'])
    assert bound == int(row['calendar_area_bound']) == 1
    if k == 7:
        assert sum(cells) == expected_baseline[scenario]
assert (100*(1-D(36273)/59962)).quantize(D('.1')) == D('39.5')
print('Verified all nine analytical rows, baseline totals, and the 39.5% finer-tier comparison.')
