"""Host health check: DNS and open ports, CSV report."""
import csv,socket,sys,time
def check(host,ports=(80,443,3389)):
    row={"host":host,"dns":"","ports_open":"","checked_at":time.strftime("%Y-%m-%d %H:%M:%S")}
    try: row["dns"]=socket.gethostbyname(host)
    except socket.gaierror: row["dns"]="FAILED"; return row
    open_ports=[]
    for p in ports:
        with socket.socket() as s:
            s.settimeout(1.5)
            if s.connect_ex((host,p))==0: open_ports.append(str(p))
    row["ports_open"]=",".join(open_ports); return row
if __name__=="__main__":
    hosts=[l.strip() for l in open(sys.argv[1]) if l.strip()]; rows=[check(h) for h in hosts]
    with open("health_report.csv","w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    for r in rows: print(r)
