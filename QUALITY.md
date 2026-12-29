# Quality measurements

| Measure | Draft | Now |
|---|---|---|
| Ruff lint findings | 1 | 0 |
| Files needing reformatting | 8 | 0 |
| Complexity of `book()` (radon cc) | TODO | TODO |
| Maintainability index of `bookings.py` (radon mi) | TODO | TODO |
| Test coverage of `app` | TODO | TODO |
| Mutation score of booking rules (mutmut) | TODO | TODO |
| Open defect issues | 9 | TODO |

## What the measures tell us

Linting and formatting improved most: every finding is gone. However, the draft had only one lint finding, an import in the wrong order, while the feature had nine confirmed defects. Those included SQL injection and users cancelling each other's bookings.

A clean lint report therefore says little about whether code is correct or secure. Coverage has a similar limit, because it shows which lines ran, not whether a test would notice a wrong result. The stronger evidence is the set of tests that failed before each fix and pass after it.
