# 📊 Data Quality Automation Toolkit

> A modular Python application that automates CSV data validation, quality reporting, and clean/invalid dataset export.

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)
[![CI](https://img.shields.io/badge/CI-GitHub%20Actions-success)](https://github.com/NishantPatel-09/data-quality-automation-toolkit/actions)
[![Tests](https://img.shields.io/badge/Tests-40%20passed-orange)](https://github.com/NishantPatel-09/data-quality-automation-toolkit)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

## 🎯 Project Overview

Data quality checks are often repetitive when datasets arrive from different sources. This project automates a small but realistic data-quality workflow:

1. Load a CSV dataset.
2. Detect or accept its delimiter.
3. Validate the required schema.
4. Normalize selected column types.
5. Run four data-quality validation rules.
6. Generate console, TXT, and JSON validation results.
7. Identify invalid rows using a combined Boolean mask.
8. Export clean and invalid datasets.
9. Preserve the source delimiter during export.
10. Record application activity through structured logging.

The project was intentionally developed as a modular software application rather than a single script, with separate modules for reading, validation, reporting, exporting, logging, configuration, utilities, and exception handling.

---

## 💼 Problem Statement

CSV datasets used for reporting, analytics, and downstream processing can contain issues such as:

- Missing values
- Duplicate records
- Invalid email addresses
- Negative sales values
- Unsupported file types
- Missing required columns
- Empty or malformed input files

Manual checks are repetitive, inconsistent, and difficult to scale.

The toolkit provides a reusable command-line workflow that detects these issues and separates valid and invalid records for further processing.

---

## ✨ Key Features

### 📥 CSV ingestion

- CSV input through a command-line interface
- Automatic delimiter detection
- Supported delimiters:
  - `,`
  - `;`
  - `|`
  - tab (`\t`)
- Optional explicit delimiter through the reader API
- UTF-8 input handling
- Required-column schema validation
- Controlled handling of missing, empty, unsupported, and malformed files

### 🔍 Data validation

Four validation rules are currently implemented:

| Rule | Purpose |
|---|---|
| Missing Values | Identifies rows containing one or more missing values |
| Duplicate Rows | Identifies duplicate occurrences after the first record |
| Email Validation | Checks the configured email column against the supported email pattern |
| Negative Values | Identifies negative values in the `Sales` column |

Each rule returns a structured `ValidationResult` containing:

- Rule name
- PASS/FAIL status
- Number of affected rows
- Human-readable details

### 🧹 Dataset cleaning

The validation engine produces a combined invalid-row Boolean mask.

Rows marked `True` are considered invalid because they failed at least one validation rule.

The clean dataset contains only rows that pass all rules.

### 📤 Dataset export

The toolkit exports:

- Clean records
- Invalid records

Export filenames can be timestamped, and the original source delimiter is preserved for generated CSV files.

### 📑 Reporting

Validation results can be:

- Displayed in the console
- Written to a TXT report
- Written to a JSON report

### 📝 Logging

Application activity is recorded in:

```text
logs/application.log
```

Expected application/input conditions are handled separately from unexpected exceptions to keep normal error messages readable while retaining logging for troubleshooting.

### ⚠️ Custom exceptions

The project defines a small domain-specific exception hierarchy:

- `DataQualityToolkitError`
- `InvalidFileTypeError`
- `DatasetReadError`
- `ValidationError`
- `ExportError`
- `InvalidSchemaError`

---

## 🏗️ Architecture

The project follows a modular architecture with separation of responsibilities:

```text
                    ┌─────────────────────┐
                    │      CLI / main     │
                    │      main.py        │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │       reader.py     │
                    │ Load + schema check │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │     validator.py    │
                    │ Validation + masks  │
                    └──────┬────────┬─────┘
                           │        │
                 ┌─────────┘        └─────────┐
                 ▼                            ▼
       ┌──────────────────┐          ┌──────────────────┐
       │   reporter.py    │          │   exporter.py    │
       │ TXT / JSON / CLI │          │ Clean / Invalid  │
       └──────────────────┘          └──────────────────┘
                 │                            │
                 ▼                            ▼
             reports/                     data/output/

       logger.py  →  logs/application.log
       config.py  →  shared configuration
       utils.py   →  reusable helper functions
       exceptions.py → domain-specific errors
```

### Module responsibilities

| Module | Responsibility |
|---|---|
| `main.py` | CLI entry point and application workflow |
| `reader.py` | File loading, delimiter detection, schema validation, type normalization |
| `validator.py` | Validation rules, invalid-row mask, dataset cleaning |
| `reporter.py` | Console, TXT, and JSON validation reporting |
| `exporter.py` | Clean/invalid dataset export and output filename generation |
| `logger.py` | Application logging configuration |
| `config.py` | Paths, supported file types, required columns, delimiters, encoding |
| `utils.py` | Reusable helper functions |
| `exceptions.py` | Domain-specific exception hierarchy |

---

## 🔄 Application Workflow

```text
Input CSV
   │
   ▼
Detect / select delimiter
   │
   ▼
Load with Pandas
   │
   ▼
Validate required schema
   │
   ▼
Normalize selected column types
   │
   ▼
Run 4 validation rules
   │
   ├───────────────┐
   ▼               ▼
Reports       Invalid-row mask
   │               │
   ├─ TXT          ├─ Clean rows
   └─ JSON         └─ Invalid rows
                       │
                       ▼
                    CSV exports
```

---

## 📂 Project Structure

```text
data-quality-automation-toolkit/
│
├── .github/
│   └── workflows/
│       └── python.yml
│
├── assets/
│   └── images/
│       ├── application_log.png
│       ├── project_structure.png
│       ├── report_json.png
│       ├── report_txt.png
│       └── terminal.png
│
├── data/
│   ├── sample/
│   │   └── sales.csv
│   └── output/
│       ├── clean/
│       └── invalid/
│
├── logs/
│   └── application.log          # Generated at runtime
│
├── reports/
│   ├── validation_report.txt    # Generated at runtime
│   └── validation_report.json   # Generated at runtime
│
├── src/
│   ├── config.py
│   ├── exceptions.py
│   ├── exporter.py
│   ├── logger.py
│   ├── main.py
│   ├── reader.py
│   ├── reporter.py
│   ├── utils.py
│   └── validator.py
│
├── tests/
│   ├── conftest.py
│   ├── test_exporter.py
│   ├── test_reader.py
│   ├── test_reporter.py
│   ├── test_utils.py
│   └── test_validator.py
│
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

> `logs/`, `reports/`, and generated output files are runtime artifacts and are not intended to be committed to the repository.

---

## 📸 Demo

The repository contains screenshots demonstrating the main capabilities of the toolkit.

### CLI Execution

![Terminal execution](assets/images/terminal.png)

### Validation Report

![Text validation report](assets/images/report_txt.png)

### JSON Report

![JSON validation report](assets/images/report_json.png)

### Application Logging

![Application log](assets/images/application_log.png)

### Project Structure

![Project structure](assets/images/project_structure.png)

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Pandas | Tabular data loading and processing |
| `pathlib` | File and directory handling |
| `csv` | Delimiter detection |
| `argparse` | CLI argument parsing |
| `logging` | Application logging |
| `dataclasses` | Structured validation results |
| `json` | JSON report generation |
| Pytest | Automated testing |
| Git | Version control |
| GitHub Actions | Continuous integration |

---

## ⚙️ Configuration

Central configuration is maintained in `src/config.py`.

Current configuration includes:

- Supported file type: `.csv`
- Default encoding: UTF-8
- Required columns:
  - `OrderID`
  - `Customer`
  - `Email`
  - `Sales`
- Supported delimiters:
  - comma
  - semicolon
  - pipe
  - tab

The reader stores the detected/used source delimiter in DataFrame metadata so that the exporter can preserve it.

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/NishantPatel-09/data-quality-automation-toolkit.git
cd data-quality-automation-toolkit
```

### 2. Create a virtual environment

#### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install project dependencies

```bash
python -m pip install -r requirements.txt
```

`requirements.txt` contains the project's runtime and test dependencies.

---

## ▶️ Run the Application

From the repository root:

```bash
python src/main.py --input data/sample/sales.csv
```

### Verbose option

The CLI also accepts:

```bash
python src/main.py --input data/sample/sales.csv --verbose
```

> The `--verbose` flag enables detailed logging in the console while the application continues to write application logs to the configured log file.

### CLI arguments

| Argument | Required | Description |
|---|:---:|---|
| `--input` | Yes | Path to the input CSV file |
| `--verbose` | No | Enables the verbose CLI option |

---

## 📋 Sample Dataset

The demonstration dataset is:

```text
data/sample/sales.csv
```

It uses the pipe (`|`) delimiter and intentionally contains several quality issues, including:

- Duplicate records
- Missing values
- Invalid email data
- A negative sales value

This makes it useful for demonstrating the complete validation and export workflow.

---

## 📊 Validation Results

Each validation produces a structured result.

Example:

```text
Rule                    Status    Rows    Details
---------------------------------------------------------------------------
Missing Values          FAIL      2       2 rows contain 3 missing values.
Duplicate Rows          FAIL      1       1 duplicate rows detected.
Email Validation        FAIL      2       2 rows contain invalid email addresses.
Negative Values         FAIL      1       1 rows contain negative value.
```

The `Rows` value represents **affected rows**, rather than the total number of individual invalid values.

---

## 📤 Generated Outputs

### Reports

```text
reports/
├── validation_report.txt
└── validation_report.json
```

### Exported datasets

```text
data/output/
├── clean/
│   └── clean_sales_YYYYMMDD_HHMMSS.csv
└── invalid/
    └── invalid_sales_YYYYMMDD_HHMMSS.csv
```

The exported datasets preserve the delimiter used by the input dataset.

### Logs

```text
logs/
└── application.log
```

---

## 🧪 Testing

The project currently contains **40 automated tests** covering the reader, validator, reporter, exporter, and utility functionality.

Run the complete test suite from the repository root:

```bash
python -m pytest
```

Expected result:

```text
40 passed
```

### Test modules

| Test file | Focus |
|---|---|
| `test_reader.py` | File loading, empty files, missing files, invalid extensions |
| `test_validator.py` | Validation rules, combined invalid mask, dataset cleaning |
| `test_reporter.py` | TXT and JSON report generation |
| `test_exporter.py` | Clean/invalid exports and invalid-mask validation |
| `test_utils.py` | Utility/helper functions |
| `conftest.py` | Shared pytest fixtures and test import configuration |

### CI

GitHub Actions runs the automated test suite on:

- Pushes
- Pull requests

The workflow currently uses Python 3.11 on Ubuntu and installs the project's dependencies before running Pytest.

---

## 🧯 Error Handling

The application distinguishes expected input/application conditions from unexpected failures.

Examples of expected conditions include:

- Missing input file
- Unsupported file extension
- Empty CSV file
- Missing required columns
- CSV parsing problems

For expected application conditions, the CLI displays a concise:

```text
Application Error: ...
```

message rather than exposing an unnecessary traceback to the user.

Unexpected exceptions are logged with exception details to support troubleshooting.

---

## 🧠 Engineering Decisions

### Why Pandas?

Pandas provides convenient tabular data loading, type conversion, filtering, and row-level processing while keeping the validation implementation readable.

### Why `pathlib`?

`pathlib` provides an object-oriented approach to paths and directory operations and avoids excessive manual path-string manipulation.

### Why separate validation from reporting?

`validator.py` determines whether data violates quality rules.

`reporter.py` presents those results.

This separation keeps business logic independent from presentation/output logic and makes both components easier to test.

### Why a combined invalid-row mask?

Each row-level rule can identify affected records independently. Combining those masks creates one consistent definition of an invalid record that can be reused by:

- Dataset cleaning
- Invalid-row export
- Processing summaries

### Why preserve the source delimiter?

The toolkit may receive pipe-, semicolon-, tab-, or comma-delimited CSV data. Preserving the source delimiter prevents the export process from silently changing the dataset's format.

### Why custom exceptions?

Domain-specific exceptions make expected application failures easier to identify and handle without relying exclusively on generic exceptions.

---

## 🧪 Quality & Reliability

The project has been developed with an emphasis on:

- Modular responsibilities
- Reusable functions
- Explicit validation rules
- Controlled exception handling
- Structured logging
- Automated tests
- Git-based version control
- Continuous integration
- Clear separation between runtime artifacts and source code

The current verified local test result is:

```text
40 passed
```

---

## ⚠️ Current Limitations

The current release focuses on CSV-based data-quality automation.

It does not currently provide:

- Excel input support
- JSON input support
- Database connectivity
- REST API ingestion
- Authentication
- Distributed processing
- Cloud deployment
- Large-scale chunked processing

The project is intentionally designed as a small-to-medium dataset automation toolkit and portfolio project.

---

## 🗺️ Roadmap

Potential future enhancements include:

### Data sources
- Excel (`.xlsx`) support
- JSON input
- Database connectivity
- API-based ingestion

### Validation
- Date validation
- Phone-number validation
- Configurable validation rules
- Cross-column validation
- Threshold-based quality rules

### Reporting
- HTML reports
- Interactive dashboards
- PDF reports
- Email notifications

### Scalability
- Chunked CSV processing
- Parallel validation
- Progress reporting

### Deployment
- Docker support
- REST API
- Streamlit dashboard
- Cloud deployment

These are future possibilities, not current features.

---

## 🔐 Security & Data Handling

The toolkit is designed to process local CSV files supplied by the user.

The repository's demonstration data is synthetic/sample data. Runtime logs and generated reports/exports are treated as generated artifacts and should not be committed when they contain sensitive or production data.

Before publishing a dataset or screenshot, verify that it does not expose:

- Personal information
- Credentials
- Tokens
- Production customer data
- Private filesystem information

---

## 📜 Versioning

The project follows Semantic Versioning:

```text
MAJOR.MINOR.PATCH
```

Current release history includes:

| Version | Description |
|---|---|
| `v1.0.0` | Stable foundation including CSV reading, validation, reporting, exporting, CLI, logging, tests, and CI |

The repository also uses Git tags to mark releases.

---

## 📌 Project Status

**Current status: Active development**

The v1.0.0 foundation is complete and the project is being incrementally improved with additional validation, reporting, testing, and engineering capabilities.

---

## 👨‍💻 Author

### Nishant Patel

Computer Science Engineer interested in:

- Software Engineering
- Data Engineering
- Data Analytics
- Python Development
- Automation
- Building reliable data solutions

### Connect

- GitHub: [NishantPatel-09](https://github.com/NishantPatel-09)
- LinkedIn: [Nishant Patel](https://www.linkedin.com/in/nishant-patel-np/)

---

## 📄 License

This project is licensed under the MIT License.

See [LICENSE](LICENSE) for the complete license text.

---

## ⭐ Final Note

This project was built to practice software engineering through a realistic data-processing problem rather than as a one-off script.

The implementation focuses on making the application:

- understandable,
- testable,
- maintainable,
- reusable, and
- extensible.

Feedback and suggestions are welcome.

If you find the project useful or interesting, consider giving the repository a ⭐.
