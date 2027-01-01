"""GPU health POC simulator. No GPU needed."""

nodes = [
    {"name": "node-1", "verdict": "PASS"},
    {"name": "node-2", "verdict": "CRITICAL", "reason": "Xid error"},
    {"name": "node-3", "verdict": "PASS"},
]

def check(node):
    print(f"Check {node['name']}: {node['verdict']}")
    return node["verdict"]

def drain(node):
    print(f"Drain {node['name']}: no new jobs")

def repair(node):
    print(f"Repair {node['name']}: reset GPU")
    node["verdict"] = "PASS"

def recheck(node):
    result = check(node)
    if result == "PASS":
        print(f"Return {node['name']} to service")
    else:
        print(f"Keep {node['name']} drained")

for node in nodes:
    if check(node) == "CRITICAL":
        drain(node)
        repair(node)
        recheck(node)
    else:
        print(f"{node['name']} ready for jobs")
    print()
