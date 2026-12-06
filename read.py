import csv

MISSING_TOKENS = {"", "NA", "N/A", "null", "NaN", "None", "-"}

BOOL_TRUE = {"true", "yes", "y", "1"}
BOOL_FALSE = {"false", "no", "n", "0"}


def normalize(value):
    cleaned = value.strip()  # clean blank spaces
    if cleaned in MISSING_TOKENS:
        return None
    return cleaned


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames or []   # column names, in file order
        rows = [
            {key: normalize(val) for key, val in raw.items()}
            for raw in reader
        ]
    return headers, rows
