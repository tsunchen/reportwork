# Reportwork - Report Processing Workflow

PDF report extraction and processing toolkit.

## Features

- Extract tables from PDF reports
- Generate aggregated Word documents
- Support multiple report types (monthrear, quarter, mse)

## Project Structure

```
Reportwork/
├── reportwork.py          # Main entry point
├── pyproject.toml         # Project configuration
├── requirements.txt       # Dependencies
├── shct/
│   ├── pfjt/
│   │   ├── monthrear/
│   │   │   ├── wan_intf/src/
│   │   │   │   ├── tabdf_monthrear.py    # PDF to CSV extraction
│   │   │   │   └── omni_monthrear.py      # CSV to DOCX aggregation
│   │   │   └── thoroughfare/src/
│   │   │       └── pfjt_monthlytailtotalize.py
│   │   └── quarter/
│   │       ├── wan_intf/
│   │       │   ├── max/src/tabdf_wintfmax.py
│   │       │   └── gtoword/src/pfjt_wintfgtoword.py
│   │       └── traffic_steer/
│   │           ├── gtoword/src/pfjt_trafficgtoword.py
│   │           └── proacher/src/pfjt_proacher.py
│   └── mse/
│       └── weekbegin/
│           └── wan_intf/src/mse_wintf_gtoword.py
```

## Dependencies

- Python 3.10+
- pandas 2.0.3
- numpy 1.23.5
- tabula-py
- pymupdf
- python-docx
- lxml
- Java (required for tabula-py)

## Usage

```bash
# Using uv (recommended)
uv run python reportwork.py shct pfjt monthrear wan_intf --date YYYYMMDD-YYYYMMDD

# Using Python directly
python reportwork.py shct pfjt monthrear wan_intf --date YYYYMMDD-YYYYMMDD
```

## Input/Output

- **Input**: PDF report files (`Versa-Analytics-Sites-usage-Report-*.pdf`)
- **Intermediate**: CSV files (`outtab-*.csv`)
- **Output**: Word reports (`Selected_Columns_*.docx`)

## License

MIT