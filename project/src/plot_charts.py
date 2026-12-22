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


def plot_species(by_species, path):
    species = sorted(by_species, key=by_species.get, reverse=True)
    means = [by_species[name] for name in species]
    fig, ax = plt.subplots(figsize=(7, 4), layout="constrained")
    bars = ax.bar(species, means, width=0.56, color=["#1c6384", "#4895a5", "#81b5bf"])
    ax.set(title="Средняя масса пингвинов по видам", xlabel="Вид",
           ylabel="Средняя масса, г", ylim=(0, max(means) * 1.16))
    ax.bar_label(bars, fmt="%.0f", padding=4)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.25)
    save_figure(fig, path)


def plot_histogram(masses, path):
    fig, ax = plt.subplots(figsize=(7, 4), layout="constrained")
    ax.hist(masses, bins=12, color="#4895a5", edgecolor="white")
    ax.set(title="Распределение массы пингвинов", xlabel="Масса, г",
           ylabel="Число наблюдений")
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.25)
    save_figure(fig, path)


def plot_scatter(table, path):
    fig, ax = plt.subplots(figsize=(7, 4), layout="constrained")
    ax.scatter(table[:, 0], table[:, 1], s=23, alpha=0.58, color="#1c6384",
               edgecolors="none")
    ax.set(title="Длина ласты и масса пингвина", xlabel="Длина ласты, мм",
           ylabel="Масса, г")
    ax.grid(alpha=0.2)
    save_figure(fig, path)
