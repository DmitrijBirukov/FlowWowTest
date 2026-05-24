import json
import logging
import os
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_URL = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/USD"
BACKUP_DIR = Path("backup")
OUTPUT_DIR = Path("output")
DT_FORMAT = "%d-%m-%Y_%H-%M-%S"

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s  %(levelname)-8s  %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('script.log', encoding='utf-8'),
    ],
)

logger = logging.getLogger(__name__)


def create_file_path(dir: Path, filename: str, extension: str) -> Path:
    """Функция формирует путь для файла в указанной папке.

    Параметры:
        dir: Путь к папке, которая будет хранить файл.
        filename: Название файла.
        extension: Расширение файла.
    Возвращает:
        Path: путь к файлу в заданной папке
    """
    timestamp = datetime.now(timezone.utc).strftime(DT_FORMAT)
    file_path = dir / f"{timestamp}_{filename}.{extension}"
    return file_path


def fetch_conversion_rates() -> dict:
    """
    Функция выполняет get-запрос к API и возвращает результат в формате JSON.
    """
    logger.info('Отправка запроса к API: %s', API_URL)
    api_response = requests.get(API_URL, timeout=10)
    api_response.raise_for_status()
    data = api_response.json()
    logger.info('Ответ получен. Статус API: %s', data.get('result'))
    return data


def create_json_backup(data) -> None:
    """Функция создает бэкап результатов запроса в файл в формате JSON

    Параметры:
        data: Результат запроса к API
    """
    file_path = create_file_path(BACKUP_DIR, "backup", "json")
    with open(file_path, mode="w") as file:
        json.dump(data, file, indent=4)
    logger.info('Бэкап сохранён в %s', file_path.resolve())
    


def create_rates_df(data) -> pd.DataFrame:
    """Функция парсит курсы валют в DataFrame

    Параметры:
        data: Результат запроса к API

    Возвращает DataFrame с колонками Currency и Rate_to_USD.
    """
    conversion_rates = data.get("conversion_rates", {})
    df = pd.DataFrame(
        data=conversion_rates.items(), columns=["Currency", "Rate_to_USD"]
    )
    logger.info('DataFrame создан: %d валют', len(df))
    return df


def save_df_to_csv(df: pd.DataFrame) -> None:
    """Сохраняет DataFrame в csv

    Параметры:
        df: DataFrame с курсами валют
    """
    file_path = create_file_path(OUTPUT_DIR, "conversion_rates", "csv")
    df.to_csv(file_path, index=False)
    logger.info('Курс валют сохранен в %s', file_path.resolve())


def save_df_to_xlsx(df: pd.DataFrame) -> None:
    """Сохраняет DataFrame в xlsx

    Параметры:
        df: DataFrame с курсами валют
    """
    file_path = create_file_path(OUTPUT_DIR, "conversion_rates", "xlsx")
    df.to_excel(file_path, index=False)
    logger.info('Курс валют сохранен в %s', file_path.resolve())


def main():
    """Основная функция, точка входа в программу"""
    if not API_KEY:
        raise ValueError("Не найден API_KEY")
    
    logger.info('Скрипт запущен')
    
    BACKUP_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)

    data = fetch_conversion_rates()

    create_json_backup(data)

    df = create_rates_df(data)
    save_df_to_csv(df)
    save_df_to_xlsx(df)
    logging.info('Работа скрипта завершена')


if __name__ == "__main__":
    main()