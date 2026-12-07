"""Ohio Unemployment Plot

Author: Aayush Pande
Purpose: Read the provided OHUR.csv data and save a monthly unemployment plot.
Starter code: None. The CSV file was provided with the course assignment.
Date: December 6, 2026
"""

import csv
import datetime
from pathlib import Path

import matplotlib.pyplot as plt


def main():
    project_dir = Path(__file__).resolve().parent
    csv_path = project_dir / "OHUR.csv"
    image_path = project_dir / "ohio_unemployment.png"

    dates = []
    unemployment_rates = []

    with csv_path.open(newline="", encoding="utf-8-sig") as csv_file:
        reader = csv.reader(csv_file)
        header = next(reader)

        # Inspect the header so the two columns can be found by name.
        column_indexes = {}
        for index, column_name in enumerate(header):
            column_indexes[column_name.strip().upper()] = index

        date_index = column_indexes["DATE"]
        rate_index = column_indexes["OHUR"]

        for row in reader:
            try:
                date = datetime.datetime.strptime(row[date_index], "%Y-%m-%d")
                rate = float(row[rate_index])
            except (IndexError, ValueError):
                # Skip an incomplete row or a value that cannot be converted.
                continue

            dates.append(date)
            unemployment_rates.append(rate)

    if not dates:
        raise ValueError("OHUR.csv does not contain any valid data rows.")

    figure, axes = plt.subplots(figsize=(11, 5))
    axes.plot(dates, unemployment_rates, color="steelblue", linewidth=1.4)
    axes.set_title("Ohio Unemployment (by Month): 1976 - 2022")
    axes.set_xlabel("Date")
    axes.set_ylabel("Unemp Rate")
    axes.grid(True, alpha=0.3)
    figure.autofmt_xdate()
    figure.tight_layout()
    figure.savefig(image_path, dpi=150)
    plt.close(figure)


if __name__ == "__main__":
    main()