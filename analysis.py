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
    month_t = {m: [] for m in range(1, 13)}
    month_r = {m: [] for m in range(1, 13)}
    winter, summer = [], [] 

    for row in rows:
        t = number(row['tavg'])
        p = number(row['prcp'])
        w = number(row['wspd'])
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
        "warm": max(avg_t, key=avg_t.get), "cold": min(avg_t, key=avg_t.get),
        "wet": max(sum_r, key=sum_r.get),
        "winter": average(winter), "summer": average(summer),
        "array": temp_array, "two": two
    }