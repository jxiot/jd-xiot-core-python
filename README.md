# jd-xiot-core-python

JD XIoT core library for Python 3.10+.

- PyPI distribution: [`jd-xiot-core`](https://pypi.org/project/jd-xiot-core/)
- Install: `pip install jd-xiot-core`
- Import: `import jd_xiot_core`

## Installation

```bash
pip install jd-xiot-core
```

## Development

Install the package in editable mode:

```bash
pip install -e .
```

Run the unit tests:

```bash
python test.py
```

## Publishing

Releases are automated with GitHub Actions and PyPI Trusted Publishing — no local `twine` required.

1. Bump `version` in `pyproject.toml` (e.g. `0.0.17`).
2. Commit and push to `master`; CI builds the package and runs the tests.
3. Create and push a tag that matches the version:
   ```bash
   git tag v0.0.17
   git push origin v0.0.17
   ```

Pushing the tag triggers `.github/workflows/release.yml`, which:

- verifies the tag matches the `pyproject.toml` version,
- builds the sdist and wheel,
- publishes to PyPI via Trusted Publishing.

See `.github/workflows/ci.yml` for the CI configuration (build + tests on push/PR).
