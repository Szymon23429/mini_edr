import psutil
from heuristics import evaluate_process
from logger import log_event

logged_pids = set()

def monitor_processes(logger):
    global logged_pids
    while True:
        for proc in psutil.process_iter(['pid','name','exe']):
            try:
                if proc.info['pid'] in logged_pids:
                    continue
                risk, reasons = evaluate_process(proc.info['name'], proc.info['exe'] or "")
                if risk > 0:
                    details = {
                        "process_name": proc.info['name'],
                        "path": proc.info['exe'],
                        "pid": proc.info['pid'],
                        "reasons": reasons
                    }
                    log_event(logger, "process_creation", details, risk)
                    logged_pids.add(proc.info['pid'])
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue