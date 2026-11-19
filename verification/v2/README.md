# V2 verification

No human-executed numerical verification is claimed for V2 yet. Record new
version-specific check scripts here and their outputs under
`results/search_agent/v2/verification/`. Shared CSVs remain in `data/raw/`.

The [first-five comparison](../../results/search_agent/v2/test_runs/001_first_five_gameweeks.md)
already fails on the requested versus returned interval. Correct arithmetic
for the substituted trailing window would not make it pass the original task.
The current automatic code checks remain under `app/test_*.py`.
