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

