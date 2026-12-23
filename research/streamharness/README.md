# StreamHarness Research Reproduction

The runtime lives in a separate StreamHarness checkout. Place it next to `LightMem-Omni` so that `../StreamHarness/tests` and `../StreamHarness/examples/standalone_replay.py` exist when viewed from the LightMem-Omni repository root. Both [requirements.txt](requirements.txt) and [reproduce.sh](reproduce.sh) depend on this layout.

## Quick Reproduction

Start at the LightMem-Omni repository root and run the following commands in a Python environment.

```bash
cd research/streamharness
python -m pip install -r requirements.txt
bash reproduce.sh
```
