# FAQ

## 1. What is this project?

An offline evaluation tool for binary event probabilities.

## 2. What problem does it solve?

A classifier can rank cases well while estimating event probabilities poorly. This report shows gaps by probability range.

## 3. What is its primary purpose?

Use it to examine reliability on labeled held-out cases.

## 4. What are its key features?

It produces a reliability table, expected calibration error and Brier score.

## 5. Which programming language is used?

Python implements both the CLI and the test suite.

## 6. Which frameworks and technologies are used?

The standard library handles CSV parsing, decimal boundaries and JSON reporting.

## 7. What are the system requirements?

Use Python 3.10+ and a UTF-8 CSV export. Memory use scales with the bin count.

## 8. How do I install it?

Clone or download the project and open a terminal in the repository root.

## 9. How do I configure it?

Use --bins to choose between 1 and 100 equal-width groups.

## 10. How do I run it?

Run python calibration.py examples/predictions.csv --bins 2.

## 11. How is the project structured?

calibration.py computes the report. examples contains synthetic forecasts and tests contains numerical checks.

## 12. How does the application work?

It accumulates counts, probability sums, positive outcomes and squared errors while reading rows once.

## 13. What inputs does it accept?

Supply probabilities in the first column and observed zero-or-one outcomes in the second.

## 14. What outputs does it produce?

JSON includes occupied bins, their counts and rates, plus two overall metrics.

## 15. How can I customize it?

Use the JSON output to plot event_rate against mean_probability for a reliability diagram.

## 16. How are errors handled?

Invalid input prints a diagnostic to stderr and returns exit code 2.

## 17. What are the common problems?

Percentages such as 75 must be converted to probabilities such as 0.75.

## 18. How can I troubleshoot it?

For unexpected bins, check the bin count, lower-inclusive boundaries and source probability precision.

## 19. How do I run the tests?

Run python -m unittest discover -s tests -v.

## 20. How can I contribute?

Include a small labeled dataset and explain the expected metric values in your change.

## 21. What are its current limitations?

It evaluates one binary target at a time. Estimates in sparse bins can be noisy.

## 22. Is it suitable for production?

Use it with representative observations and mature outcome labels before making release decisions.

## 23. What future improvements are possible?

Confidence intervals for bin event rates would help quantify sampling uncertainty.

## 24. What security considerations should users know?

Export only probabilities and outcomes. No account identifiers or credentials are needed.

## 25. Where can users find additional documentation?

README.md explains the metrics and examples/predictions.csv provides a runnable sample.

