# Масса пингвинов архипелага Палмер

**Автор:** Трекин Сергей

**Вопрос:** у какого вида пингвинов средняя масса выше и как средняя масса всей выборки менялась с 2007 по 2009 год? Дополнительно сравниваю массу с длиной ласты.

## Данные

`data/source.csv` — оригинальный [CSV из проекта Palmer Penguins](https://github.com/allisonhorst/palmerpenguins/blob/main/inst/extdata/penguins.csv), лицензия [CC0](https://creativecommons.org/publicdomain/zero/1.0/). Источник: Horst, Hill и Gorman (2020), [Palmer Archipelago (Antarctica) penguin data](https://doi.org/10.5281/zenodo.3960218). Таблица содержит наблюдения за пингвинами трёх видов на трёх островах.

Для анализа использую `species` (вид), `year` (год), `body_mass_g` (масса в граммах) и `flipper_length_mm` (длина ласты в миллиметрах). Для фильтров на дашборде нужны вид и `island` (остров). Счётчик строк включает весь CSV, а в средние входят только строки с нужными измерениями.

## Запуск

Из корня репозитория, с Python 3.10 или новее:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r project/requirements.txt
python project/src/analysis.py
```

Программа печатает ответы и записывает их в [results/answers.txt](results/answers.txt). Четыре графика сохраняются в [charts/](charts/), выводы находятся в [report.md](report.md). Блок NumPy считает среднее и максимум, отбирает значения строго выше среднего и показывает первые три строки таблицы измерений.
