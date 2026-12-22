import json, logging
from pathlib import Path

def load_expenses(file_path):
    obj = Path(file_path)
    try:
        with open(obj, "r") as file:
            contents = json.load(file)
            logging.info("Expenses loaded successfully")
            return contents
    except FileNotFoundError:
        logging.error("Error: File Not Found")
    except json.JSONDecodeError:
        logging.error("Error: Invalid JSON format")