from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from logger import log_event
from heuristics import evaluate_file
import time

class FileMonitorHandler(FileSystemEventHandler):
    def __init__(self, logger):
        self.logger = logger
        self.logged_files = set()

    def on_created(self, event):
        if event.is_directory or event.src_path in self.logged_files:
            return
        risk = evaluate_file(event.src_path)
        details = {"file_path": event.src_path, "event":"created"}
        log_event(self.logger, "file_change", details, risk)
        self.logged_files.add(event.src_path)

def monitor_files(logger, paths):
    observer = Observer()
    for path in paths:
        try:
            observer.schedule(FileMonitorHandler(logger), path, recursive=True)
        except PermissionError:
            print(f"Brak dostępu do folderu {path}, pomijam...")
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()