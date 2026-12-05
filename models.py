from dataclasses import dataclass, field


@dataclass
class ReportConfig:
    raw_dir: str
    output_dir: str
    max_rows_per_file: int | None  # None means read all rows
    features: list[str]
    include_labels: list[str]  # empty list means include all labels
    min_flow_duration: float


@dataclass
class FlowRecord:
    source_file: str
    row_index: int  # 1-based row number inside the file (header not counted)
    label: str
    features: dict[str, float]


@dataclass
class QualityReport:
    total_rows: int = 0
    valid_rows: int = 0
    # Each dict maps column name -> number of bad cells in that column
    nan_errors: dict[str, int] = field(default_factory=dict)
    inf_errors: dict[str, int] = field(default_factory=dict)
    cast_errors: dict[str, int] = field(default_factory=dict)  # empty/missing/non-numeric
    label_counts: dict[str, int] = field(default_factory=dict)  # valid rows per label