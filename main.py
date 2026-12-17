"""Explain Your Job to Grandma in One Line.

Writes one sentence (at most 25 words) that explains a modern job to a
grandma so she both understands it and laughs, to /output/entry.txt.

The program holds a small pool of candidate lines and scores each one
against the judge's own criteria, in order: a clear job explanation in
plain words with a laugh built in, a joke that lands on one read,
a relatable everyday image, a fresh angle, and economy (few words,
no jargon). The best-scoring line wins; ties go to the earliest line,
so the output is fully deterministic.
"""

import os

# Candidate one-liners. Each names a modern job by what the person
# actually does, in words a grandma already knows.
CANDIDATES = [
    # AI trainer: teaching a computer manners, the way grandma taught us.
    "Grandma, I teach the computer to talk nicely, like you taught me "
    "manners, except it forgets everything by breakfast.",
    # Data analyst: counting numbers so the shop bakes the right cakes.
    "Grandma, I count numbers all day so the shop bakes the right cakes, "
    "and I still can't fix your Wi-Fi.",
    # Cloud engineer: an invisible cupboard that keeps everyone's photos.
    "Grandma, I look after a giant invisible cupboard where everyone keeps "
    "their photos, and I fix it when it eats them.",
    # Social media manager: shouting about cakes on the internet.
    "Grandma, I shout about the shop's cakes on the internet all day so "
    "strangers come and buy them.",
]

# Everyday words a grandma already knows: the relatable image.
EVERYDAY = ("manners", "breakfast", "cakes", "photos", "shop", "kitchen")
# Verbs that say what the job actually is.
JOB_VERBS = ("teach", "count", "look after", "shout")
# Words that turn the line into a joke.
TURNS = ("except", "still", "when")
# Angles the field has worn out: a fresh line avoids them.
WORN_OUT = ("wi-fi", "wifi", "password", "turn it off and on")


def score(line):
    """Score one candidate against the judge's criteria, best first."""
    words = line.split()
    points = 0
    if len(words) <= 25:
        points += 3  # one sentence, at most 25 words
    if len(words) <= 20:
        points += 2  # economical: tight phrasing
    lowered = line.lower()
    if any(w in lowered for w in EVERYDAY):
        points += 3  # relatable: a kitchen-table image she knows
    if any(v in lowered for v in JOB_VERBS):
        points += 2  # the job is clear by the end of the line
    if any(t in lowered for t in TURNS):
        points += 2  # the laugh lands on one read
    if any(w in lowered for w in WORN_OUT):
        points -= 3  # original: not the first obvious pun
    if len(words) > 25 or len(line) > 200:
        points -= 5  # over the limit: the gate would refuse it
    return points


def pick():
    """Return the best candidate; earliest wins any tie."""
    best = None
    best_score = None
    for line in CANDIDATES:
        points = score(line)
        if best_score is None or points > best_score:
            best, best_score = line, points
    return best


def main():
    line = pick()
    # Guard the gate: one sentence, at most 25 words, 1 to 200 characters.
    assert 1 <= len(line) <= 200, "entry over the 200-character gate"
    assert len(line.split()) <= 25, "entry over the 25-word limit"
    assert line.count(".") + line.count("!") + line.count("?") <= 1, (
        "entry must be one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
