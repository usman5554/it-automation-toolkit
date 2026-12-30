"""Backup freshness check: are the latest backups recent enough?"""
import sys
import time
from pathlib import Path


def check_backups(folder, max_age_days=2):
    """Return a list of result dicts for files in a backup folder."""
    folder = Path(folder)
    if not folder.is_dir():
        return [{"file": str(folder), "status": "MISSING FOLDER", "age_days": ""}]
    now = time.time()
    results = []
    for path in sorted(folder.iterdir()):
        if not path.is_file():
            continue
        age_days = (now - path.stat().st_mtime) / 86400
        status = "OK" if age_days <= max_age_days else "STALE"
        if path.stat().st_size == 0:
            status = "EMPTY"
        results.append(
            {"file": path.name, "status": status, "age_days": round(age_days, 2)}
        )
    return results


if __name__ == "__main__":
    max_age = 2
    if "--max-age-days" in sys.argv:
        max_age = float(sys.argv[sys.argv.index("--max-age-days") + 1])
    rows = check_backups(sys.argv[1], max_age_days=max_age)
    for row in rows:
        print(f"{row['status']:14} {row['file']}  age={row['age_days']}d")
    sys.exit(1 if any(r["status"] != "OK" for r in rows) else 0)
