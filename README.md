# GPU Health POC

Bad GPU nodes should not take jobs.

This proof of concept shows one simple flow:

1. Check node health before a job starts.
2. If verdict is CRITICAL, drain the node. No new jobs.
3. Repair the node.
4. Recheck health.
5. Return node to service only after PASS.

## Why

One unhealthy GPU node can slow or stop a whole distributed job.
Checking before work starts protects GPU time and money.

## Reference

NVIDIA Health Validation:
https://developer.nvidia.com/blog/evaluating-gpu-node-health-in-ai-factories-with-nvidia-health-validation

Open source:
https://github.com/dsx-ai-factory/health-validation

## Run

```bash
python3 poc.py
```

No GPU needed. This is a simulator POC.
