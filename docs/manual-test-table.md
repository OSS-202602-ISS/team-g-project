| # | Case | Command / input | Expected | What actually happened | Pass? |
|---|---|---|---|---|---|
| 1 | Normal input | `python -m src.main` | Table with records above threshold | Read 5 records and displayed disk (92), network (78), and cpu (85). Average 85.0, highest Disk. | Yes |
| 2 | Empty input file | `--input data/empty.csv` | Clear message, no crash | Not tested yet. | Not tested |
| 3 | Missing input file | `--input data/nope.csv` | Clear message naming the file | Not tested yet. | Not tested |
| 4 | Threshold keeps nothing | `min_score: 999` in config | Empty table, count 0, no crash | Not tested yet. | Not tested |
| 5 | Excel output | `--excel output/results.xlsx` | File exists and opens in Excel | Not tested yet. | Not tested |
| 6 | Warn-only filtering | `--input data/servers.csv --config config.yaml` | Only servers with warn status are kept | Not tested yet. | Not tested |

## Automated tests

```text
3 passed in 0.06s
```

## Known limitations

- The manual tests for empty input, missing input, Excel output, and warn-only filtering have not yet been completed.