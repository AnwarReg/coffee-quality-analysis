# What Makes Coffee Good?

DS256 exploratory analysis of professional Arabica coffee evaluations.

## Run the analyses

From this folder, with Python installed, run these commands. Tested with Python 3.12, Pandas 3.0.1, and Matplotlib 3.11.2.

```bash
python -m pip install -r requirements.txt
python load_data.py
python country_analysis.py
python processing_analysis.py
python sensory_analysis.py
```

The scripts use the included CSV. The country analysis writes the full [country summary](outputs/tables/country_summary.csv) and the [country chart](outputs/figures/country_quality.png).

The other scripts write the [processing table](outputs/tables/processing_summary.csv), [processing box plot](outputs/figures/processing_quality.png), [sensory correlation table](outputs/tables/sensory_correlations.csv), and [sensory chart](outputs/figures/sensory_correlations.png). The integrated run was verified with pandas 3.1.2 and Matplotlib 3.11.2.

## Data and shared loader

The [Coffee Quality Database](https://github.com/jldbc/coffee-quality-database) contains evaluations by trained Coffee Quality Institute reviewers. The repository documents collecting the data from CQI in January 2018. We retrieved its [cleaned Arabica CSV](https://raw.githubusercontent.com/jldbc/coffee-quality-database/master/data/arabica_data_cleaned.csv) on December 6, 2026. This file has 1,311 evaluations and 44 columns. Grading dates in the file range from April 2010 to January 2018. The upstream license is in `data/LICENSE`.

For the processing and sensory scripts, use `from load_data import load_data`. Calling `load_data()` returns a DataFrame with the original column names. It trims country and processing labels and converts score fields to numbers. It marks one Honduras evaluation with a zero total and all-zero component scores as missing for analysis. Other low scores remain in the analysis. Each script can drop missing values for the specific columns it uses.

## Country finding and speaking notes

**We find that Ethiopia had the highest average cup score among countries with at least 20 evaluations in our dataset, at 85.48 points across 44 evaluations.** Kenya averaged 84.31 points across 25 evaluations, a gap of 1.17 points. The middle half of each country’s scores overlapped, so individual coffees from the two groups often scored in a similar range.

For the slide, start with the coffee hook, introduce the three questions, and explain that each row is one historical professional evaluation. For the country chart, explain that we grouped the rows by origin and averaged the scores for each group. Of 1,311 rows, 1,309 had both a usable score and a country. The 20-evaluation minimum left 16 of 36 countries eligible, and the chart shows the top 10. Ethiopia also led using cutoffs of 10 and 30. Including the zero would lower Honduras’s mean from 80.88 to 79.36 and leave the leader unchanged. The sample coverage and score overlap limit what we can conclude about coffee from each country overall.

## Processing and sensory findings

**We find that natural coffees averaged 0.39 points higher than washed coffees in the recorded evaluations.** Natural coffees averaged 82.35 points (251 reviews) and washed coffees averaged 81.96 points (812 reviews). The analysis included 1,159 reviews with a method and usable score across five recorded methods.

**We find that flavor had the strongest linear correlation with the total cup score among the seven ratings examined (Pearson r = 0.832).** Each correlation used 1,310 paired scores after the loader marked the all-zero evaluation as missing. See the [presentation notes](presentation_notes.md) for the scoring explanation and talking points.
