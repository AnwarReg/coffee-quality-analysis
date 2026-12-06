# What Makes Coffee Good?

DS256 Final Project · Gettysburg College

We drink coffee for all kinds of reasons, and what tastes good is personal. We were curious what we could learn from professional tasters who use the same scoring system. We looked at where the coffees came from, how they were processed, and which tasting scores tracked most closely with the overall rating.

## Our questions

1. How do average cup scores vary by country of origin?
2. How do the scores of washed and natural coffees compare?
3. Which sensory ratings, such as aroma and flavor, have the strongest relationship with the overall cup score?

## The data

We used [1,311 Arabica evaluations](data/arabica_data_cleaned.csv) from the [Coffee Quality Database](https://github.com/jldbc/coffee-quality-database). The evaluations come from trained Coffee Quality Institute reviewers and were graded between April 2010 and January 2018. Each row is one evaluation. The overall cup score incorporates individual tasting scores, which matters when we compare the total with ratings like flavor or aroma.

## What we found

**We find that Ethiopia had the highest average cup score among countries with at least 20 evaluations.** It averaged 85.48 points across 44 evaluations. Kenya averaged 84.31 across 25, and the middle half of the scores for the two countries overlapped. We used a 20-evaluation minimum for the ranking so that countries represented by only a handful of coffees would have less influence on the comparison.

[Country chart](outputs/figures/country_quality.png) · [Full country table](outputs/tables/country_summary.csv)

**We find that natural coffees averaged 0.39 points higher than washed coffees.** Natural coffees averaged 82.35 points across 251 evaluations. Washed coffees averaged 81.96 across 812. The wide overlap in the box plot puts that small average difference in context.

[Processing chart](outputs/figures/processing_quality.png) · [Processing table](outputs/tables/processing_summary.csv)

**We find that flavor had the strongest correlation with the overall score** among the seven sensory ratings we examined (*r* = 0.832 across 1,310 evaluations). Flavor contributes to the overall score, so some of that relationship is built into how coffee is graded.

[Sensory chart](outputs/figures/sensory_correlations.png) · [Correlation table](outputs/tables/sensory_correlations.csv)

## Reproduce the analysis

```bash
python -m pip install -r requirements.txt
python country_analysis.py
python processing_analysis.py
python sensory_analysis.py
```

The scripts use the included CSV and write charts and tables to `outputs/`. We treated one evaluation with a zero total and zero tasting scores as missing. Each analysis uses the rows with the fields it needs.
