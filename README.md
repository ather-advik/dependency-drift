# dependency-drift

A small offline check for comparing PEP 508 requirement strings with installed Python distribution versions. It reports each requirement as `satisfied`, `version_mismatch`, or `missing`; it does not install packages or contact an index.

## Example

```python
from dependency_drift import inspect

requirements = ["numpy>=1.24", "scipy<2", "pandas"]
print(inspect(requirements, {"numpy": "1.26.4", "scipy": "2.0"}))
```

The library uses `packaging` to parse requirement syntax. Run `python -m unittest -v test_dependency_drift.py` from the repository root.

This compares version constraints only. It does not resolve dependency graphs, evaluate environment markers against every target, validate hashes, or prove that installed packages are safe. Give it trusted requirement text and review the results before changing an environment.

AI assistance contributed to parts of the implementation and documentation. This is a small experimental utility; inspect the code and confirm results in your own environment. See [LICENSE](LICENSE).
