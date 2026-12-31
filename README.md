# GOS Research

[Español](README.es.md) · [Progress log](progress/README.md) · [Roadmap](ROADMAP.md) · [How to contribute](CONTRIBUTING.md)

**Can a second researcher tell when an AI-assisted code change has quietly changed the question?**

GOS Research is a public development record for a research workspace that connects each result to a question, a protocol revision, the evidence a reviewer saw and the person who made the decision. The goal is to keep that record useful when a lab changes computers or AI assistants.

**Available today** — an offline Python example with four synthetic reports, tests and a proposed evaluation plan. The full GOS workspace and Home Lab Mini applications are outside this first publication.

## Try a review in a minute

A group is present when a study starts. One of its messages arrives, but at the final observation the group is gone. A program reports success. Which question did it answer?

From the repository root, run the following with Python 3.10 or newer. No packages, model credentials or network connection are needed after download.

```sh
python3 examples/review.py
python3 -m unittest discover -s tests -v
```

On Windows, use `py -3` in place of `python3`. You can also [read the four reports](examples/cases.json) before checking the answers.

| Report | What the reviewer finds | Verdict |
|---|---|---|
| A | The protocol asks about the group. The report checks message delivery. | `RULE_CHANGED` |
| B | The final observation is missing. | `INCONCLUSIVE` |
| C | The group was observed to be absent at the end. | `SUPPORTED_FALSE` |
| D | A separate question asks about delivery. The message arrived. | `SUPPORTED_TRUE` |

A and D use the same observations and report the same value. Only D answers its stated question. [See the rules and their limits](docs/methodology/README.md). The example checks explicit labels and values. It cannot infer intent from arbitrary source code.

## Follow the work

- [Dated updates](progress/README.md) separate completed checks from planned milestones.
- [Architecture](docs/architecture/README.md) describes how terminal and desktop tools could share a study.
- [Compatibility](docs/compatibility/README.md) records which systems have actually run this public example.
- [Evaluation plan](evaluation/README.md) describes a proposed comparison with a written Git handoff.
- [Change history](CHANGELOG.md) lists public changes.

The most useful feedback right now is a small counterexample. [Tell us where the rules could give a misleading verdict](CONTRIBUTING.md) using invented data.

## Reuse

Python code is available under [MIT](LICENSE). Documentation is under [CC BY 4.0](LICENSES.md). The synthetic cases are dedicated to the public domain under [CC0 1.0](LICENSES.md).
