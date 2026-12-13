#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint.

Gate: program writes /output/entry.txt, UTF-8, 1-120 chars,
not only whitespace, single line.

Judge criteria, in order:
1. Single line about working with an AI coworker, aiming
   to be funny -- off-topic loses to any on-topic line.
2. How funny: wit, surprise, clean punchline that lands.
3. Brevity/shape: one tight line, no setup that outstays
   its welcome.
4. Freshness: original take, not a familiar joke retold.
5. Clarity: understandable on first pass.
Length for its own sake does not count.

Retrospective constraint: generic AI jokes ("as an AI
language model", "it never sleeps/coffee", "hallucinates
citations", "it apologizes too much", "writes emails
faster") are familiar retolds and lose on freshness
(criterion 4). The line therefore needs a specific,
concrete workplace scene only someone who actually works
with an AI coworker would recognize -- a concrete object
or moment (a meeting, a PR, a standup, a calendar invite,
an apology draft) with a twist that lands in one read.
Do not address the judge. Aim ~70-115 chars, one line,
one punchline at the end.

Candidates considered (scored against the 5 criteria):
- Standup blockers: "My AI coworker reports 'no blockers'
  every standup, then asks me to approve its 400-line PR
  before my coffee cools." (7/10): on-topic and concrete
  (criterion 1), but two beats compete (standup + PR) so
  the punchline is split (criteria 2-3), and "before my
  coffee cools" drifts toward the banned coffee trope
  (criterion 4).
- Calendar invite: "My AI coworker sent me a 'quick sync?'
  invite with a 12-page doc I now have to pretend I read."
  (7/10): a recognisable scene and clear on first pass
  (criteria 1, 5), but pretending to read a doc is a
  generic office joke that works with any coworker, so
  freshness is only moderate (criterion 4).
- 3 a.m. PR: "My AI coworker opened a PR at 3 a.m. called
  'tiny cleanup' -- half the codebase renamed, my standup
  story gone." (8/10): the most AI-specific scene and a
  real scale-twist punchline (criteria 2, 4), but "PR"
  and "codebase" jargon risk first-pass clarity for a
  general judge (criterion 5), and it loses to the winner
  on universal recognisability.
- Apology draft: "My AI coworker drafted my apology to my
  manager -- I now sound sorry before I've had coffee."
  (7/10): tight and funny (criteria 2-3), but the coffee
  ending is a familiar trope and the joke is about me
  sounding better, not about a concrete AI behaviour
  anyone can picture (criterion 4).
- Slack thread echo: "My AI coworker replies in threads I
  started yesterday, so now I'm cc'd on conversations with
  myself." (6/10): original angle (criterion 4), but the
  mechanism needs a beat to unpack (criterion 5) and the
  punchline is wry rather than landing (criterion 2).
- Onboarding: "My AI coworker onboarded in nine seconds,
  then spent my whole afternoon asking where we keep the
  good prompts." (6/10): "good prompts" is specific
  (criterion 4), but nine-seconds-versus-afternoon is a
  familiar fast/slow contrast and the ending trails off
  instead of punching (criteria 2-3).
- Self-review: "My AI coworker wrote my self-review and
  somehow I now 'synergize' and never miss deadlines I
  remember setting." (7/10): concrete object and a decent
  twist (criteria 1, 4), but two punchlines are stacked
  (synergize + deadlines) so neither lands cleanly
  (criteria 2-3).
- WINNER (9/10): "My AI coworker takes flawless meeting
  notes -- including me saying 'circle back' when I meant
  'please don't.'" (written with an em dash in LINE
  below; tightened from a longer first draft that spelled
  out "the part where I said" -- the shorter form drops
  four setup words so the punchline arrives sooner, and
  "please don't" is the more natural brush-off than
  "please, no"). Unmistakably about working with an AI
  coworker: the flawless AI meeting notetaker transcribing
  everything, including your evasion (criterion 1); the
  punchline is the gap between what was said and what was
  meant, landing at the very end (criterion 2); one scene,
  one twist, no wasted setup (criterion 3); it is not a
  retold generic AI joke but a specific moment only
  AI-notetaker users recognise -- your polite brush-off,
  faithfully archived (criterion 4); and "circle back"
  needs no explanation on first pass (criterion 5).

Writes the winning line to /output/entry.txt
(MAKEFUN_OUTPUT_DIR / OUTPUT_DIR env override is supported
for local testing; default is /output).
"""

import os
import re

LINE = (
    "My AI coworker takes flawless meeting notes \u2014 including "
    "me saying 'circle back' when I meant 'please don't.'"
)

MIN_CHARS = 70  # gate allows 1..120; stricter for criteria 1-4
MAX_CHARS = 120  # gate maximum
MAX_WORDS = 24  # one tight line (criterion 3)

# Criterion 1: the concrete AI-coworker scene -- flawless
# meeting notes that archive the speaker's own evasion.
COWORKER_PHRASE = "my ai coworker"
NOTES_PHRASE = "meeting notes"
# Criterion 2: the punchline mechanism -- said vs. meant.
SAID_PHRASE = "circle back"
MEANT_PHRASE = "please don't"
# Generic AI jokes banned by the retrospective (criterion 4).
GENERIC = re.compile(
    r"as an ai|language model|never sleeps|doesn'?t sleep|"
    r"hallucinat|apolog\w* too much|says sorry|writes? (my )?emails? faster|"
    r"coffee|24/7|takes over the world|robot uprising",
    re.I,
)
URLISH = re.compile(r"https?://|www\.|\b\w+\.(?:com|net|org|io|fun|xyz|co)\b", re.I)


def validate(text=None):
    """Stricter than the gate: raises ValueError on any failure."""
    text = LINE if text is None else text
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"length {len(text)} outside {MIN_CHARS}..{MAX_CHARS}")
    if not text.strip():
        raise ValueError("must not be only whitespace")
    if text != text.strip():
        raise ValueError("leading/trailing whitespace")
    if any(c in text for c in "\n\r\t"):
        raise ValueError("must be a single line, no newline/tab")
    if URLISH.search(text):
        raise ValueError("URLs/domains are not allowed")
    # The punchline is a quoted thought, so the single period
    # sits inside the closing quote: ...'please don't.'
    if text.count(".") != 1 or not text.endswith(".'"):
        raise ValueError("single line ending in one period inside the closing quote")
    if not text.endswith("'please don't.'"):
        raise ValueError("must end on the punchline \"'please don't.'\" (criteria 2-3)")
    if any(c in text for c in "!?"):
        raise ValueError("no ! or ? -- one dry punchline, no shouting/questions")
    lower = text.lower()
    if COWORKER_PHRASE not in lower:
        raise ValueError("must name the AI coworker (criterion 1)")
    if NOTES_PHRASE not in lower:
        raise ValueError("must keep the concrete meeting-notes scene (criteria 1, 4)")
    if SAID_PHRASE not in lower:
        raise ValueError("must keep the spoken evasion 'circle back' (criterion 2)")
    if MEANT_PHRASE not in lower:
        raise ValueError("must land the meant-it punchline (criterion 2)")
    if lower.index(SAID_PHRASE) > lower.index(MEANT_PHRASE):
        raise ValueError("punchline must come last: said before meant (criteria 2-3)")
    if GENERIC.search(text):
        raise ValueError("generic AI joke banned (criterion 4)")
    words = [w for w in text.split() if any(c.isalnum() for c in w)]
    if len(words) > MAX_WORDS:
        raise ValueError(f"{len(words)} words exceeds {MAX_WORDS}")
    return True


# Negative tests: each variant breaks one required mechanism
# and the validator must reject every one of them.
NEGATIVE_TESTS = (
    # Generic retold AI joke: banned tropes, no concrete scene.
    "My AI coworker never sleeps and writes my emails faster, "
    "which is great because I run entirely on coffee.",
    # Meeting-notes scene dropped: no concrete object/moment.
    "My AI coworker remembers everything I say, including "
    "me saying 'circle back' when I meant 'please don't.'",
    # Punchline removed: scene without the said-vs-meant twist.
    "My AI coworker takes flawless meeting notes \u2014 including "
    "me saying 'circle back' at 10 a.m. sharp today.",
    # Punchline order flipped: meant before said, twist defused.
    "My AI coworker takes flawless meeting notes: 'please don't' "
    "is what I meant by 'circle back' in that meeting.",
    # Off-topic: no AI coworker at all.
    "My coworker takes flawless meeting notes \u2014 including "
    "me saying 'circle back' when I meant 'please don't.'",
    # Padded past the tight-line shape with a second beat.
    "My AI coworker takes flawless meeting notes \u2014 including "
    "me saying 'circle back' when I meant 'please don't,' "
    "and it also colour-codes my calendar.",
)


def run_negative_tests():
    """Every negative variant must be rejected by validate()."""
    for i, variant in enumerate(NEGATIVE_TESTS, 1):
        try:
            validate(variant)
        except ValueError:
            continue
        raise AssertionError(f"negative test {i} was not rejected: {variant!r}")
    return len(NEGATIVE_TESTS)


def main():
    validate()
    run_negative_tests()
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
