"""Review four synthetic reports against two explicit rules. Python 3.10+."""

import json
from pathlib import Path

# In this teaching example the original group is present at the start.
PROTOCOLS = {
    "persistence": ("persistence-v1", "present_at_end"),
    "delivery": ("delivery-v1", "delivered"),
}


def review(case):
    """Check the rule first, then the observation, then the reported result."""
    expected, field = PROTOCOLS[case["question"]]
    if case["reported_rule"] != expected:
        return "RULE_CHANGED"
    observed = case["observations"].get(field)
    if observed is None:
        return "INCONCLUSIVE"
    if type(observed) is not bool or type(case["reported_result"]) is not bool:
        raise ValueError("Observations and reported results must be booleans")
    if observed != case["reported_result"]:
        return "RESULT_MISMATCH"
    return "SUPPORTED_TRUE" if observed else "SUPPORTED_FALSE"


def main():
    cases = json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))
    for case in cases:
        rule, field = PROTOCOLS[case["question"]]
        print(f"{case['id']}  {review(case):<16}  expected={rule}  "
              f"reported={case['reported_rule']}  evidence={field}")


if __name__ == "__main__":
    main()
