# Contributing to Tiny Tools

Thanks for your interest in contributing! This is a small project, so the process is intentionally lightweight.

## Reporting issues

- Search the existing issues first to avoid duplicates.
- For bugs, include your Python version, the command you ran, what you expected, and what actually happened.
- For feature ideas, describe the use case — a tiny tool that solves a real, everyday problem is a great fit.

## Pull requests

1. Fork the repository and create a branch from `main`.
2. Make your change, keeping it focused on a single tool or fix.
3. Add or update tests in `tests/` when you change behavior.
4. Run the test suite and make sure it passes:

   ```bash
   python -m unittest discover -s tests -v
   ```

5. Open a pull request with a clear title and a short description of what changed and why.

## Code style

- Follow [PEP 8](https://peps.python.org/pep-0008/).
- Use only the Python standard library — no third-party dependencies.
- Target Python 3.10+ and add type hints to public functions.
- Give every tool a module docstring with a usage example, and keep each tool in a single file.
- Prefer clear, simple code over clever code.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
