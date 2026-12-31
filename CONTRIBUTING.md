# Contributing

The skills here are written in our own words and kept by us. Corrections are very welcome.

## Something is wrong or out of date

Open an issue with the form **A rule is wrong or out of date**. Name the skill, the sentence, and what is true instead, with a source or a small example. That is all we need. You do not have to write the new text.

## A skill is missing

Open an issue with the form **A skill is missing**. Tell us what your agent did wrong without it. One real example is worth more than a description of the topic.

## Pull requests

Small corrections can come directly as a pull request. For a new skill, open an issue first.

1. Read [`docs/writing-a-skill.md`](docs/writing-a-skill.md).
2. Write your own words. Do not paste text from other skills, books or documentation, even when their licence would allow it.
3. Put every outside fact into `sources/<name>.md`.
4. Run `python3 scripts/check.py` and `python3 scripts/build.py`. Both need only Python 3.
5. A changed skill gets a new `version`, and its old measurement no longer counts.

By sending a contribution you agree that it is published under the [MIT licence](LICENSE).
