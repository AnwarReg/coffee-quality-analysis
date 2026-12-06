import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt

from load_data import COUNTRY, PROJECT_DIR, TOTAL, load_data


MIN_SAMPLES = 20


def main():
    # A missing processing method or sensory score does not prevent a country comparison.
    coffee = load_data(report=True)
    country_data = coffee.dropna(subset=[COUNTRY, TOTAL])
    summary = (
        country_data.groupby(COUNTRY)[TOTAL]
        .agg(['count', 'mean', 'median', 'std'])
        .sort_values(['mean', 'count'], ascending=False)
    )
    ranked = summary[summary['count'] >= MIN_SAMPLES]
    if ranked.empty:
        raise ValueError(f'No countries have at least {MIN_SAMPLES} valid scores.')

    # Keep the full table and check how the minimum sample count affects the leader.
    output_dir = PROJECT_DIR / 'outputs'
    tables_dir = output_dir / 'tables'
    figures_dir = output_dir / 'figures'
    tables_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)
    summary.to_csv(tables_dir / 'country_summary.csv', float_format='%.4f')
    print(f'Country analysis uses {len(country_data)} rows across {len(summary)} countries.')
    print(f'Ranking includes {len(ranked)} countries and omits {len(summary) - len(ranked)} '
          f'with fewer than {MIN_SAMPLES} scores.')
    print(ranked.head(10).round(2).to_string())
    for minimum in [10, MIN_SAMPLES, 30]:
        eligible = summary[summary['count'] >= minimum]
        if not eligible.empty:
            print(f'Minimum {minimum}: {eligible.index[0]} leads '
                  f'with {eligible.iloc[0]["mean"]:.2f} points.')

    # A dot chart shows small differences on a labeled, zoomed score axis.
    shown = ranked.head(10)
    labels = [f'{country} (n={count})' for country, count in shown['count'].items()]
    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.scatter(shown['mean'], labels, color='#77442b', s=60, zorder=3)
    for label, mean in zip(labels, shown['mean']):
        ax.annotate(f'{mean:.2f}', (mean, label), xytext=(8, 0),
                    textcoords='offset points', va='center')
    ax.set_xlim(shown['mean'].min() - 0.5, shown['mean'].max() + 0.9)
    ax.invert_yaxis()
    ax.set_title(f'Highest mean Arabica scores by country (minimum n={MIN_SAMPLES})')
    ax.set_xlabel('Mean total cup score (points, zoomed scale)')
    ax.grid(axis='x', alpha=0.25)
    fig.tight_layout()
    fig.savefig(figures_dir / 'country_quality.png', dpi=240)
    plt.close(fig)


if __name__ == '__main__':
    main()
