# Integrated tool triggers (Python 2.6 Bottle source)

All 14 manifests analyze the real Bottle application, tests, dependencies, or
Git history. The source is valid in Python 2.6 and in the isolated Python 3.10+
analyzer environment.

| # | Trigger | Tool(s) | Integrated input | Purpose |
|---:|---|---|---|---|
| 1 | `beniget` | Beniget | `app/**/*.py` | Def-use/data-flow analysis |
| 2 | `cognitive-ast` | complexipy | `app/**/*.py` | Cognitive complexity |
| 3 | `cosmic-ray` | Cosmic Ray | item service + API tests | Mutation testing |
| 4 | `coverage-py` | coverage.py | application + tests | Statement/branch coverage |
| 5 | `coverage-py-beniget` | coverage.py + Beniget | application + tests | Coverage plus data flow |
| 6 | `crosshair` | CrossHair | schema + service | Symbolic path analysis |
| 7 | `jscpd` | jscpd | application + tests | Duplicate-code detection |
| 8 | `pip-audit` | pip-audit | runtime + analyzer requirements | Vulnerability audit |
| 9 | `pydriller` | PyDriller | `app/` Git history | Code churn/history |
| 10 | `pylint` | Pylint | application + tests | Static lint analysis |
| 11 | `pymcdc` | pymcdc | routes + tests | Condition/decision coverage |
| 12 | `radon-lizard` | Radon + Lizard | `app/**/*.py` | Cyclomatic complexity |
| 13 | `semgrep-bandit` | Semgrep + Bandit | `app/**/*.py` | Security SAST |
| 14 | `testmon` | pytest-testmon | application + tests | Change-aware tests |

Each `trigger.yaml` declares Python 2.6 source, analyzer runtime, exact targets,
and command. Cosmic Ray mutates the actual service and executes the API tests.
Helper scripts analyze real ASTs and repository history.
