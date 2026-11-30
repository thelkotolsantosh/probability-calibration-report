# Probability calibration report
Check whether binary classifier probabilities match observed frequencies on held-out data. Export one forecast and its eventual outcome per row. The tool streams the CSV and produces a JSON reliability table, Brier score and expected calibration error (ECE).

## Run locally
Download the repository and open its root with Python 3.10 or later. All dependencies ship with Python.

```sh
python calibration.py examples/predictions.csv --bins 2
python -m unittest discover -s tests -v
```

In the example, the two forecasts of 0.75 have one positive outcome, giving an observed event rate of 0.50. Across all four rows the Brier score is 0.1875 and ECE is 0.25.

## Input and interpretation
Use the exact header probability,outcome. Probabilities range from 0 to 1 inclusive and outcomes are 0 or 1. Choose 1 to 100 equal-width bins (default 10). Bin numbers start at zero. Each lower bound is inclusive and the last bin includes 1. Only occupied bins appear.

Brier score is the average squared difference between probability and outcome. ECE averages the absolute difference between mean forecast and observed rate in each bin, weighted by bin count. Compare ECE on the same dataset with the same binning. Inspect counts before interpreting small groups. Exit code 2 signals invalid input.
