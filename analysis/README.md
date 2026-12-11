# Analysis scripts

`descriptives.py` computes the item-level statistics reported in the paper. For each item it gives the number of respondents, the mean and standard deviation, and the share of respondents choosing 4 or 5 ("addressed the concern" in Survey 2), with a Wilson 95% confidence interval. Agreement items are reported as counts per response option.

```
python descriptives.py RAW_RESPONSES.csv summary.csv
```

The raw responses are not included in this repository. The consent information told participants that raw responses would not be shared, so the scripts are provided for transparency, and the outputs are in `survey1/summary.csv` and `survey2/summary.csv`.

The Survey 2 blocks use a skip rule: participants who disagreed with a concern statement did not rate that block's safeguards. `n` therefore varies by item.
