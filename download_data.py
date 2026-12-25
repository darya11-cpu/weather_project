# Загрузка ежедневной погоды в Мурманске с сайта Meteostat.

import csv, gzip, urllib.request, io
from pathlib import Path

station = '22113'
years = [2020, 2021, 2022, 2023, 2024]
rows = []

def season(month):
    if month in [12, 1, 2]:
        return 'Зима'
    if month in [3, 4, 5]:
        return 'Весна'
    if month in [6, 7, 8]:
        return 'Лето'
    if month in [9, 10, 11]:
        return 'Осень'

for year in years:
    url = f'https://data.meteostat.net/daily/{year}/{station}.csv.gz'
    try:
        print('Происходит скачивание', year)
        request = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
        response = urllib.request.urlopen(request, timeout=30)
        text = gzip.decompress(response.read()).decode('utf-8-sig')
        reader = csv.DictReader(io.StringIO(text))
        for item in reader:
            date = item['date']
            month = int(date[5:7])
            rows.append({
                "date": date, "tavg": item.get("tavg", ""),
                "tmin": item.get("tmin", ""), "tmax": item.get("tmax", ""),
                "prcp": item.get("prcp", ""), "wspd": item.get("wspd", ""),
                "month": month, "season": season(month)    
            })
    except Exception as error:
        print('Не удалось скачать', year, error)

if len(rows) < 100:
    print('Получено меньше 100 строк. Проверьте соединение с интернетом или попробуйте позже.')
else:
    rows.sort(key=lambda x: x['date'])
    with open('data/source.csv', 'w', newline='', encoding='utf-8-sig') as file:
        names = ["date", "tavg", "tmin", "tmax", "prcp", "wspd", "month", "season"]
        writer = csv.DictWriter(file, fieldnames=names)
        writer.writeheader()
        writer.writerows(rows)
    print("Готово! Строк:", len(rows))