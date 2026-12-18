# Contributing

1. Fork the repository and create a focused branch.
2. Create a virtual environment and install `requirements-dev.txt`.
3. Make a small change with tests.
4. Run `python -m pytest -q` and `python -m compileall -q app.py src`.
5. Do not commit `.env`, API keys, database files or private QR contents.
6. Open a pull request describing the change, tests and security impact.

Keep changes defensive, explainable and privacy-conscious.
