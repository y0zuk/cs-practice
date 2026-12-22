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
