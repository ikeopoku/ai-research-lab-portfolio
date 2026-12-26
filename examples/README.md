# Digital inequality and socioeconomic outcomes

## Research question

In an illustrative district-level dataset inspired by research questions in Ghana, how does household internet access relate to a hypothetical livelihood outcome index?

**All data are synthetic.** District labels are fictional, the index is invented for demonstration, and no numbers represent observed conditions in Ghana. This example is a standalone analytics exercise, not a report produced by the deployed AI agent.

## Files and workflow

- `districts.csv`: eight fictional district observations; internet access is a percentage, livelihood index is a fictional 0–100 score.
- `analyze.py`: validates the data and computes Pearson correlation and an ordinary least-squares line using Python's standard library.
- `test_analysis.py`: checks the regression on a known exact line and rejects invalid input.
- `RESULTS.md`: reproducible output from running the script.

From the repository root, run:

```sh
python examples/analyze.py
python -m unittest discover -s examples -p "test_*.py"
```

To regenerate the report:

```sh
python examples/analyze.py --output examples/RESULTS.md
```

## Extending to actual research

A real study would need documented, harmonized observations, a defensible socioeconomic outcome, sampling and weighting information where appropriate, controls for confounding, and consideration of geographic and temporal comparability. Ghana Statistical Service or another authoritative data provider would be a starting point. Verify variable definitions and availability rather than assuming a particular dataset exists.

The illustrative regression describes an association, not a causal effect.
