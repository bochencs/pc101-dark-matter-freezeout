# PC-000101 · Asymptotic S-wave freeze-out yield

For the fixed 100 GeV benchmark, the final yield divided by the specified
freeze-out approximation lies in **[1.011453289525139, 1.011453289724861]**.
The width **0.000000000199722** is over 50 million times smaller than 0.01.
This is an infinite-time enclosure for the printed inputs, not an uncertainty
estimate for cosmological parameters or a fit to abundance data.

The submitted interval endpoints in `submission/certificate.json` are fixed
constants. Each run regenerates all 4097 witness knots by decimal Taylor
propagation on a nonuniform mesh. The checker bounds the defect of the
serialized cubic Hermite curve. `Proof.md` derives the error bound;
`log.md` records the numerical checks. `check_output.txt` is raw checker stdout.

## Sources

Frozen task [PC-000101](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks/tree/c8eaa2a1b604f4106a012d66f660644cbb6a8568/tasks/PC-000101/tests/verifier)
specifies the benchmark in `tests/verifier/statement.md` and the comparison
width in `tests/verifier/records.json`. The width is one unit in the last
printed decimal place of the S-wave ratio 1.01. See Cannoni (2015),
DOI `10.1140/epjc/s10052-015-3328-6`, Eqs. (17)–(19) and (45)–(46).

## Replay

Run from here with Python 3 (tested with 3.13.13). The generator uses the
standard library; the official checker needs `mpmath` (tested with 1.3.0).
Point `TASK` at the PC-000101 task root if using another directory layout.

```sh
set -eu
TASK=${TASK:-../../hf_pc_tasks/tasks/PC-000101}
PY=${PY:-python3}
tmp=$(mktemp -d)
"$PY" generate_certificate.py --output "$tmp/submission"
cmp submission/certificate.json "$tmp/submission/certificate.json"
"$PY" "$TASK/tests/verifier/check.py" "$tmp/submission" > "$tmp/verdict"
cmp check_output.txt "$tmp/verdict"
cat "$tmp/verdict"
```

With no arguments the generator writes alongside itself in `submission/`.
Preserve the quoted decimals, including slopes. Rounding them independently
can change the verified defect.
