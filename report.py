"""Shared reporting helpers for the IT automation toolkit."""
import csv
import time


def write_csv_report(rows, path):
    """Write a list of dicts to a CSV file and return the path."""
    if not rows:
        raise ValueError("no rows to write")
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    return path


def print_rows(rows):
    for row in rows:
        print(row)


def summary_line(name, total, problems):
    """One-line run summary, e.g. for logs or a ticket update."""
    stamp = time.strftime("%Y-%m-%d %H:%M:%S")
    status = "OK" if problems == 0 else f"{problems} problem(s)"
    return f"[{stamp}] {name}: checked {total}, {status}"
