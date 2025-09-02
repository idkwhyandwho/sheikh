import pandas as pd
import logging
import re

logger = logging.getLogger(__name__)

def clean_data(raw_data):
    """Cleans the raw scraped data and returns a pandas DataFrame."""
    if not raw_data:
        logger.warning("No raw data to process.")
        return pd.DataFrame()

    processed_data = []
    for item in raw_data:
        price_text = item.get('price', '0')
        cleaned_price = re.sub(r'[^\d.]', '', price_text)
        try:
            price_float = float(cleaned_price)
        except ValueError:
            logger.warning(f"Could not convert price '{cleaned_price}' to float for title: {item.get('title')}")
            price_float = 0.0

        item['price'] = price_float
        processed_data.append(item)

    df = pd.DataFrame(processed_data)

    if not df.empty:
        df = df[['title', 'price', 'rating', 'availability']]

    return df

def export_to_json(df, filename="books.json"):
    """Exports a DataFrame to a JSON file."""
    if df.empty:
        logger.warning("DataFrame is empty. Skipping JSON export.")
        return
    try:
        df.to_json(filename, orient='records', indent=4, force_ascii=False)
        logger.info(f"Data successfully exported to {filename}")
    except Exception as e:
        logger.error(f"Failed to export to JSON: {e}")

def export_to_csv(df, filename="books.csv"):
    """Exports a DataFrame to a CSV file."""
    if df.empty:
        logger.warning("DataFrame is empty. Skipping CSV export.")
        return
    try:
        df.to_csv(filename, index=False, encoding='utf-8')
        logger.info(f"Data successfully exported to {filename}")
    except Exception as e:
        logger.error(f"Failed to export to CSV: {e}")

def export_to_excel(df, filename="books.xlsx"):
    """Exports a DataFrame to an Excel file."""
    if df.empty:
        logger.warning("DataFrame is empty. Skipping Excel export.")
        return
    try:
        df.to_excel(filename, index=False, engine='openpyxl')
        logger.info(f"Data successfully exported to {filename}")
    except Exception as e:
        logger.error(f"Failed to export to Excel: {e}")

# This file is intended to be used as a module.
# The main execution logic is in main.py.
