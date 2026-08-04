# 📊 Data Quality Automation Toolkit

> **A modular Python application that automates CSV data validation, quality reporting, and dataset cleaning using software engineering best practices.**

![Python](https://img.shields.io/badge/Python-3.11+-blue)
![Status](https://img.shields.io/badge/Status-Active-success)
![License](https://img.shields.io/badge/License-MIT-green)
![Testing](https://img.shields.io/badge/Testing-Pytest-orange)

---

### Skills Demonstrated

- Python Programming
- Object-Oriented Programming (OOP)
- Pandas
- CSV Data Processing
- Data Validation
- Data Cleaning
- Modular Software Architecture
- Exception Handling
- Logging
- Unit Testing (Pytest)
- Git & GitHub Workflow
- Command-Line Interfaces (CLI)
- Clean Code Principles

---

# 📖 Why This Project?

Data quality is one of the most common challenges in analytics and data engineering workflows.

While working with retail datasets at **NielsenIQ**, I frequently encountered issues such as:

- Missing values
- Duplicate records
- Invalid email addresses
- Inconsistent data
- Negative numeric values
- Manual validation efforts

These repetitive quality checks inspired me to build a reusable Python toolkit capable of automatically validating datasets and generating actionable reports.

Rather than creating a one-time script, I approached the project like a small production application by applying software engineering principles including:

- Modular architecture
- Separation of concerns
- Structured logging
- Custom exception handling
- Unit testing
- Reusable utility functions
- Version control with Git

The result is a lightweight yet extensible toolkit suitable for learning software engineering fundamentals while solving a realistic business problem.

---

# 💼 Business Problem

Organizations often receive CSV datasets from multiple systems, vendors, or business teams.

Before this data can be used for:

- Reporting
- Business Intelligence
- Analytics
- Machine Learning
- Data Warehousing

it must first be validated for quality.

Manual validation is:

- Time-consuming
- Error-prone
- Difficult to scale
- Inconsistent across users

This project automates common validation rules, helping analysts quickly identify problematic records while producing clean datasets ready for downstream processing.

---

# ✅ Solution Overview

The **Data Quality Automation Toolkit** performs the following operations:

1. Reads a CSV dataset.
2. Validates common data quality rules.
3. Detects problematic records.
4. Generates detailed validation reports.
5. Exports a cleaned dataset.
6. Exports invalid records separately.
7. Logs the execution process.

The modular architecture makes it easy to extend the toolkit with additional validation rules in future releases.

---

# ✨ Key Features

## 📂 Dataset Processing

- CSV file ingestion
- Automatic file validation
- Configurable input datasets

---

## 🔍 Data Validation

- Missing value detection
- Duplicate row detection
- Invalid email detection
- Negative numeric value detection

---

## 📑 Reporting

- Console summary
- Text report generation
- JSON report generation

---

## 📤 Export

- Clean dataset export
- Invalid record export
- Timestamped filenames

---

## ⚙️ Software Engineering

- Modular architecture
- Single Responsibility Principle
- Reusable components
- Reusable Utility Functions
- Structured logging
- Custom exceptions
- Utility helper functions
- Command-line interface
- Unit testing with Pytest
- Clean project structure
- Separation of Concerns
- Logging
- Git Version Control
- Semantic Versioning
- GitHub Actions (CI)

---

# 🏗️ System Architecture

The toolkit follows a modular architecture where each module is responsible for a single task. This improves maintainability, readability, and testability while making it easier to extend the application with additional validation rules.

```mermaid
flowchart TD

A[CSV Dataset] --> B[CSV Reader]

B --> C[Validation Engine]

C --> D[Missing Value Check]
C --> E[Duplicate Row Check]
C --> F[Email Validation]
C --> G[Negative Value Check]

D --> H[Validation Results]
E --> H
F --> H
G --> H

H --> I[Report Generator]

H --> J[Dataset Cleaner]

I --> K[Text Report]
I --> L[JSON Report]

J --> M[Clean Dataset]

J --> N[Invalid Records]

K --> O[Reports Folder]
L --> O

M --> P[Output Folder]
N --> P

style A fill:#E3F2FD
style C fill:#FFF3E0
style H fill:#E8F5E9
style I fill:#F3E5F5
style J fill:#F3E5F5
```

---

# 🔄 Application Workflow

The following workflow illustrates how a dataset moves through the application.

```mermaid
flowchart LR

Start([Start])

Start --> ReadCSV

ReadCSV[Read CSV Dataset]

ReadCSV --> Validate

Validate[Run Validation Rules]

Validate --> Reports

Reports[Generate Reports]

Reports --> Clean

Clean[Create Clean Dataset]

Clean --> Export

Export[Export Files]

Export --> End([Finish])
```

---

# 📂 Folder Structure

```text
data-quality-automation-toolkit/

├── .github/
│   └── workflows/
│       └── python.yml
│
├── data/
│   ├── sample/
│   │   ├── sales_data.csv
│   │   └── invalid_sales_data.csv
│   │
│   └── output/                 # Generated during runtime
│
├── logs/                       # Runtime logs (Git ignored)
│
├── reports/                    # Validation reports (Git ignored)
│
├── src/
│   ├── __init__.py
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
├── CHANGELOG.md
├── LICENSE
├── README.md
└── requirements.txt
```

---

# 📦 Module Responsibilities

| Module | Responsibility |
|---------|----------------|
| **main.py** | Application entry point and command-line interface |
| **reader.py** | Reads CSV datasets and validates input files |
| **validator.py** | Executes all data quality validation rules |
| **reporter.py** | Generates text and JSON validation reports |
| **exporter.py** | Exports cleaned datasets and invalid records |
| **logger.py** | Configures application logging |
| **utils.py** | Shared utility/helper functions |
| **exceptions.py** | Custom exception hierarchy |
| **config.py** | Centralized project configuration |

---

# 🔀 Data Flow

The following sequence illustrates how data moves through the system.

```text
CSV File
    │
    ▼
reader.py
    │
    ▼
Pandas DataFrame
    │
    ▼
validator.py
    │
    ├──────────────┐
    ▼              ▼
reporter.py    exporter.py
    │              │
    ▼              ▼
Reports      Clean Dataset
             Invalid Dataset
```

---

# 🛠️ Technology Stack

## Programming Language

- Python 3.11+

---

## Libraries

| Library | Purpose |
|----------|---------|
| Pandas | CSV processing and data manipulation |
| pathlib | Cross-platform file handling |
| logging | Structured application logging |
| argparse | Command-line interface |
| dataclasses | Structured validation results |
| json | JSON report generation |
| pytest | Unit testing |

---

# 📊 Project Metrics

| Metric | Value |
|---------|------:|
| Programming Language | Python |
| Core Modules | 9 |
| Validation Rules | 4 |
| Report Formats | 2 |
| Export Formats | CSV |
| Unit Test Framework | Pytest |
| Architecture Style | Modular |
| Logging | Enabled |
| CLI Support | Yes |
| License | MIT |

---

# 🎯 Skills Demonstrated

## Programming

- Python
- Object-Oriented Programming
- Exception Handling
- File Processing
- Data Structures

---

## Data Engineering

- CSV Processing
- Data Validation
- Data Cleaning
- Data Export
- Report Generation

---

## Software Engineering

- Modular Design
- Clean Code
- Logging
- Testing
- Git Workflow
- Documentation
- Command-Line Applications

---

# 💡 Design Philosophy

This project was intentionally designed to resemble a lightweight production application rather than a collection of standalone scripts.

The primary design goals were:

- Maintainability
- Readability
- Testability
- Extensibility
- Reusability

Each module has a single, clearly defined responsibility, making it easier to modify or extend the application without affecting unrelated components.

---

# 🚀 Project Evolution

This project was developed incrementally using a feature-based workflow to simulate a real software development lifecycle.

```text
Version 0.1
│
├── Initial project structure
│
├── CSV Reader Module
│
├── Validation Engine
│
├── Report Generator
│
├── Dataset Export Module
│
├── Command-Line Interface (CLI)
│
├── Logging & Configuration
│
├── Utility Functions
│
├── Custom Exceptions
│
├── Unit Testing
│
└── 📦 Version 1.0.0
```

This iterative development approach made the project easier to design, test, review, and extend.

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone https://github.com/NishantPatel-09/data-quality-automation-toolkit.git
```

---

## 2. Navigate to the Project

```bash
cd data-quality-automation-toolkit
```

---

## 3. Create a Virtual Environment

### Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Verify Installation

```bash
python --version
```

Recommended version:

```
Python 3.11+
```

---

# ▶️ Running the Application

Run the toolkit using:

```bash
python src/main.py --input data/sample/sales_data.csv
```

For verbose execution:

```bash
python src/main.py --input data/sample/sales_data.csv --verbose
```

---

# 📥 Command-Line Arguments

| Argument | Required | Description |
|----------|:--------:|-------------|
| `--input` | ✅ | Path to the CSV dataset |
| `--verbose` | ❌ | Enables detailed logging |

---

# 📋 Sample Dataset

The repository contains sample datasets for demonstration and testing.

```text
data/
└── sample/
    │
    ├── sales_data.csv
    │
    └── invalid_sales_data.csv
```

These datasets intentionally include common data quality issues such as:

- Missing values
- Duplicate records
- Invalid email addresses
- Negative numeric values

to demonstrate the validation engine.

---

# 🔎 Validation Rules

The toolkit currently performs the following validations.

| Rule | Description | Output |
|------|-------------|--------|
| Missing Values | Detects empty fields | PASS / FAIL |
| Duplicate Rows | Detects duplicate records | PASS / FAIL |
| Invalid Emails | Validates email format | PASS / FAIL |
| Negative Values | Detects unexpected negative numbers | PASS / FAIL |

---

# 📤 Generated Outputs

After execution, the toolkit generates the following artifacts.

## Reports

```text
reports/
│
├── validation_report.txt
|
└── validation_report.json
```

---

## Exported Data

```text
data/
└── output/
    │
    ├── clean/
    │   └── clean_dataset_YYYYMMDD_HHMMSS.csv
    │
    └── invalid/
        └── invalid_dataset_YYYYMMDD_HHMMSS.csv
```

---

## Logs

```text
logs/
|
└── application.log
```

---

# 📊 Example Console Output

```text
================================================

Data Quality Automation Toolkit

================================================

Dataset Loaded Successfully

Running Validation Rules...

✔ Missing Values ........ PASS

✔ Duplicate Rows ........ PASS

✔ Email Validation ...... FAIL

✔ Negative Values ....... PASS

Validation Complete.

Reports Generated.

Clean Dataset Exported.

Invalid Records Exported.

Execution Completed Successfully.
```

---

# 📄 Example JSON Report

```json
[
  {
    "rule": "Missing Values",
    "status": "PASS",
    "affected_rows": 0,
    "message": "No missing values detected."
  },
  {
    "rule": "Email Validation",
    "status": "FAIL",
    "affected_rows": 2,
    "message": "Invalid email addresses found."
  }
]
```

---

# 📄 Example Text Report

```text
============================

Validation Report

============================

Rule                 Status

---------------------------------

Missing Values       PASS

Duplicate Rows       PASS

Email Validation     FAIL

Negative Values      PASS

---------------------------------

Summary

PASS : 3

FAIL : 1
```

---

# 🔍 Error Handling

The toolkit provides descriptive error messages for common issues.

Examples include:

- File not found
- Invalid file extension
- Empty dataset
- CSV parsing errors
- Export failures

Custom exceptions are used to improve readability and debugging.

---

# 🧪 Running the Test Suite

Run all tests:

```bash
pytest
```

Run with verbose output:

```bash
pytest -v
```

Generate a coverage report (optional):

```bash
pytest --cov=src
```

---

# ✅ Expected Results

After a successful run, you should have:

```text
✔ Validation completed

✔ Reports generated

✔ Clean dataset exported

✔ Invalid rows exported

✔ Log file generated

✔ No unhandled exceptions
```

---

# 📈 Performance Notes

The current implementation is designed for:

- Small to medium-sized CSV datasets
- Educational purposes
- Portfolio demonstrations
- Learning software engineering practices

For very large datasets (millions of rows), future versions may incorporate:

- Chunked processing
- Parallel execution
- Database-backed validation
- Distributed processing frameworks

---

# 🔒 Current Limitations

Version **1.0.0** intentionally focuses on core functionality.

The project currently does **not** include:

- Database integration
- Excel file support
- REST APIs
- Authentication
- Distributed processing
- Cloud deployment

These enhancements are planned for future versions.

---

# 🧪 Quality Assurance

This project was developed with an emphasis on writing maintainable, reliable, and testable code.

Rather than only verifying that the application works, the testing strategy focuses on validating the expected behaviour of each module independently.

The project follows a modular testing approach where every major component has its own dedicated test file.

---

# 🧩 Testing Strategy

The application is tested at the module level using **Pytest**.

Each module is validated independently to ensure that changes in one component do not unintentionally affect another.

| Module | Test Coverage |
|---------|---------------|
| CSV Reader | File validation, CSV loading, error handling |
| Validation Engine | All validation rules |
| Report Generator | Text & JSON report generation |
| Export Module | Dataset export functionality |
| Utility Functions | Helper functions and reusable logic |

---

# 📂 Test Structure

```text
tests/
|
├── conftest.py
|
├── test_reader.py
|
├── test_validator.py
|
├── test_reporter.py
|
├── test_exporter.py
|
└── test_utils.py
```

---

# ✅ Testing Philosophy

The project follows three levels of testing.

## 1. Functional Tests

Verifies that features work correctly under normal conditions.

Examples:

- Read a valid CSV file
- Generate reports successfully
- Export clean datasets

---

## 2. Defensive Tests

Ensures the application handles invalid inputs gracefully.

Examples:

- Missing files
- Unsupported file extensions
- Empty datasets
- Invalid email addresses

---

## 3. Edge Case Tests

Validates application behaviour under unusual conditions.

Examples:

- Duplicate records
- Missing values
- Negative numeric values
- Empty strings

---

# 📈 Code Quality Practices

The project follows several software engineering best practices.

## ✔ Modular Architecture

Each module has a single responsibility.

This makes the project:

- Easier to maintain
- Easier to test
- Easier to extend

---

## ✔ Meaningful Naming

Functions, variables, and modules use descriptive names that clearly communicate their purpose.

Example:

```python
generate_output_filename()

check_missing_values()

export_invalid_rows()
```

---

## ✔ Exception Handling

The application uses custom exceptions to improve readability and simplify debugging.

Instead of relying only on generic Python exceptions, project-specific exceptions communicate failures more clearly.

Examples include:

- InvalidFileTypeError
- DatasetReadError
- ValidationError
- ExportError

---

## ✔ Structured Logging

Instead of relying on `print()` statements, the project uses Python's `logging` module.

Benefits include:

- Easier debugging
- Better traceability
- Timestamped execution history
- Production-friendly logging

Generated logs are stored in:

```text
logs/application.log
```

---

## ✔ Utility Functions

Reusable functionality has been extracted into `utils.py`.

Examples include:

- Email validation
- Timestamp generation
- Output filename generation
- Directory creation

This reduces code duplication and improves maintainability.

---

# 🔄 Continuous Integration

The repository includes a GitHub Actions workflow that automatically executes the test suite whenever changes are pushed.

Workflow:

```text
Push Code
      │
      ▼
Install Dependencies
      │
      ▼
Run Pytest
      │
      ▼
Report Status
```

This helps ensure that new changes do not break existing functionality.

---

# 📊 Quality Checklist

Before every release, the following checks should pass.

| Check | Status |
|--------|:------:|
| Project builds successfully | ✅ |
| Unit tests pass | ✅ |
| README updated | ✅ |
| CHANGELOG updated | ✅ |
| No generated files committed | ✅ |
| Logging configured | ✅ |
| Exception handling implemented | ✅ |
| Repository structure verified | ✅ |

---

# 🏛️ Software Engineering Principles

The project follows several widely accepted engineering principles.

### Separation of Concerns

Reading data, validating data, generating reports, and exporting datasets are handled by different modules.

---

### Single Responsibility Principle

Each module focuses on one primary responsibility.

---

### Reusability

Shared functionality is implemented once and reused throughout the application.

---

### Maintainability

The project structure allows new validation rules or report formats to be added with minimal changes.

---

### Extensibility

Future enhancements such as database support or Excel processing can be added without major architectural changes.

---

# 🎯 Design Decisions

## Why Pandas?

Pandas provides efficient CSV processing while keeping the implementation concise and readable.

---

## Why Pathlib?

`pathlib` offers a modern, object-oriented approach to file handling that is more portable than using string-based paths.

---

## Why JSON Reports?

JSON reports enable future integration with dashboards, APIs, and other automation tools.

---

## Why Separate Reporting from Validation?

Validation focuses only on identifying issues.

Reporting focuses only on presenting results.

Keeping these concerns separate improves maintainability and simplifies testing.

---

## Why Use Custom Exceptions?

Custom exceptions improve readability and make debugging easier by providing meaningful, domain-specific error messages.

---

# 📚 Skills Demonstrated

## Programming

- Python
- Object-Oriented Programming
- File Handling
- Exception Handling

---

## Data Processing

- CSV Processing
- Data Cleaning
- Data Validation
- Report Generation

---

## Software Engineering

- Modular Architecture
- Logging
- Unit Testing
- Documentation
- Git Workflow
- Version Control

---

## Professional Practices

- Clean Code
- Reusable Components
- Structured Project Layout
- Continuous Integration
- Semantic Versioning

---

# 🧠 What I Learned

Developing this project strengthened my understanding of several important software engineering concepts.

Key takeaways include:

- Designing modular applications
- Separating business logic into independent components
- Writing reusable helper functions
- Using logging instead of print debugging
- Implementing custom exception hierarchies
- Writing maintainable unit tests
- Structuring projects for long-term scalability
- Applying Git and GitHub workflows to a real project

These lessons have significantly improved my confidence in designing and implementing production-oriented Python applications.

---

# 🚀 Project Roadmap

The current release focuses on building a robust foundation for data quality validation.

Future versions will continue extending the project while maintaining the existing modular architecture.

| Version | Planned Features | Status |
|----------|------------------|:------:|
| **v1.0.0** | CSV Reader, Validation Engine, Reports, Export Module, CLI, Logging, Unit Tests | ✅ Released |
| **v1.1.0** | HTML Report Generation | ⬜ Planned |
| **v1.2.0** | Excel File Support | ⬜ Planned |
| **v1.3.0** | Configurable Validation Rules (YAML/JSON) | ⬜ Planned |
| **v1.4.0** | SQLite Database Export | ⬜ Planned |
| **v2.0.0** | REST API | ⬜ Planned |
| **v2.1.0** | Streamlit Dashboard | ⬜ Planned |
| **v2.2.0** | Docker Support | ⬜ Planned |

---

# 🌟 Future Enhancements

Some potential improvements that could further increase the usability and scalability of this toolkit include:

## Data Sources

- Excel (.xlsx) support
- JSON input files
- Database connectivity
- REST API ingestion

---

## Validation Rules

- Date format validation
- Phone number validation
- Null percentage thresholds
- Custom business rules
- Cross-column validation

---

## Reporting

- HTML reports
- Interactive dashboards
- PDF reports
- Email notifications

---

## Performance

- Chunked CSV processing
- Parallel validation
- Multi-threading
- Processing progress indicator

---

## Deployment

- Docker containerization
- Streamlit web application
- REST API deployment
- Cloud deployment (Azure / AWS)

---

# 🎓 Lessons Learned

Building this project significantly strengthened my understanding of software engineering principles.

### Technical Lessons

- Designing modular Python applications
- Separating business logic into reusable modules
- Using Pandas for structured data processing
- Working with file systems using `pathlib`
- Creating reusable helper functions
- Implementing structured logging
- Writing meaningful unit tests

---

### Software Engineering Lessons

- Planning before implementation
- Incremental development
- Version control using Git
- Writing maintainable code
- Importance of documentation
- Designing for extensibility

---

### Personal Growth

This project helped me become more confident in:

- Breaking down large problems into manageable tasks.
- Thinking about maintainability rather than only functionality.
- Designing software that is easier to test and extend.
- Explaining architectural decisions with confidence.

---

# 🙏 Acknowledgements

This project was developed as part of my continuous learning journey in software engineering and data engineering.

Special thanks to the open-source Python community for providing the excellent libraries that made this project possible.

The project also reflects practical inspiration gained from working with real-world structured datasets and aims to demonstrate industry-relevant software engineering practices.

---

# 🏷️ Versioning

This project follows **Semantic Versioning**.

```text
MAJOR.MINOR.PATCH
```

Example:

```text
1.0.0
│ │ │
│ │ └── Bug Fixes
│ └──── New Features
└────── Breaking Changes
```

---

# 📦 Release History

| Version | Description |
|----------|-------------|
| **v1.0.0** | Initial stable release of the Data Quality Automation Toolkit |

Future releases will continue expanding validation capabilities while maintaining backward compatibility whenever possible.

---

# 💬 Frequently Asked Questions

## Why did you build this project?

To strengthen my software engineering skills while solving a realistic data quality problem commonly encountered in analytics workflows.

---

## Why Python?

Python provides excellent support for data processing, automation, testing, and rapid application development.

---

## Why Pandas instead of pure CSV libraries?

Pandas offers powerful data manipulation capabilities while keeping the implementation concise and readable.

---

## Can this process Excel files?

Not currently.

Excel support is planned for a future release.

---

## Can this validate millions of records?

Version 1.0.0 is designed for small to medium datasets.

Future releases may include:

- Chunked processing
- Parallel execution
- Database integration

---

# 🔒 License

This project is licensed under the **MIT License**.

You are free to use, modify, and distribute this software under the terms of the license.

See the **LICENSE** file for complete details.

---

# 👨‍💻 Author

## Nishant Patel

Computer Science Engineer passionate about:

- Software Engineering
- Data Engineering
- Data Analytics
- Automation
- Python Development
- Building scalable data solutions

---

# 🌐 Connect With Me

GitHub:

```text
https://github.com/NishantPatel-09
```

LinkedIn:

```text
https://www.linkedin.com/in/nishant-patel-np/
```

---

# ⭐ Repository Highlights

This project demonstrates practical knowledge of:

- Python
- Pandas
- Software Engineering
- Object-Oriented Programming
- Modular Architecture
- Data Validation
- Logging
- Exception Handling
- Unit Testing
- Git
- GitHub
- Documentation
- Command-Line Applications

---

# 📚 References

Official documentation and resources used during development:

- Python Documentation
- Pandas Documentation
- Pytest Documentation
- Git Documentation
- GitHub Documentation

---

# 🚀 What's Next?

The next planned project in this portfolio focuses on building an end-to-end **Retail Sales ETL & Analytics Pipeline**, expanding into:

- ETL Development
- SQL
- APIs
- Power BI
- Data Warehousing
- Automation
- Data Engineering

This project serves as the foundation for that larger ecosystem.

---

# 🙌 Final Note

Thank you for taking the time to explore this repository.

This project represents much more than a coding exercise—it reflects my approach to learning software engineering through practical, real-world problem solving.

Throughout its development, I focused not only on making the application functional, but also on applying clean architecture, modular design, testing, documentation, and maintainability principles that are expected in professional software development.

I believe that great software is not only about writing code that works—it is about writing code that is understandable, maintainable, and continuously improvable.

Feedback, suggestions, and discussions are always welcome.

If you found this project interesting or helpful, consider giving it a ⭐ on GitHub.

Thank you for visiting! 😄