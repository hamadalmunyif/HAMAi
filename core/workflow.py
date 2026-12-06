"""Execute explicitly registered local handlers; stop on failure."""
import time

def execute(steps, handlers, initial):
    value=initial
    receipts=[]
    for step in steps:
        name=step["operation"]
        if name not in handlers:
            return {"status":"blocked","receipts":receipts,"operation":name}
        started=time.monotonic()
        try:
            value=handlers[name](value)
        except Exception as exc:
            receipts.append({"operation":name,"status":"failed","error_type":type(exc).__name__})
            return {"status":"failed","receipts":receipts}
        receipts.append({"operation":name,"status":"completed","elapsed_seconds":time.monotonic()-started})
    return {"status":"completed","receipts":receipts,"output":value}
