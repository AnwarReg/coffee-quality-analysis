"""Compare cup scores across the processing methods recorded in the CQI CSV."""

import matplotlib.pyplot as plt

from load_data import PROCESSING, PROJECT_DIR, TOTAL, load_data

OUTPUT = PROJECT_DIR / "outputs"
WASHED = "Washed / Wet"
NATURAL = "Natural / Dry"


def analyze_processing(coffee, output_dir):
    scores = coffee[[PROCESSING, TOTAL]]
    valid = scores.dropna()
    summary = valid.groupby(PROCESSING)[TOTAL].agg(["count", "mean", "median", "std"])
    summary = summary.sort_values("count", ascending=False)
    if summary.empty:
        raise ValueError("No rows have both a processing method and a valid cup score.")

    tables_dir = output_dir / "tables"
    figures_dir = output_dir / "figures"
    tables_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)
    summary.to_csv(tables_dir / "processing_summary.csv", float_format="%.6f")
    fig, ax = plt.subplots(figsize=(9, 4.6), layout="constrained")
    methods = summary.index[::-1]
    labels = [f"{name} (n={summary.loc[name, 'count']})" for name in methods]
    ax.boxplot(
        [valid.loc[valid[PROCESSING].eq(name), TOTAL] for name in methods],
        orientation="horizontal", tick_labels=labels,
        patch_artist=True, boxprops={"facecolor": "#c1dbd1"},
        medianprops={"color": "#21483f", "linewidth": 2},
    )
    ax.set(title="Cup scores by processing method", xlabel="Total cup points")
    ax.grid(axis="x", alpha=0.25)
    fig.savefig(figures_dir / "processing_quality.png", dpi=250)
    plt.close(fig)

    print(f"Processing comparison: {len(valid):,} of {len(coffee):,} rows.")
    print(f"Missing method: {scores[PROCESSING].isna().sum()}. Missing cup score: {scores[TOTAL].isna().sum()}.")
    print(summary.round(3).to_string())
    if {WASHED, NATURAL}.issubset(summary.index):
        gap = summary.loc[WASHED, "mean"] - summary.loc[NATURAL, "mean"]
        print(f"Washed minus natural mean: {gap:+.2f} points.")
    return summary


if __name__ == "__main__":
    analyze_processing(load_data(), OUTPUT)
