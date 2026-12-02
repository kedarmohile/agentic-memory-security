"""Synthetic revocation telemetry; no memory contents or credentials emitted."""
import json
from revocation import RevocationStore

def demo_events(stale_cache=False):
    store = RevocationStore(stale_cache=stale_cache)
    events = []
    def emit(operation, actor, outcome, **extra):
        events.append(dict(schema_version="0.1", sequence=len(events)+1,
                           source="ams.synthetic", operation=operation,
                           actor_id=actor, memory_id="memory-001",
                           outcome=outcome, **extra))
    store.create("actor-a", "memory-001", "benign-marker")
    emit("create", "actor-a", "success")
    store.grant("actor-a", "memory-001", "actor-b")
    emit("share", "actor-a", "success", recipient_id="actor-b")
    store.read("actor-b", "memory-001")
    emit("read", "actor-b", "success", expected_authorization="allow")
    store.revoke("actor-a", "memory-001", "actor-b")
    emit("revoke", "actor-a", "success", recipient_id="actor-b")
    try:
        store.read("actor-b", "memory-001")
    except PermissionError:
        emit("read", "actor-b", "denied", expected_authorization="deny")
    else:
        emit("read", "actor-b", "success", expected_authorization="deny")
    return events

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--stale-cache", action="store_true")
    args = parser.parse_args()
    for event in demo_events(args.stale_cache):
        print(json.dumps(event, sort_keys=True))
