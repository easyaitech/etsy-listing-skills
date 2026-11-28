def validate(row):
    for key in ("keyword", "market"):
        if not isinstance(row.get(key), str) or not row[key].strip():
            raise ValueError()
    if row["status"] not in ("ok", "missing", "error"):
        raise ValueError()
    if row["status"] == "ok":
        if not all(isinstance(row.get(k), str) and row[k].strip() for k in ("source", "metric", "window", "observed_at")):
            raise ValueError()
        value = row["value"]
        bounds = (value["min"], value["max"]) if isinstance(value, dict) else (value, value)
        if not all(type(n) in (float, int) and 0 <= n < float("inf") for n in bounds) or bounds[0] > bounds[1]:
            raise ValueError()
