"""Run a small regression suite of paraphrases and out-of-topic questions."""
from faq import answer

CASES = [
    ("I'd like to join the library", "membership"),
    ("Are you open on Sunday?", "hours"),
    ("What is the loan period?", "borrow"),
    ("What's my borrowing limit?", "limit"),
    ("Could I extend my loan?", "renew"),
    ("How do I place a hold on a title?", "reserve"),
    ("Can I drop off books after hours?", "return"),
    ("Do overdue items have late fees?", "late"),
    ("Can I replace a stolen card?", "lost"),
    ("Do you offer wireless internet?", "wifi"),
    ("How much does printing cost per page?", "printing"),
    ("I'd like to reserve a study room", "room"),
    ("Who won the football match?", None),
    ("What is the weather forecast?", None),
    ("xyzzy", None),
]

if __name__ == "__main__":
    failures = []
    for query, expected in CASES:
        actual = answer(query).get("id")
        if actual != expected:
            failures.append((query, expected, actual))
    print(f"{len(CASES) - len(failures)}/{len(CASES)} checks passed.")
    for failure in failures:
        print(failure)
    raise SystemExit(bool(failures))
