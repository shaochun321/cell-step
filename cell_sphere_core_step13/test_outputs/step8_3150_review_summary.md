# Step 8.1 rerun summary

## Regression tests rerun
- PASS core regression group: 4 / 4, 22.70 s
- PASS structure/script group: 5 / 5, 16.92 s
- Overall: 9 / 9 PASS

## Benchmarks
### N=300
- command: `python scripts/run_gravity.py --num-cells 300 --t-end 0.2 --dt 0.0005 --max-steps 400`
- elapsed: 11.84 s
- peak memory: ~498664 KB
- summary: `outputs/bench300/gravity_N300/summary.json`

### N=3150
- command: `python scripts/run_gravity.py --num-cells 3150 --t-end 0.2 --dt 0.0005 --max-steps 400`
- elapsed: 33.80 s
- peak memory: ~508196 KB
- summary: `outputs/bench3150/gravity_N3150/summary.json`

## Direct conclusion
3150 cells is now runnable in this environment, and the large-scale volume collapse seen in the original Step 8 bundle is strongly reduced.
