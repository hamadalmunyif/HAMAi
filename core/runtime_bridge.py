"""Execute compiled plans with explicit adapters; never publish automatically."""
from core.workflow import execute

def run(plan, adapters, initial):
    if plan.get("status")!="planned" or plan.get("execution_performed") is not False:
        return {"status":"blocked","reason":"plan_not_ready"}
    routes=plan.get("routes",[])
    if not routes or routes[-1].get("task")!="verification":
        return {"status":"blocked","reason":"verification_required"}
    handlers={}
    steps=[]
    for i,r in enumerate(routes):
        key=(r.get("task"),r.get("engine"))
        if r.get("status")!="ready" or not callable(adapters.get(key)):
            return {"status":"blocked","reason":"adapter_missing","task":key[0]}
        name=str(i)
        handlers[name]=adapters[key]
        steps.append({"operation":name})
    result=execute(steps,handlers,initial)
    if result["status"]=="completed":
        result["status"]="awaiting_review"
    return result
