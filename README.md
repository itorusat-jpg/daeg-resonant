# DAEG RESONANT
Синтез DAEG HYBRID + резонансное ядро сходства. Уровень 2 — Контекст.
Copyright 2026 Павлов Кирилл Леонидович

## Использование
```python
from daeg.resonant import ResonantDAEG

optimizer = ResonantDAEG(model.parameters(), lr=1e-3, sigma=1.0)

for x, y in dataloader:
    optimizer.zero_grad()
    loss = criterion(model(x), y)
    loss.backward()
    optimizer.step(x_current=x)   # передать батч входов
    print(optimizer.kernel_value)  # k(x_t, x_ref)
```

## Тесты
```bash
pip install pytest torch numpy
pytest tests/
```
