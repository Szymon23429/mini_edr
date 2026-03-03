import os
from logger import log_event

STARTUP_PATH = os.path.expandvars(r"%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup")
logged_files = set()

def monitor_startup(logger):
    global logged_files
    while True:
        for f in os.listdir(STARTUP_PATH):
            full_path = os.path.join(STARTUP_PATH, f)
            if full_path not in logged_files:
                details = {"file_path": full_path, "event":"startup_entry"}
                log_event(logger, "persistence_change", details, 40)
                logged_files.add(full_path)