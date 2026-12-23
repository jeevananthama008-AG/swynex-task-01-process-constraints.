import pandas as pd

REQUIRED = ["job_id", "station", "arrival_min", "process_min", "priority"]
VALID_STATIONS = {f"Station {i}" for i in range(1, 6)}
VALID_PRIORITIES = {"high", "medium", "low"}

def validate(df):
    errors = []
    if df.empty:
        errors.append("Input contains zero records.")
        return errors
    missing_cols = [c for c in REQUIRED if c not in df.columns]
    if missing_cols:
        return ["Missing required columns: " + ", ".join(missing_cols)]
    if df[REQUIRED].isna().any().any():
        errors.append("One or more required fields are missing.")
    if df["job_id"].duplicated().any():
        errors.append("job_id values must be unique.")
    if not df["station"].isin(VALID_STATIONS).all():
        errors.append("station must be Station 1 through Station 5.")
    arrival = pd.to_numeric(df["arrival_min"], errors="coerce")
    process = pd.to_numeric(df["process_min"], errors="coerce")
    if arrival.isna().any() or (arrival < 0).any():
        errors.append("arrival_min must be numeric and >= 0.")
    if process.isna().any() or ((process <= 0) | (process > 10)).any():
        errors.append("process_min must be greater than 0 and at most 10.")
    if not df["priority"].isin(VALID_PRIORITIES).all():
        errors.append("priority must be high, medium, or low.")
    return errors

df = pd.read_csv("working-input.csv", dtype={"job_id": str})
errors = validate(df)
print("Normal input:", "PASS" if not errors else "REJECTED", errors)

empty_errors = validate(df.iloc[0:0])
print("Empty input:", "REJECTED" if empty_errors else "PASS", empty_errors)

bad = df.copy()
bad.loc[0, "process_min"] = 0
bad_errors = validate(bad)
print("Constraint violation:", "REJECTED" if bad_errors else "PASS", bad_errors)

summary = (df.groupby("station")
           .agg(jobs=("job_id", "count"),
                total_process_min=("process_min", "sum"),
                earliest_arrival_min=("arrival_min", "min"),
                latest_arrival_min=("arrival_min", "max"))
           .reset_index())
summary["assumed_parallel_capacity"] = 1
summary["assumed_max_waiting_queue"] = 5
summary.to_csv("station-summary.csv", index=False)
print("Wrote station-summary.csv")
