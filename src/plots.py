# Строим четыре графика.
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def make_plots(rows, result):
    from pathlib import Path
    Path('charts').mkdir(exist_ok=True)

    months = ["Янв", "Фев", "Мар", "Апр", "Май", "Июн",
              "Июл", "Авг", "Сен", "Окт", "Ноя", "Дек"]
    dates, temps, wind_x, wind_y = [], [], [], []

    for row in rows:
        if row["tavg"] != "":
            dates.append(row["date"])
            temps.append(float(row["tavg"]))
        if row["tavg"] != "" and row["wspd"] != "":
            wind_x.append(float(row["tavg"]))
            wind_y.append(float(row["wspd"]))

    plt.figure(figsize=(10, 4))
    plt.plot(dates, temps)
    plt.title("Температура в Мурманске по дням")
    plt.xlabel("Дата")
    plt.ylabel("Температура, °C")
    plt.xticks(dates[::365])
    plt.tight_layout()
    plt.savefig("charts/temperature.png")
    plt.close()

    values = [result["rain_month"][m] for m in range(1, 13)]
    plt.figure(figsize=(9, 4))
    plt.bar(months, values)
    plt.title("Осадки по месяцам")
    plt.xlabel("Месяц")
    plt.ylabel("Осадки, мм")
    plt.ylim(bottom=0)
    plt.tight_layout()
    plt.savefig("charts/rain_by_month.png")
    plt.close()

    plt.figure(figsize=(8, 4))
    plt.hist(temps, bins=15)
    plt.title("Распределение температуры")
    plt.xlabel("Температура, °C")
    plt.ylabel("Количество дней")
    plt.tight_layout()
    plt.savefig("charts/temperature_histogram.png")
    plt.close()

    plt.figure(figsize=(8, 4))
    plt.scatter(wind_x, wind_y)
    plt.title("Температура и скорость ветра")
    plt.xlabel("Температура, °C")
    plt.ylabel("Скорость ветра, км/ч")
    plt.tight_layout()
    plt.savefig("charts/temperature_wind.png")
    plt.close()
