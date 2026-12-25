# Читает данные из CSV

import csv

def load_data():
    rows = []
    with open('data/source.csv', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)
        for row in reader:
            rows.append(row)
    return rows


