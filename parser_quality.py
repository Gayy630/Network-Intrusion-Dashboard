import csv
import json
import math
from pathlib import Path

from models import FlowRecord, QualityReport, ReportConfig


def load_config(path: str = "config.json") -> ReportConfig:
    with open(path, encoding="utf-8") as file:
        data = json.load(file)
    return ReportConfig(
        raw_dir=data["raw_dir"],
        output_dir=data["output_dir"],
        max_rows_per_file=data["max_rows_per_file"],
        features=data["features"],
        include_labels=data["filters"]["include_labels"],
        min_flow_duration=data["filters"]["min_flow_duration"],
    )


def normalize_label(raw_label: str | None) -> str:
    # Bad encoding turns the dash in "Web Attack – Brute Force" into U+FFFD
    text = (raw_label or "").replace("\ufffd", " ")
    return " ".join(text.split())  # collapse repeated spaces, strip the ends


def parse_number(text: str | None) -> tuple[float | None, str | None]:
    # Returns (number, error). error is None, "cast", "nan" or "inf".
    try:
        number = float(text)  # float() accepts "NaN" and "Infinity" as words
    except (TypeError, ValueError):  # None (missing cell) or "" / "abc"
        return None, "cast"
    if math.isnan(number):
        return None, "nan"
    if math.isinf(number):
        return None, "inf"
    return number, None


def count_error(report: QualityReport, column: str, error: str) -> None:
    if error == "nan":
        counts = report.nan_errors
    elif error == "inf":
        counts = report.inf_errors
    else:
        counts = report.cast_errors
    counts[column] = counts.get(column, 0) + 1


def check_row(row: dict, row_index: int, file_name: str,
              features: list[str], report: QualityReport) -> FlowRecord | None:
    # Returns a FlowRecord if every cell is valid, otherwise None.
    # Bad cells are counted in the report, so no row disappears silently.
    report.total_rows += 1
    label = normalize_label(row.get("Label"))
    row_is_valid = True
    if label == "":
        count_error(report, "Label", "cast")
        row_is_valid = False

    values: dict[str, float] = {}
    for column in features:
        number, error = parse_number(row.get(column))
        if error is None:
            values[column] = number
        else:
            count_error(report, column, error)
            row_is_valid = False

    if not row_is_valid:
        return None
    report.valid_rows += 1
    report.label_counts[label] = report.label_counts.get(label, 0) + 1
    return FlowRecord(file_name, row_index, label, values)


def read_file(path: Path, config: ReportConfig, report: QualityReport) -> list[FlowRecord]:
    records: list[FlowRecord] = []
    with path.open(encoding="utf-8", errors="replace", newline="") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames is None:
            print(f"Skipping empty file: {path.name}")
            return records
        # CIC-IDS2017 headers have stray spaces, e.g. ' Label'
        reader.fieldnames = [name.strip() for name in reader.fieldnames]
        for row_index, row in enumerate(reader, start=1):
            if config.max_rows_per_file is not None and row_index > config.max_rows_per_file:
                break
            record = check_row(row, row_index, path.name, config.features, report)
            if record is not None:
                records.append(record)
    return records


def save_clean_csv(records: list[FlowRecord], features: list[str], output_dir: str) -> Path:
    output_path = Path(output_dir) / "cleaned_flows.csv"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["source_file", "row_index", "Label"] + features)
        for record in records:
            values = [record.features[name] for name in features]
            writer.writerow([record.source_file, record.row_index, record.label] + values)
    return output_path


def print_summary(report: QualityReport) -> None:
    print("\nValid flows per label:")
    for label, count in sorted(report.label_counts.items()):
        print(f"  {label:<25} {count}")
    print("\nQuality report:")
    print(f"  Total rows:   {report.total_rows}")
    print(f"  Valid rows:   {report.valid_rows}")
    print(f"  Invalid rows: {report.total_rows - report.valid_rows}")
    print(f"  NaN by column:               {report.nan_errors}")
    print(f"  Infinity by column:          {report.inf_errors}")
    print(f"  Parse/missing by column:     {report.cast_errors}")


def main() -> None:
    config = load_config()
    csv_files = sorted(Path(config.raw_dir).glob("*.csv"))
    if not csv_files:
        print(f"No CSV files found in {Path(config.raw_dir).resolve()}")
        return

    report = QualityReport()
    records: list[FlowRecord] = []
    for csv_path in csv_files:
        records += read_file(csv_path, config, report)

    output_path = save_clean_csv(records, config.features, config.output_dir)
    print(f"Saved {len(records)} valid rows to {output_path}")
    print_summary(report)


if __name__ == "__main__":
    main()