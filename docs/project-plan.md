# Project Plan

## 1. The tool

- **Name**: Student Attendance Checker
- **One sentence**: A tool that reads student attendance records from a CSV file, identifies students with attendance below 75%, and reports the results for teachers.
- **Category**: data processing
- **Track**: A only

## 2. Scope - input, one processing step, output

| | Our project |
|---|---|
| **Input** | `data/attendance.csv` containing student names, total classes, and attended classes. |
| **Processing step** | Calculate each student's attendance percentage and find students whose attendance is below 75%. |
| **Output** | Display a formatted table of students with low attendance and save the results as `low_attendance.xlsx`. |

**Definition of done**: One run command, one input CSV file, and one output Excel file containing students with attendance below 75%.

## 3. Open source we plan to use

| Library | Why we need it | On the whitelist? |
|---|---|---|
| pandas | Reads and filters the attendance CSV file. | yes |
| rich | Displays the results in a formatted terminal table. | yes |
| openpyxl | Saves the results as an Excel file. | yes |

## 4. Team and roles

| Role | Who |
|---|---|
| PM | @Sandesh788 |
| Developer | @Sandesh788, @NepaliDeepak |
| Documentation | @Sandesh788 |
| Reviewer | @NepaliDeepak |

## 5. Schedule

| Chapter | What we finish |
|---|---|
| 11 | Repository set up, plan written, 3 issues opened, first feature branch |
| 12 | Core feature works end to end |
| 13 | Peer review, error handling, documentation complete, tests pass |
| Final submission | Final tag, "My contribution" written, peer evaluation done |

## 6. Risks

| What could go wrong | What we will do about it |
|---|---|
| Attendance CSV has missing or invalid values. | Validate the input data before calculating attendance. |
| Attendance percentages are calculated incorrectly. | Test the calculation using sample attendance records. |
| Excel output cannot be generated. | Check that the required Excel library is installed and test the output file. |