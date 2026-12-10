# Student Attendance Checker

A Python tool that helps teachers identify students whose attendance is below 75%.

**Team G** — @Sandesh788 — @NepaliDeepak
**Track:** A only

## 1. What This Tool Does

The Student Attendance Checker reads student attendance records, calculates attendance percentages, identifies students below 75%, displays the results in a formatted terminal table, and saves them to an Excel file.

| Stage | Description |
|---|---|
| Input | `data/attendance.csv` containing student names, total classes, and attended classes. |
| Processing | Calculates attendance percentage and finds students whose attendance is below 75%. |
| Output | Displays a formatted table and saves the results as `low_attendance.xlsx`. |

## 2. How to Run the Project

### Windows (Command Prompt)

```bat
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m src.main
```

### macOS / Linux

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m src.main
```

## 3. Input Data

The input file is:

`data/attendance.csv`

It contains three columns:

| Column | Description |
|---|---|
| name | Student name |
| total_classes | Total number of classes |
| attended_classes | Number of classes attended |

Example:

```csv
name,total_classes,attended_classes
Sandesh,40,36
Deepak,40,25
Milan,40,32
Prabin,40,20
```

## 4. Attendance Calculation

Attendance percentage is calculated using:

`(attended_classes / total_classes) * 100`

Students with attendance below 75% are included in the report.

## 5. Output

The program produces:

- A formatted terminal table showing students with attendance below 75%.
- An Excel file named `low_attendance.xlsx` containing the low-attendance records.

## 6. Technologies and Libraries

| Library | Purpose |
|---|---|
| pandas | Reading and processing CSV data |
| rich | Displaying a formatted terminal table |
| openpyxl | Saving Excel output |
| PyYAML | Reading configuration settings |
| loguru | Logging program activities |
| python-dotenv | Managing environment variables |
| pytest | Testing the program |

Dependency and license information is documented in `THIRD_PARTY.md`.

## 7. Project Structure

```text
team-g-project/
├── data/
│   └── attendance.csv
├── src/
│   ├── main.py
│   ├── process.py
│   └── io_utils.py
├── tests/
│   └── test_process.py
├── docs/
│   ├── project-plan.md
│   └── manual-test-table.md
├── config.yaml
├── requirements.txt
├── LICENSE
├── THIRD_PARTY.md
├── AI_USAGE.md
├── CONTRIBUTING.md
└── README.md
```

## 8. Testing

Run the tests using:

```bat
python -m pytest
```

The tests check whether the processing functions work correctly.

## 9. Team Members and Responsibilities

| Role | GitHub Username |
|---|---|
| Project Manager | @Sandesh788 |
| Developer | @Sandesh788, @NepaliDeepak |
| Documentation | @Sandesh788 |
| Reviewer | @NepaliDeepak |

## 10. Contribution Guidelines

- Work on a separate feature branch.
- Do not push directly to the main branch.
- Create a pull request for changes.
- Ask a teammate to review and approve the pull request.
- Merge the pull request after approval.
- Keep project documentation updated.

## 11. Submission Checklist

- [ ] Working source code
- [ ] README.md completed
- [ ] LICENSE completed
- [ ] requirements.txt updated
- [ ] THIRD_PARTY.md completed
- [ ] AI_USAGE.md updated
- [ ] Project plan completed
- [ ] Manual testing documented
- [ ] Required issues and pull requests completed
- [ ] Peer review completed
- [ ] All tests passing
- [ ] `low_attendance.xlsx` generated successfully
