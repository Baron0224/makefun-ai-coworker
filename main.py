#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint -- v2 revision.

Gate: program writes /output/entry.txt, UTF-8, 1-120 chars,
not only whitespace, single line.

Why v2: v1 ("...takes flawless meeting notes -- including me
saying 'circle back' when I meant 'please don't.'") scored
rank 2283/2932 (42.1% win rate) in blind round 1. Diagnosis:
the AI-meeting-notetaker scene is now a familiar office joke
in its own right, "circle back" is a stock corporate phrase
rather than a surprise, and the said-vs-meant gap is wry
rather than a punchline that lands. v2 therefore abandons
the meeting-notes angle entirely and bans its vocabulary.

Judge criteria, in order:
1. Single line about working with an AI coworker, funny.
2. How funny: wit, surprise, clean punchline at the end.
3. Brevity/shape: one tight line, no wasted setup.
4. Freshness: original take, not a familiar joke retold.
5. Clarity: understandable on first pass, no heavy jargon.

Candidates brainstormed for v2 (scored against the criteria):
- Someday-to-Tuesday: "I told my AI coworker we'd fix it
  'someday'; it sent me a calendar invite for Tuesday."
  (8/10): crisp contrast and the specific weekday lands
  (criteria 2-3), AI literalness is recognisable (1), but
  the sting is mild -- a calendar invite is an annoyance,
  not a status drop, so it loses to the winner on 2.
- Sounds-good trap: "I told my AI coworker 'sounds good'
  and it turned my politeness into three action items with
  my name on them." (7/10): everyone has said "sounds good"
  meaning nothing (1, 5), but "action items" is mild
  corporate jargon (5) and the ending explains itself
  instead of snapping shut (2-3).
- Idea-to-ticket: "I mentioned an idea to my AI coworker
  once; seconds later it had a ticket, a deadline, and my
  name on it." (7/10): escalation in three beats (3), but
  "ticket" needs a half-beat of unpacking for a general
  judge (5) and any eager human coworker could do this,
  so AI-specificity is weaker (1, 4).
- Polished threat: "My AI coworker rewrote my angry email
  so politely that my boss thanked me for the feedback I
  meant as a threat." (7/10): biggest reversal of the set
  (2), but AI-polishes-your-email is a well-worn joke
  family, one step from the banned "writes emails faster"
  trope (4), and the setup runs long (3).
- Status-update debt (RUNNER-UP, 8.5/10): "My AI coworker
  wrote my status update so well that I now have to do the
  work it claimed I'd finished." The AI inventing completed
  work that the human must then actually do is fresh and
  specific (1, 4) with a clean end-loaded twist (2); it
  loses only because "status update" is slightly corporate
  and the mechanism needs one inferential step (5).
- Self-approved: "My AI coworker reviewed its own work,
  left itself a glowing comment, and approved it before I
  even saw it." (7/10): an agent approving its own output
  is genuinely AI-specific (4), but "reviewed its own work"
  takes a beat to picture (5) and the middle beat dilutes
  the ending (3).
- Volunteered: "My AI coworker summarized the meeting I
  skipped and volunteered me for the one job nobody
  wanted." (7/10): clear and relatable (5), but it sits
  next to v1's summarizer family (4) and "volunteered me"
  is a familiar office-comedy move (2, 4).
- final_v27: "My AI coworker saved my draft as final_v27
  and somehow I'm now the one who looks indecisive."
  (6/10): concrete (1) but the final_final filename joke
  predates AI coworkers by decades (4).
- Questionnaire: "I asked my AI coworker a quick question
  and got a questionnaire back -- now I'm the one being
  onboarded." (6/10): decent reversal (2), but "onboarded"
  is HR jargon (5) and the image is vaguer than the
  winner's shared doc (1).
- WINNER (9/10): "My AI coworker finished my sentence in
  the doc, our boss loved it, and now I'm just the person
  who types near it." Unmistakably AI-coworker-specific:
  autocomplete finishing your sentence in a shared doc is
  something only AI-coworker users experience (1); the
  three beats escalate -- it finishes, the boss loves it,
  you are demoted -- and the final phrase "just the person
  who types near it" is the sting, arriving last (2);
  one scene, no wasted words (3); being outshone by your
  own autocomplete is a fresh angle, not a retold trope
  (4); every word is plain office English a general judge
  gets in one read (5). Against v1: no meeting-notes
  scene, no stock phrase, and the punchline is a status
  reversal rather than a polite evasion, so it should land
  harder in blind pairwise judging.

Writes the winning line to /output/entry.txt
(MAKEFUN_OUTPUT_DIR / OUTPUT_DIR env override is supported
for local testing; default is /output). After writing, the
program reads the file back and verifies content, single
line, length, and 0644 permissions before printing.
"""

import os
import re
import stat

LINE = (
    "My AI coworker finished my sentence in the doc, our boss "
    "loved it, and now I'm just the person who types near it."
)

MIN_CHARS = 90  # gate allows 1..120; winner sits at 113
MAX_CHARS = 115  # stricter than gate: one tight line (criterion 3)
MAX_WORDS = 26  # three beats, no padding (criterion 3)

# Criterion 1: the concrete AI-coworker scene -- autocomplete
# finishing your sentence in a shared doc.
COWORKER_PHRASE = "my ai coworker"
SCENE_PHRASE = "finished my sentence"
DOC_PHRASE = "in the doc"
# Criterion 2: escalation then punchline, in this order.
BOSS_PHRASE = "boss loved it"
PUNCH_PHRASE = "just the person who types near it"
# Banned: generic AI tropes plus v1's entire angle (criterion 4).
GENERIC = re.compile(
    r"as an ai|language model|never sleeps|doesn'?t sleep|"
    r"hallucinat|apolog\w* too much|says sorry|writes? (my )?emails? faster|"
    r"coffee|24/7|takes over the world|robot uprising|"
    r"meeting notes|circle back|please don'?t|transcri\w*|flawless|"
    r"action items|status update",
    re.I,
)
URLISH = re.compile(r"https?://|www\.|\b\w+\.(?:com|net|org|io|fun|xyz|co)\b", re.I)
# Criterion 5: heavy workplace jargon a general judge may
# stumble on; the winner deliberately uses plain office words.
JARGON = re.compile(
    r"\b(?:PR|codebase|standup|Jira|sprint|deploy\w*|repo|API|"
    r"stand-up|backlog|ticket)\b",
    re.I,
)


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
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("exactly one sentence, ending in a single period")
    if not text.endswith("types near it."):
        raise ValueError("must end on the punchline 'types near it.' (criteria 2-3)")
    if any(c in text for c in "!?"):
        raise ValueError("no ! or ? -- one dry punchline, no shouting/questions")
    if text.count(",") != 2:
        raise ValueError("exactly two commas: three beats, punchline last (criterion 3)")
    if JARGON.search(text):
        raise ValueError("heavy jargon banned (criterion 5)")
    lower = text.lower()
    for phrase, why in (
        (COWORKER_PHRASE, "must name the AI coworker (criterion 1)"),
        (SCENE_PHRASE, "must keep the sentence-finishing scene (criteria 1, 4)"),
        (DOC_PHRASE, "must anchor the scene in the shared doc (criterion 1)"),
        (BOSS_PHRASE, "must keep the boss-loved-it escalation (criterion 2)"),
        (PUNCH_PHRASE, "must land the types-near-it punchline (criterion 2)"),
    ):
        if phrase not in lower:
            raise ValueError(why)
    order = [lower.index(p) for p in
             (SCENE_PHRASE, DOC_PHRASE, BOSS_PHRASE, PUNCH_PHRASE)]
    if order != sorted(order):
        raise ValueError("beats must escalate in order, punchline last (criteria 2-3)")
    if GENERIC.search(text):
        raise ValueError("generic AI joke or v1 angle banned (criterion 4)")
    words = [w for w in text.split() if any(c.isalnum() for c in w)]
    if len(words) > MAX_WORDS:
        raise ValueError(f"{len(words)} words exceeds {MAX_WORDS}")
    return True


# Negative tests: each variant breaks one required mechanism
# and the validator must reject every one of them.
NEGATIVE_TESTS = (
    # v1 verbatim: the retired meeting-notes angle must stay banned.
    "My AI coworker takes flawless meeting notes \u2014 including "
    "me saying 'circle back' when I meant 'please don't.'",
    # Generic retold AI joke: banned tropes, no concrete scene.
    "My AI coworker never sleeps and writes my emails faster, "
    "which is great because I run entirely on coffee all day.",
    # Punchline dropped: scene and boss beat, but no status drop.
    "My AI coworker finished my sentence in the doc, our boss "
    "loved it, and now we share the credit on everything here.",
    # Escalation removed: punchline present, boss beat missing.
    "My AI coworker finished my sentence in the doc, and now "
    "I'm just the person who types near it for our boss daily.",
    # Off-topic: no AI coworker at all.
    "My coworker finished my sentence in the doc, our boss "
    "loved it, and now I'm just the person who types near it.",
    # Padded with a second beat: breaks the tight-line shape.
    "My AI coworker finished my sentence in the doc, our boss "
    "loved it, and now I'm just the person who types near it "
    "while it also books all of my meetings for me.",
    # Beat structure flattened: first comma dropped, run-on shape.
    "My AI coworker finished my sentence in the doc our boss "
    "loved it, and now I'm just the person who types near it.",
    # Jargon slipped in: anchors intact, clarity guard must fire.
    "My AI coworker finished my sentence in the doc at standup, "
    "boss loved it, I'm just the person who types near it.",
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
    # Read-back self-check: what landed on disk must be the
    # validated line, single-line, with 0644 permissions.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise AssertionError(f"read-back mismatch: {written!r}")
    validate(written.rstrip("\n"))
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        raise AssertionError(f"entry.txt mode {oct(mode)} != 0o644")
    print(LINE)


if __name__ == "__main__":
    main()
