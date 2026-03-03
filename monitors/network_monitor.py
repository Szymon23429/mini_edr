import psutil
from logger import log_event
import time

logged_connections = set()

def monitor_network(logger):
    global logged_connections
    while True:
        for conn in psutil.net_connections(kind='tcp'):
            key = (conn.pid, conn.raddr.ip if conn.raddr else "", conn.raddr.port if conn.raddr else "")
            if key in logged_connections:
                continue
            if conn.raddr:
                details = {
                    "pid": conn.pid,
                    "remote_ip": conn.raddr.ip,
                    "remote_port": conn.raddr.port,
                    "status": conn.status
                }
                log_event(logger, "network_connection", details, 10)
                logged_connections.add(key)
        time.sleep(1)