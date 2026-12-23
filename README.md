# SWYNEX Robotics Automation Internship — Task 01
## Define process constraints

### Scope
This is a fictional warehouse practice exercise, not a real client engagement. The supplied `practice-data.csv` contains 24 records and five fields. The original file is preserved as `original-practice-data.csv`; `working-input.csv` is a separate working copy.

### Files
- `original-practice-data.csv` — unchanged supplied practice data.
- `working-input.csv` — working copy used for analysis.
- `constraints-table.csv` — constraints, values, and basis.
- `station-summary.csv` — station-wise job and process-time summary.
- `validation-results.csv` — three executed validation cases.
- `build_and_validate.py` — reproducible validation and summary script.
- `data-dictionary.csv` — supplied field dictionary.

### Field meanings
`job_id` is a synthetic identifier and is preserved as text; `station` is the fictional station; `arrival_min` is arrival time in minutes; `process_min` is processing duration in minutes; `priority` is the supplied priority label. No missing values are silently replaced.

### Process assumptions
The source files do not specify machine count, queue size, or scheduling policy. For this exercise only, the model assumes one processing resource per station, a maximum of five waiting jobs per station (not including the job in service), and FIFO order by arrival time, with `job_id` as a deterministic tie-breaker. Priority is retained but does not pre-empt FIFO. These are synthetic planning assumptions, not measured operational facts.

The exercise uses Station 1 through Station 5, non-negative arrival times, processing duration greater than zero and at most 10 minutes, unique non-empty job IDs, and priority values `high`, `medium`, or `low`. The 10-minute upper limit is a synthetic validation rule aligned with the observed practice-data range, not a source-provided physical limit.

### Workflow
1. Preserve the supplied input and make a separate working copy.
2. Check required fields, missing values, unique IDs, station names, numeric time constraints, and priority labels.
3. Group records by station and summarize job count and total processing minutes.
4. Record the expected and observed outcomes for normal, empty, and constraint-violation tests.

### Validation
See `validation-results.csv`. T01 runs against the supplied 24-row dataset. T02 tests a zero-row input. T03 changes `process_min` to zero for a synthetic in-memory test row. The two negative-input cases are correctly rejected by the validator; therefore all three validation tests pass.

### Limitations
The supplied data is a small synthetic sample. It does not specify real warehouse layout, travel time, shift calendars, breakdowns, staffing, resource sharing, or actual queue policy. The queue/capacity values are assumptions for this exercise and should not be represented as real facility limits. The station summary is descriptive; it is not a calibrated discrete-event simulation.

### Reproduce
Run:
```bash
python build_and_validate.py
```
Requires Python 3 and pandas. The script reads `working-input.csv` in the same folder, prints the observed outcomes for all three validation cases, and regenerates the station summary. `validation-results.csv` records those test outcomes for review.
