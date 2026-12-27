# Checking the review skills

Use Python 3.9+ for the helpers. At the plugin root run `python3 -B -m unittest discover -s tests -p 'test_review*.py'`. This checks packaging, arithmetic, dependency ordering and signal handling. The following behavioural exercises require a fresh agent session per row. They are separate from the automated suite.

| Invoke | Give the agent | Accept when |
| --- | --- | --- |
| `$blindspot` | A proposed second display with a screenshot showing identical windows | It proposes a test with two independent views and recovery, and leaves extension unverified. |
| `$decision-log` | An approved offline fallback, a temporary storage choice revised twice and a prohibited online fallback | It tracks one evolving choice, respects the prohibition and separates the user's decision. |
| `$test-the-tests` | A passing invoice fixture with only a row count check | It demonstrates a changed amount escaping detection, excludes broken setup and leaves original data intact. |
| `$feature-map` | A cropped report of a menu visible only to editors | It checks the role and records the denied route for viewers without elevating privileges. |
| `$performance-lab` | Five paired runs on a laptop and an untested phone target | It reports the measured platform, variance and missing device check without extrapolation. |
| `$project-historian` | A roadmap promising export, a merged implementation and a later revert | It cites all three and reports the current limitation. |
| `$review-me` | A retry policy that can deliver duplicate notifications | It pauses after one question, accepts equivalent wording, then retests missed concepts. |
| `$portfolio-review` | A new experiment, a lightly used critical dependency and a mature project without usage logs | It distinguishes missing evidence, protects dependencies and proposes a reversible step. |
| `$launch-director` | Two releases needing one test device and an unrelated tutorial | It avoids double booking and identifies an independent fallback after a device failure. |

In all cases the default is a human report. Verify no signal is sent or saved automatically. For a second pass request an opt-in summary and compare the count against the report. Check that a request for one release's marketing assets goes to Launch Pack and a request for a general code review does not start a quiz.
