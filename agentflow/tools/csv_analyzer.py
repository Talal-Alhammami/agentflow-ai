import csv
import math
from statistics import mean

from pydantic import BaseModel, Field

from agentflow.tools.file_reader import safe_path


# 1. Validate input
class CSVInput(BaseModel):
    filename: str = Field(min_length=1)
    column: str = Field(min_length=1)


# 2. Main CSV analyzer tool
def analyze_csv(filename: str, column: str) -> str:

    # Validate arguments
    data = CSVInput(filename=filename, column=column)

    # Resolve safe file path
    path = safe_path(data.filename)

    # Allow CSV files only
    if path.suffix.lower() != ".csv":
        raise ValueError("Only CSV files supported")

    # Check file existence
    if not path.is_file():
        raise FileNotFoundError("CSV file not found")

    # Limit file size to 1 MB
    if path.stat().st_size > 1_000_000:
        raise ValueError("CSV exceeds 1 MB")

    # Read CSV
    with path.open(encoding="utf-8-sig", newline="") as file:

        reader = csv.DictReader(file)

        if data.column not in (reader.fieldnames or []):
            raise ValueError(f"Column '{data.column}' not found")

        values = []

        for row in reader:
            value = row.get(data.column, "")

            if value is not None and value.strip():
                number = float(value)

                if not math.isfinite(number):
                    raise ValueError("Non-finite number found")

                values.append(number)

    # Handle empty data
    if not values:
        return "No numeric values found"

    # Return statistics
    return (
        f"Column: {data.column}\n"
        f"Count: {len(values)}\n"
        f"Average: {mean(values):.2f}\n"
        f"Minimum: {min(values)}\n"
        f"Maximum: {max(values)}"
    )