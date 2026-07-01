# DAEG RESONANT

Synthesis of DAEG HYBRID + DAEG PURE with a resonance kernel over inputs. Level 2 — Context.

Copyright (c) 2026 Pavlov Kirill Leonidovich <itorusat@gmail.com>
All rights reserved. See LICENSE.

## Install

```bash
pip install -e .
```

## Usage

Real example from `tests/test_resonant.py`:

```python
from daeg.resonant import ResonantDAEG

optimizer = ResonantDAEG(model.parameters(), lr=1e-3, sigma=1.0)

for x, y in dataloader:
    optimizer.zero_grad()
    loss = criterion(model(x), y)
    loss.backward()
    optimizer.step(x_current=x)    # pass the current input batch
    print(optimizer.kernel_value)  # k(x_t, x_ref) in [0, 1]
```

`ResonantDAEGPure` (in `daeg.resonant_pure`) applies the same
input-similarity kernel to the standalone `DAEGOptimizer` gradient
modulator instead of wrapping Adam.

## Tests

```bash
pip install pytest torch numpy
python -m pytest tests/ -v
```

22/22 passing — covers kernel behavior (decreases with input distance,
range-bounded, adaptive sigma), ResonantDAEG/ResonantDAEGPure step
correctness, and the fallback where a disabled kernel reduces exactly
to plain DAEG HYBRID behavior.

## Status

Experimental / research-stage. Kernel math and both optimizer variants
are covered by the test suite; no large-scale benchmark numbers are
published in this repo.

## Contact

itorusat@gmail.com
