# Recoverable task capacity v0.3

Run these commands in this directory with Python 3.10 or later, with assertions enabled. Both checks use only the standard library.

    python capacity_reproduce.py
    python verify_multiplier.py

The first command prints the scenario totals and sensitivity sweeps. The second reruns the model, compares all output with capacity_results.txt, and independently checks the nine rows in Table 3 using decimal arithmetic. The reader edition normalizes Windows line endings in both outputs before comparison. This is the only change to the review scripts.

The finer extended tier falls from 59,962 nominal cells at multiplier 7 to 36,273 at 9, a 39.5% decrease. The calendar area bound stays at one in all nine cases. Physical readability, full-scale placement and access from each duplicate entry remain unverified.

To regenerate Figure 1 with Matplotlib installed, run python plot_capacity_sensitivity.py. This replaces capacity_sensitivity.png in this directory.

[Model workbook at the pinned commit](https://github.com/seeddisc-cmd/seed-disc/blob/38794cbe5a5090f86fcbdb137f644f3d8c3b5711/research/CKS_03_Capacity_Model.xlsx)

Workbook SHA-256 is 1e4ee92f6580f4a296f931ebcf3901d84ad87ee303f232ad5932fdc9dfddbaf4.
