# Подключаем функции из других файлов
from src.load_data import load_data
from src.analysis import analyze, save_results
from src.plots import make_plots



def main():
    rows = load_data()
    result = analyze(rows)
    save_results(result)
    make_plots(rows, results)

    print('Анализ завершён!')
    print('Количество записей:', len(rows))
    print('Результаты сохранены в results/answers.txt')

if __name__ == '__main__':
    main()