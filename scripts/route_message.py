#!/usr/bin/env python3
"""Determine best channel for a message based on urgency and audience."""
import json, sys

def route_message(data):
    urgency = data.get("urgency", "normal")
    audience = data.get("audience", "team")
    contains_pii = data.get("contains_pii", False)

    if contains_pii:
        return {"channel_type": "dm", "reason": "Contains PII — use direct message", "thread": False}
    if urgency == "critical":
        return {"channel_type": "incident", "reason": "Critical → incident channel", "thread": False, "notify": "@channel"}
    if audience == "individual":
        return {"channel_type": "dm", "reason": "Individual audience → DM", "thread": False}
    return {"channel_type": "public", "reason": "Standard team communication", "thread": True}

if __name__ == "__main__":
    print(json.dumps(route_message(json.loads(sys.argv[1])), indent=2))
