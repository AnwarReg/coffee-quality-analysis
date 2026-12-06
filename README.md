# What Makes Coffee Good?

DS256 Final Project · Gettysburg College

We drink coffee for all kinds of reasons, and what tastes good is personal. We were curious what we could learn from professional tasters who use the same scoring system. We looked at where the coffees came from, how they were processed, and which tasting scores tracked most closely with the overall rating.

## Our questions

1. How do average cup scores vary by country of origin?
2. How do the scores of washed and natural coffees compare?
3. Which sensory ratings, such as aroma and flavor, have the strongest relationship with the overall cup score?

## The data

We used [1,311 Arabica evaluations](data/arabica_data_cleaned.csv) from the [Coffee Quality Database](https://github.com/jldbc/coffee-quality-database). The evaluations come from trained Coffee Quality Institute reviewers and were graded between April 2010 and January 2018. Each row is one evaluation. The overall cup score incorporates individual tasting scores, which matters when we compare the total with ratings like flavor or aroma.

## Country of origin

**We find that Ethiopia had the highest average cup score among countries with at least 20 evaluations.** It averaged 85.48 points across 44 evaluations. Kenya averaged 84.31 across 25, and the middle half of the scores for the two countries overlapped. We used a 20-evaluation minimum for the ranking so that countries represented by only a handful of coffees would have less influence on the comparison.

[Country chart](outputs/figures/country_quality.png) · [Full country table](outputs/tables/country_summary.csv)

## Reproduce the country analysis

```bash
python -m pip install -r requirements.txt
python country_analysis.py
```

The script uses the included CSV and writes the chart and table to `outputs/`. It uses 1,309 evaluations with both an origin and a usable score. One evaluation was missing its country, and one had a zero total and zero tasting scores. The original CSV is included as downloaded.
