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

## Release recommendation

**Release with conditions.** Bookings can be released on Monday if the CI quality gate is green on `main`, and it is first offered only for small events with a named person checking attendee numbers.

**Evidence.** All nine logged defects have been fixed: overbooking, duplicate bookings, past events, invalid party sizes, the crash on empty input, the places left count, SQL injection, cancelling other users' bookings and script injection in notes. Each has a regression test that failed before the fix and passes after it. The booking rules are tested on both sides of every limit.

**Residual risks.**

- Two people booking the last place at the same moment could both succeed, because the app checks capacity and then saves without a lock. This is acceptable for small events, but not for popular ones.
- The one-booking rule has the same gap. A database constraint would close it.
- The 200-character limit on notes is enforced only by the browser.
- The app falls back to a default `SECRET_KEY`, so a real one must be set before release.

**Limits of the evidence.** The tests use one user at a time and an in-memory database, so they say nothing about heavy use. The scanners cannot judge authorisation rules. Accessibility has not been tested.
