# Тестовое задание

Скрипт получает актуальные курсы валют относительно доллара США (USD) через [ExchangeRate API](https://www.exchangerate-api.com/), сохраняет полный ответ API в JSON-бэкап и экспортирует таблицу курсов валют в CSV и XLSX.

## Стек

- Python 3.11+
- `requests`
- `pandas`
- `python-dotenv`
- `openpyxl`

## Быстрый старт

### 1. Клонирование репозитория

```bash
git clone https://github.com/DmitrijBirukov/FlowWowTest.git
```

### 2. Создание и активация виртуального окружения

```bash
python -m venv .venv

# Windows:
.venv\Scripts\activate

# macOS / Linux:
source .venv/bin/activate
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. API-ключ

Зарегистрироваться на [exchangerate-api.com](https://www.exchangerate-api.com/), скопировать ключ из личного кабинета и создать файл `.env` в корне проекта:

```
API_KEY=<ваш ключ>
```

### 5. Запуск

```bash
python main.py
```

После выполнения:
- `backup/` — JSON-бэкап с полным ответом API
- `output/` — `conversion_rates.csv` и `conversion_rates.xlsx`

Имена файлов содержат временную метку UTC, например:  
`24-05-2026_12-00-00_conversion_rates.csv`

В папке result_example хранятся файлы JSON-бэкапа, а также курсы валют в CSV и XMLS после одного из запусков скрипта.

## Логирование
Логи скрипта сохраняются в файл script.log и также выводятся в консоль.

Пример логов после запуска:
```
2026-05-24 12:00:00  INFO      Скрипт запущен
2026-05-24 12:00:00  INFO      Отправка запроса к API: https://v6.exchangerate-api.com/v6/Ваш_API_Ключ/latest/USD
2026-05-24 12:00:00  INFO      Ответ получен. Статус API: success
2026-05-24 12:00:00  INFO      Бэкап сохранён в D:\Projects\TestTask\backup\23-05-2026_22-09-14_backup.json
2026-05-24 12:00:00  INFO      DataFrame создан: 166 валют
2026-05-24 12:00:00  INFO      Курс валют сохранен в D:\Projects\TestTask\output\23-05-2026_22-09-14_conversion_rates.csv
2026-05-24 12:00:00  INFO      Курс валют сохранен в D:\Projects\TestTask\output\23-05-2026_22-09-14_conversion_rates.xlsx
2026-05-24 12:00:00  INFO      Работа скрипта завершена
```