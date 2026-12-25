# Загрузка ежедневной погоды в Мурманске

import csv
import gzip
import urllib.request
import io
from pathlib import Path

station = '22113'
years = [2020, 2021, 2022, 2023, 2024]

rows = []


# Определяем время года
def season(month):
    if month in [12, 1, 2]:
        return 'Зима'
    elif month in [3, 4, 5]:
        return 'Весна'
    elif month in [6, 7, 8]:
        return 'Лето'
    else:
        return 'Осень'


# Скачиваем данные за каждый год
for year in years:

    url = f'https://data.meteostat.net/daily/{year}/{station}.csv.gz'

    try:
        print('Происходит скачивание', year)

        request = urllib.request.Request(
            url,
            headers={'User-Agent': 'Mozilla/5.0'}
        )

        response = urllib.request.urlopen(request, timeout=30)

        text = gzip.decompress(response.read()).decode('utf-8-sig')

        reader = csv.DictReader(io.StringIO(text))

        for item in reader:

            # Собираем дату из трех столбцов
            year_value = item['year']
            month_value = item['month']
            day_value = item['day']

            date = f'{year_value}-{int(month_value):02d}-{int(day_value):02d}'

            month = int(month_value)

            rows.append({
                'date': date,
                'tavg': item.get('temp', ''),
                'tmin': item.get('tmin', ''),
                'tmax': item.get('tmax', ''),
                'prcp': item.get('prcp', ''),
                'wspd': item.get('wspd', ''),
                'month': month,
                'season': season(month)
            })

    except Exception as error:
        print('Не удалось скачать', year, error)


# Сохраняем данные
if len(rows) < 100:

    print('Получено меньше 100 строк.')
    print('Всего получено:', len(rows))

else:

    rows.sort(key=lambda x: x['date'])

    project_folder = Path(__file__).resolve().parent
    file_path = project_folder / 'data' / 'source.csv'

    with open(file_path, 'w', newline='', encoding='utf-8-sig') as file:

        names = [
            'date', 'tavg', 'tmin', 'tmax',
            'prcp', 'wspd', 'month', 'season'
        ]

        writer = csv.DictWriter(file, fieldnames=names)

        writer.writeheader()
        writer.writerows(rows)

    print('Готово! Строк:', len(rows))
    print('Файл сохранён:', file_path)