# Расчёты по погоде 

import numpy as np

def number(value):
    if value == '':
        return None
    try:
        return float(value)
    except ValueError:
        return None


def average(values):
    if len(values) == 0:
        return 0
    return sum(values) / len(values)


def analyze(rows):
    temps, rain, wind = [], [], []
    temp_range = []
    month_t = {m: [] for m in range(1, 13)}
    month_r = {m: [] for m in range(1, 13)}
    winter, summer = [], [] 

    for row in rows:
        t = number(row['tavg'])
        p = number(row['prcp'])
        w = number(row['wspd'])
        tmin = number(row['tmin'])
        tmax = number(row['tmax'])

        if tmin is not None and tmax is not None:
            temp_range.append(tmax - tmin)

        m = int(row['month'])

        if t is not None:
            temps.append(t)
            month_t[m].append(t)
            if row['season'] == 'Зима':
                winter.append(t)
            if row['season'] == 'Лето':
                summer.append(t)
        if p is not None:
            rain.append(p)
            month_r[m].append(p)
        if w is not None:
            wind.append(w)
    avg_t = {m: average(month_t[m]) for m in range(1, 13)}      
    sum_r = {m: sum(month_r[m]) for m in range(1, 13)}
    temp_array = np.array(temps)

    two = []
    for row in rows:
        t, w = number(row["tavg"]), number(row["wspd"])
        if t is not None and w is not None:
            two.append([t, w])
    two = np.array(two)
    return {
        "count": len(rows), "temps": temps, "rain": rain, "wind": wind,
        "avg_temp": average(temps), "avg_rain": average(rain),
        "avg_wind": average(wind), "avg_month": avg_t, "rain_month": sum_r,
        "avg_range": average(temp_range),
        "warm": max(avg_t, key=avg_t.get), "cold": min(avg_t, key=avg_t.get),
        "wet": max(sum_r, key=sum_r.get),
        "winter": average(winter), "summer": average(summer),
        "array": temp_array, "two": two
    }

def save_results(result):
    from pathlib import Path
    Path('results').mkdir(exist_ok=True)
    
    months = ['Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь', 'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь']
    with open('results/answers.txt', 'w', encoding='utf-8') as file:
        file.write("АНАЛИЗ ПОГОДЫ В МУРМАНСКЕ\n")
        file.write(f"Количество строк: {result['count']}\n")
        file.write(f"Средняя температура: {result['avg_temp']:.2f} °C\n")
        file.write(f"Средние осадки за день: {result['avg_rain']:.2f} мм\n")
        file.write(f"Средняя скорость ветра: {result['avg_wind']:.2f} км/ч\n")
        file.write(f"Средняя суточная разница температур: {result['avg_range']:.2f} °C\n")
        file.write(f"Самый тёплый месяц: {months[result['warm']-1]}\n")
        file.write(f"Самый холодный месяц: {months[result['cold']-1]}\n")
        file.write(f"Больше всего осадков: {months[result['wet']-1]}\n")
        file.write(f"Средняя температура зимой: {result['winter']:.2f} °C\n")
        file.write(f"Средняя температура летом: {result['summer']:.2f} °C\n")
        file.write("\nСредняя температура по месяцам:\n")
        for m in range(1, 13):
            file.write(f"{months[m-1]}: {result['avg_month'][m]:.2f} °C\n")

    a = result['array']
    two = result['two']
    with open('results/numpy_report.txt', 'w', encoding='utf-8') as file:
        file.write(f"Размер массива температур: {a.shape}\n")
        file.write(f"Среднее: {np.mean(a):.2f}\n")
        file.write(f"Максимум: {np.max(a):.2f}\n")
        file.write(f"Дней выше средней температуры: {int(np.sum(a > np.mean(a)))}\n")
        file.write(f"Размер массива температура-ветер: {two.shape}\n")
        file.write(f"Первые три строки:\n{two[:3]}\n")