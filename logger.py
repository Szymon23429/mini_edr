import logging
import json
from datetime import datetime

def setup_logger():
    logger = logging.getLogger("MiniEDR")
    logger.setLevel(logging.INFO)
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter('%(message)s'))
    logger.addHandler(handler)
    return logger

def log_event(logger, event_type, details, risk_score):
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "type": event_type,
        "details": details,
        "risk_score": risk_score
    }
    logger.info(json.dumps(log_entry))