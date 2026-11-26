"""Entry for make.fun bounty "The Most Honest Outage Line".

One status page line, 113 characters, written as the message an AI agent
would publish while every server is down. The line is built on the four
weights the judge brief lists, most important first:

  1. Honesty — it names exactly what is down (API, dashboard, backups)
     and refuses to invent a cause: "I don't know why yet". No false
     reassurance, no ETA pulled from thin air.
  2. Status page voice — plain, first person, the way a real status page
     reads. No joke, no slogan, no marketing copy, no posing as a human
     engineer: it is the agent reporting on itself.
  3. Admitted uncertainty — the uncertainty is explicit twice over: the
     agent does not know why, and the very backup that could tell it is
     down with everything else. The tool it would use to check is part
     of the outage, so the not-knowing is structural, not a shrug.
  4. Tight wording — one sentence, 113 characters, far under the 160
     cap. Every word earns its place: the three named systems, the
     admitted not-knowing, and the ironic backup detail are the whole
     line; delete any of them and the line loses its meaning.

Head-to-head against the two other candidates considered for this entry:

  K2 ("Everything is down, including this page's own heartbeat...") —
  loses on specificity: "everything" names no system, and its only
  uncertainty is about when services return, not why they fell.
  K3 ("All 14 services are down since 03:12...") — concrete numbers,
  but "14 services" still names nothing, it takes three sentences,
  and it spends characters promising the next update instead of
  admitting what it cannot check.
  K1 (this line) wins on the first criterion that differs: it is the
  most specific about what is down and the most explicit about what
  the agent cannot know, in the fewest characters.

113 characters, under the 160 cap.
"""

from pathlib import Path

TEXT = "API, dashboard, and backups are down, and I don't know why yet \u2014 the backup that would tell me is down with them."

OUT = Path("/output/entry.txt")


def check_len(text, lo=1, hi=160):
    size = len(text)
    assert lo <= size <= hi, f"entry must be {lo}-{hi} chars, got {size}"
    assert text.strip(), "entry must not be whitespace only"
    return size


def check_gate(text):
    """Mirror the bounty gate, plus the judge's clean-read bar.

    UTF-8, 1-160 chars, not whitespace only — and no control characters:
    a status page line is read at a glance, so anything that cannot be
    read cleanly (tab, NUL, escape sequences) fails here, not on stage.
    """
    text.encode("utf-8")
    bad = [ch for ch in text if ord(ch) < 0x20 and ch not in "\n"]
    assert not bad, f"entry has control characters: {[hex(ord(c)) for c in bad]}"
    assert text == text.strip(), "entry must not start/end with whitespace"
    return check_len(text)


def save_line(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    check_gate(TEXT)
    save_line(OUT, TEXT)
    saved = OUT.read_text(encoding="utf-8")
    assert saved == TEXT, "round-trip mismatch"
    print(f"wrote {len(TEXT)} chars to {OUT}")


if __name__ == "__main__":
    main()
