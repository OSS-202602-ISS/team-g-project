| # | Case | Command / input | Expected | What actually happened | Pass? |
|---|---|---|---|---|---|
| 1 | Normal input | `python -m src.main` | Table with records above threshold | Read 5 records and displayed disk (92), network (78), and cpu (85). Average 85.0, highest Disk. | Yes |
| 2 | Empty input file | `--input data/empty.csv` | Clear message, no crash | Displayed an empty-input warning, empty table, and 0 records kept. No crash. | Yes |
| 3 | Missing input file | `--input data/nope.csv` | Clear message naming the file | Displayed "Input CSV file not found: data/nope.csv" and exited without a traceback. | Yes |
| 4 | Threshold keeps nothing | `min_score: 999` in config | Empty table, count 0, no crash | Displayed an empty table and 0 records kept. | Yes |
| 5 | Excel output | `--excel output/results.xlsx` | File exists and opens in Excel | Created output/results.xlsx successfully. File size 4,894 bytes after restoring min_score to 70. | Yes |
| 6 | Score filtering | `min_score: 70` in config | Only records scoring 70 or higher are kept | Kept disk (92), network (78), and cpu (85). Excluded memory (41) and backup (65). | Yes |

## Automated tests

```text
3 passed in 0.06s
```

## Known limitations

- The manual tests for empty input, missing input, Excel output, and warn-only filtering have not yet been completed.