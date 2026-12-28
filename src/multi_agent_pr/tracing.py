import json
import datetime
import pathlib

def write_traces(run_id: str, event_name: str, cell_number: int | None = None, line_number: int | None  = None, duration_ms: float | None = None) -> None:
    item = {"run_id": run_id, "timestamp": datetime.datetime.now().isoformat(timespec="seconds"), "event_name": event_name,
        "cell_number": cell_number, "line_number": line_number, "duration_ms": duration_ms}

    p = pathlib.Path("trace/")
    p.mkdir(parents=True, exist_ok=True)

    with open("trace/traces.jsonl", "a") as f:
        f.write(json.dumps(item) + "\n")

# write_traces("test1", "hsc", cell_number=3)
