# Читает данные из CSV

import csv
from pathlib import Path

def load_data():
    project_folder = Path(__file__).resolve().parent.parent
    file_path = project_folder / 'data' / 'source.csv'
    rows = []

    with open(file_path, 'r', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)
        for row in reader:
            rows.append(row)
    return rows


data = load_data()

print('Количество строк:', len(data))
print('Первая запись:')
print(data[0])


