"""Calculate Pearson correlations between sensory ratings and total cup points."""

import matplotlib.pyplot as plt
import pandas as pd

from load_data import PROJECT_DIR, SENSORY_COLUMNS, TOTAL, load_data

OUTPUT = PROJECT_DIR / "outputs"


def analyze_sensory(coffee, output_dir):
    rows = []
    for name in SENSORY_COLUMNS:
        rating = coffee[name]
        rating = rating.where(rating.between(0, 10))
        pairs = pd.DataFrame({"rating": rating, "total": coffee[TOTAL]}).dropna()
        rows.append({
            "sensory_rating": name,
            "paired_count": len(pairs),
            "excluded_count": len(coffee) - len(pairs),
            "zero_rating_count": pairs["rating"].eq(0).sum(),
            "rating_std": pairs["rating"].std(),
            "pearson_r": pairs["rating"].corr(pairs["total"]) if pairs.nunique().min() > 1 else float("nan"),
        })
    summary = pd.DataFrame(rows).set_index("sensory_rating").sort_values("pearson_r", ascending=False)
    chart = summary["pearson_r"].dropna().sort_values()
    if chart.empty:
        raise ValueError("No sensory rating has enough variation for Pearson correlation.")

    tables_dir = output_dir / "tables"
    figures_dir = output_dir / "figures"
    tables_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)
    summary.to_csv(tables_dir / "sensory_correlations.csv", float_format="%.6f")
    fig, ax = plt.subplots(figsize=(8, 4.6), layout="constrained")
    bars = ax.barh(chart.index, chart, color="#287568")
    ax.bar_label(bars, fmt="%.2f", padding=4)
    ax.set(
        title="Sensory ratings and total cup points",
        xlabel="Pearson correlation (−1 to +1)",
        xlim=(-1.12, 1.12),
        xticks=[-1, -0.5, 0, 0.5, 1],
    )
    ax.axvline(0, color="#333333", linewidth=0.8)
    ax.grid(axis="x", alpha=0.25)
    ax.set_axisbelow(True)
    fig.savefig(figures_dir / "sensory_correlations.png", dpi=250)
    plt.close(fig)

    print(summary.round(3).to_string())
    return summary


if __name__ == "__main__":
    analyze_sensory(load_data(), OUTPUT)
