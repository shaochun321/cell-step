# Build steps

## Step 12 notes
1. Unzip the package.
2. From the project root, run `pip install -e .` when editable install is convenient.
3. If editable install metadata permissions are awkward, run scripts with `PYTHONPATH=src` instead.
4. Run `PYTHONPATH=src pytest -q` to reproduce the packaged all-tests log.
5. Run the benchmark commands in `README.md` to reproduce the packaged `N=300` and `N=3150` summaries.
6. Use `--disable-active-homeostasis` when you want to compare the new layer directly against Step 11-like behavior.
