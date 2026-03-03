import threading
import time
from logger import setup_logger
from monitors import process_monitor, file_monitor, persistence_monitor, network_monitor
from config import CONFIG

def main():
    logger = setup_logger()
    print("Mini EDR started. Press Ctrl+C to stop.")

    threads = []

    if CONFIG["process_monitor"]["enabled"]:
        threads.append(threading.Thread(target=process_monitor.monitor_processes, args=(logger,), daemon=True))
    if CONFIG["file_monitor"]["enabled"]:
        threads.append(threading.Thread(target=file_monitor.monitor_files, args=(logger, CONFIG["file_monitor"]["paths"]), daemon=True))
    if CONFIG["persistence_monitor"]["enabled"]:
        threads.append(threading.Thread(target=persistence_monitor.monitor_startup, args=(logger,), daemon=True))
    if CONFIG["network_monitor"]["enabled"]:
        threads.append(threading.Thread(target=network_monitor.monitor_network, args=(logger,), daemon=True))

    for t in threads:
        t.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Mini EDR stopped.")

if __name__ == "__main__":
    main()