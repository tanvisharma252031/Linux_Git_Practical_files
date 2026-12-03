"""Module for calculating statistics from CSV files."""

import pandas as pd


def load_csv_column(file_name: str, column: str) -> pd.Series:
    """Read a CSV file and return the selected column as numeric data."""
    data = pd.read_csv(file_name)

    if column not in data.columns:
        raise ValueError(f"Column '{column}' not found in CSV file.")

    values = pd.to_numeric(data[column], errors="coerce")
    return values.dropna()


def calculate_statistics(values: pd.Series) -> tuple[float, float]:
    """Calculate and return the mean and median."""
    mean = float(values.mean())
    median = float(values.median())
    return mean, median


def analyze_csv(file_name: str, column: str) -> tuple[float, float]:
    """Read a CSV column and calculate its mean and median."""
    values = load_csv_column(file_name, column)
    return calculate_statistics(values)


if __name__ == "__main__":
    result = analyze_csv("data.csv", "Marks")
    print("Mean:", result[0])
    print("Median:", result[1])
