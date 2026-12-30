"""Flag stale user accounts from CSV (username,last_login)."""
import csv,sys
from datetime import date,timedelta
def audit(path,days=90):
    cutoff=date.today()-timedelta(days=days); stale=[]
    with open(path) as f:
        for row in csv.DictReader(f):
            if date.fromisoformat(row["last_login"])<cutoff: stale.append((row["username"],row["last_login"]))
    return stale
if __name__=="__main__":
    days=int(sys.argv[sys.argv.index("--days")+1]) if "--days" in sys.argv else 90
    for user,last in audit(sys.argv[1],days): print(f"STALE {user} last login {last}")
