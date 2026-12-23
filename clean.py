import pandas as pd
from ydata_profiling import ProfileReport
from pathlib import Path

file_path = Path(input("Enter file path: "))

extension = file_path.suffix.lower()

if extension == ".csv":
    data = pd.read_csv(file_path)

elif extension in [".xlsx", ".xls"]:
    data = pd.read_excel(file_path)

elif extension == ".json":
    data = pd.read_json(file_path)

elif extension == ".txt":
    data = pd.read_csv(file_path, sep="\t")

else:
    raise ValueError(f"Unsupported file format: {extension}")

print(data.head())

# Generate a profile report
profile = ProfileReport(file_path, title="Data Profile Report")
profile.to_file("data_profile_report.html")