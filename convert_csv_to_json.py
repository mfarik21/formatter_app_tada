# convert_csv_to_json.py

import csv
import json
from datetime import datetime


def parse_date(value):
    """Try to parse multiple date formats into ISO 8601 (YYYY-MM-DDTHH:MM:SSZ)."""
    if not value or value.strip() == "":
        return None

    value = value.strip()

    formats = [
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d",
        "%m/%d/%y %H:%M",
        "%Y-%m-%d %H:%M:%S",
    ]

    for fmt in formats:
        try:
            dt = datetime.strptime(value, fmt)
            return dt.strftime("%Y-%m-%dT%H:%M:%S.000Z")
        except ValueError:
            continue

    return None  # return None if no format matches


def convert_csv_to_json(csv_file, json_file):
    """
    Convert CSV rows into JSON lines based on your schema.
    """
    with open(csv_file, "r", encoding="utf-8-sig") as f_in, open(
        json_file, "w", encoding="utf-8"
    ) as f_out:

        reader = csv.reader(f_in)

        for row in reader:
            # Ensure row has all fields (fill missing values with empty strings)
            row = row + [""] * (11 - len(row))

            data = {
                "id": int(float(row[0])) if row[0].strip() else None,
                "createdAt": parse_date(row[1]),
                "updatedAt": parse_date(row[2]),
                "confirmedAt": parse_date(row[3]),
                "name": row[4].strip() or None,
                "phone": row[5].replace("+", "").strip() if row[5].strip() else None,
                "gender": row[6].strip().capitalize() if row[6].strip() else None,
                "birthday": row[7].strip()[:10] if row[7].strip() else None,
                "active": (
                    (row[8].strip().lower() == "true") if row[8].strip() else None
                ),
                "city": row[9].strip() or None,
                "occupation": row[10].strip() or None,
            }

            # Write the data as a JSON object in the output file (one per line)
            f_out.write(json.dumps(data, ensure_ascii=False) + "\n")

    print("Conversion completed →", json_file)


import sys

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python convert_csv_to_json.py <input_csv> <output_json>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    convert_csv_to_json(input_file, output_file)
