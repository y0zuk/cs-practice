import numpy as np


def measurement_table(rows):
    pairs = []
    for row in rows:
        flipper = row["flipper_length_mm"]
        mass = row["body_mass_g"]
        if flipper is not None and mass is not None:
            pairs.append([flipper, mass])
    return np.array(pairs, dtype=float)


def numpy_report(values, table):
    mean_value = values.mean()
    above_average = values[values > mean_value]
    lines = [
        "NumPy:",
        f"Форма массива масс: {values.shape}",
        f"Среднее и максимум массы: {mean_value:.2f} г и {values.max():.0f} г",
        f"Измерений массы строго выше среднего: {len(above_average)}",
        f"Форма таблицы измерений: {table.shape}",
        "Первые три строки: длина ласты (мм), масса (г)",
        str(table[:3, :2].astype(int)),
    ]
    return "\n".join(lines) + "\n"
