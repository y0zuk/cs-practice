from pathlib import Path

from load_data import load_data


PROJECT = Path(__file__).resolve().parents[1]


def average(values):
    return sum(values) / len(values)


def mean_mass_by(rows, field):
    groups = {}
    for row in rows:
        mass = row["body_mass_g"]
        if mass is not None:
            key = row[field]
            if key not in groups:
                groups[key] = []
            groups[key].append(mass)

    means = {}
    for key in groups:
        means[key] = average(groups[key])
    return means


def average_mass_per_mm(rows):
    ratios = []
    for row in rows:
        mass = row["body_mass_g"]
        flipper = row["flipper_length_mm"]
        if mass is not None and flipper is not None and flipper > 0:
            ratios.append(mass / flipper)
    return average(ratios)


def make_answers(rows):
    masses = [row["body_mass_g"] for row in rows if row["body_mass_g"] is not None]
    by_species = mean_mass_by(rows, "species")
    by_year = mean_mass_by(rows, "year")
    leader = max(by_species, key=by_species.get)
    difference = by_species["Gentoo"] - by_species["Adelie"]

    lines = [
        f"Строк прочитано: {len(rows)}",
        f"Строк с измеренной массой: {len(masses)}",
        f"Средняя масса всех пингвинов с измерениями: {average(masses):.2f} г",
        f"Вид с наибольшей средней массой: {leader} ({by_species[leader]:.2f} г)",
        "Средняя масса по видам:",
    ]
    for species in sorted(by_species):
        lines.append(f"  {species}: {by_species[species]:.2f} г")

    lines.append("Средняя масса по годам:")
    for year in sorted(by_year):
        lines.append(f"  {year}: {by_year[year]:.2f} г")

    lines.append(f"Разница средних масс Gentoo и Adelie: {difference:.2f} г")
    lines.append(f"Среднее отношение массы к длине ласты: {average_mass_per_mm(rows):.2f} г/мм")
    return "\n".join(lines) + "\n"


def main():
    rows = load_data(PROJECT / "data" / "source.csv")
    answers = make_answers(rows)
    print(answers, end="")
    result_dir = PROJECT / "results"
    result_dir.mkdir(exist_ok=True)
    (result_dir / "answers.txt").write_text(answers, encoding="utf-8")


if __name__ == "__main__":
    main()
