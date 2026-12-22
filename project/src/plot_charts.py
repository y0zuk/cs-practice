import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def save_figure(fig, path):
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)


def plot_years(by_year, path):
    years = sorted(by_year)
    means = [by_year[year] for year in years]
    fig, ax = plt.subplots(figsize=(7, 4), layout="constrained")
    ax.plot(years, means, marker="o", color="#1c6384", linewidth=2)
    ax.set(title="Средняя масса пингвинов по годам", xlabel="Год наблюдения",
           ylabel="Средняя масса, г", xticks=years)
    ax.grid(axis="y", alpha=0.25)
    ax.margins(y=0.25)
    for year, mean in zip(years, means):
        ax.annotate(f"{mean:.0f}", (year, mean), xytext=(0, 9),
                    textcoords="offset points", ha="center")
    save_figure(fig, path)
