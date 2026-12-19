"""Synthetic examples for the loopback dashboard. No live configuration or probes."""
import time

from .core import classify


def snapshot():
    now = int(time.time() * 1000)
    config = {"expected_ip": "203.0.113.10", "node": "Demo A"}
    rows = []
    for device, address, age in [
        ("Laptop", "203.0.113.10", 0),
        ("Build server", "198.51.100.8", 0),
        ("Idle host", "203.0.113.10", 120000),
    ]:
        row = {
            "id": device.lower().replace(" ", "-"),
            "name": device, "ip": address, "secondary": address,
            "node": config["node"], "checked_at": now - age,
            "proxy_port": 7890, "controller_port": 9090,
            "delay": 42, "codex": "No connection observed",
        }
        row["status"] = classify(row, config, now)
        rows.append(row)
    return {"demo": True, "at": now, "target": config["expected_ip"],
            "node": config["node"], "devices": rows}
