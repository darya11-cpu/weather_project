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


