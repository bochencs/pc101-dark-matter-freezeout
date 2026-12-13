# Verification log · PC-000101

2026-12-13 · Python 3.13.13 · mpmath 1.3.0 for verification.

## Refinement

The uniform-mesh starting target was $2\times10^{-8}$. A graded 4096-cell
trial gave a checker enclosure of width approximately $2.00971\times10^{-10}$.
Balancing the first pair of slopes and reserving a short transition cell
reduced the first defect bound from $3.15990\times10^{-12}$ to below
$3.12614\times10^{-12}$. The final 4097-knot file uses 348323 bytes of the
524288-byte allowance.

| Official interval diagnostic | Outward upper bound |
|---|---:|
| Starting mismatch | $3.64189\times10^{-16}$ |
| Transition cell defect | $5.68334\times10^{-18}$ |
| Starting mismatch plus all defects | $5.104687\times10^{-12}$ |
| Subtracted tail in reciprocal units | $1.13013\times10^{-13}$ |

The original `tests/verifier/check.py` returned valid L3 on `submission/`;
its exact stdout is `check_output.txt`. Regeneration with `--output` from a
temporary working directory gave byte-identical certificate and replay
verdict. `-O` and `-OO` each stopped before creating output.

## Rejection tests

Each independent temporary copy changed just the indicated zero-based field.
All returned `valid: false`, L0 and `improves_record: false`.

| Change | Official reason |
|---|---|
| `interval[0] = "1.011453289525140"` | The rigorous ODE and tail enclosure did not fit inside the claimed interval. |
| `knots[1][0] = "18.868950000000"` | The first segment must contain the starting root. |
| `knots[1500][2] = "0"` | The rigorous ODE and tail enclosure did not fit inside the claimed interval. |

## Commands

Run from the package directory. All generated files go to temporary storage.

```sh
set -eu
PY=${PY:-../../.venv/bin/python}
TASK=${TASK:-../../hf_pc_tasks/tasks/PC-000101}
checker="$TASK/tests/verifier/check.py"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
"$PY" -B generate_certificate.py --output "$work/submission"
cmp submission/certificate.json "$work/submission/certificate.json"
"$PY" -B "$checker" "$work/submission" > "$work/verdict"
cmp check_output.txt "$work/verdict"
for mode in -O -OO; do
    exit_code=0
    "$PY" -B "$mode" generate_certificate.py --output "$work/$mode" || exit_code=$?
    test "$exit_code" -eq 1
    test ! -e "$work/$mode"
done
"$PY" -B - "$checker" "$work" <<'PY'
import json, subprocess, sys
from pathlib import Path

source = Path("submission/certificate.json")
changes = [
    (("interval", 0), "1.011453289525140"),
    (("knots", 1, 0), "18.868950000000"),
    (("knots", 1500, 2), "0"),
]
for index, (path, value) in enumerate(changes):
    data = json.loads(source.read_bytes())
    parent = data
    for key in path[:-1]:
        parent = parent[key]
    parent[path[-1]] = value
    case = Path(sys.argv[2], f"case-{index}")
    case.mkdir()
    (case / source.name).write_text(json.dumps(data))
    result = json.loads(subprocess.check_output([sys.executable, "-B", sys.argv[1], case]))
    print(result["message"])
    assert not result["valid"] and result["milestone"] == "L0" and not result["improves_record"]
PY
```

## SHA-256

```text
cbe5fde59ad3b173fd8b36928d2011b1e162a1a9b53cc0a43ad0e957d195fcd0  tests/verifier/check.py
bc72b02186db001d28c72de36c6515db3b76eee025962b45391a45df91059fc5  tests/verifier/records.json
7dfac1a92b8fc531b40d100aabffaed2c2f48797b30ecb949b8bf199407cda22  submission/certificate.json
c4d1c824d2e2c87a589d5682b5c28397763d596534f06d459a6a2f5846c39614  check_output.txt
```
