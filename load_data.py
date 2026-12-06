from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parent
DATA_PATH = PROJECT_DIR / 'data' / 'arabica_data_cleaned.csv'
COUNTRY = 'Country.of.Origin'
PROCESSING = 'Processing.Method'
TOTAL = 'Total.Cup.Points'
SENSORY_COLUMNS = ['Aroma', 'Flavor', 'Aftertaste', 'Acidity', 'Body', 'Balance', 'Sweetness']
SCORE_COLUMNS = [TOTAL, *SENSORY_COLUMNS]
REQUIRED_COLUMNS = [COUNTRY, PROCESSING, *SCORE_COLUMNS]


def load_data(path=DATA_PATH, *, report=False):
    # Keep the source headers so every analysis can refer to the same fields.
    raw = pd.read_csv(path)
    missing_columns = sorted(set(REQUIRED_COLUMNS) - set(raw.columns))
    if missing_columns:
        raise ValueError(f'Missing CSV columns: {", ".join(missing_columns)}')

    # Remove padding from labels and convert scores to numeric. Preserve missing
    # values so each question can drop rows only for the columns it needs.
    coffee = raw.drop(columns=['Unnamed: 0'], errors='ignore')
    for column in [COUNTRY, PROCESSING]:
        coffee[column] = coffee[column].astype('string').str.strip().replace('', pd.NA)
    scores = coffee[SCORE_COLUMNS].apply(pd.to_numeric, errors='coerce')
    conversion_failures = coffee[SCORE_COLUMNS].notna() & scores.isna()
    coffee[SCORE_COLUMNS] = scores

    # Treat the all-zero evaluation as missing for analysis. Keep other low
    # scores and retain every original row in the input file.
    all_zero = scores.eq(0).all(axis=1)
    invalid_total = (scores[TOTAL].lt(0) | scores[TOTAL].gt(100))
    coffee.loc[all_zero, SCORE_COLUMNS] = float('nan')
    coffee.loc[invalid_total, TOTAL] = float('nan')

    if report:
        print(f'CSV: {len(raw)} rows, {len(raw.columns)} columns')
        print(f'Exact duplicates after ignoring the source index (retained): '
              f'{raw.drop(columns=["Unnamed: 0"], errors="ignore").duplicated().sum()}')
        print('Source total range:', scores[TOTAL].min(), 'to', scores[TOTAL].max())
        print(f'All-zero evaluations set to missing: {all_zero.sum()}')
        print(f'Totals outside 0–100 set to missing: {invalid_total.sum()}')
        print(f'Non-numeric scores set to missing: {conversion_failures.sum().sum()}')
        print('Missing values after cleaning:')
        print(coffee[REQUIRED_COLUMNS].isna().sum().to_string())
    return coffee


if __name__ == '__main__':
    load_data(report=True)
