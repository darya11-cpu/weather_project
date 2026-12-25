# Подключаем функции из других файлов
from src.load_data import load_data
from src.analysis import analyze, save_results

def main():
    rows = load_data()
    result = analyze(rows)
    save_results(result)

    print('Анализ завершён!')
    print('Количество записей:', len(rows))
    print('Результаты сохранены в results/answers.txt')

if __name__ == '__main__':
    main()