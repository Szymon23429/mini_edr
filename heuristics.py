from config import CONFIG

def evaluate_process(name, path):
    reasons = []
    risk = 0
    if name.lower() in [p.lower() for p in CONFIG["process_monitor"]["high_risk_processes"]]:
        reasons.append("high-risk process")
        risk = 20
    return risk, reasons

def evaluate_file(path):
    if ".exe" in path.lower():
        return 50
    return 0