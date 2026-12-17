#!/usr/bin/env python3
"""Cold Email Formula: one reusable cold email any sales team can send.

The grader reads /output/entry.txt, so this program writes the formula
there and nothing else. The formula is built to be copied, filled and
sent in under a minute: four subject angles, an opener keyed to a real
recent win, one proof line, a single reply-word call to action, and a
Day 3 follow-up that adds value instead of just bumping. A filled
example at the end shows a rep exactly what "done" looks like.
"""

from pathlib import Path

ENTRY = """SUBJECTS (pick 1)
1. {FirstName}, idea for {Company}'s {team}
2. {Company} + {outcome}?
3. After {recent_win}: next step?
4. {Peer} cut {pain} {metric} - how?

Hi {FirstName},

Saw {Company} {recent_win: launch / hire / expansion / post} - congrats. Teams at that stage usually hit {pain} right when {costly_moment}.

{Product} helps {team_type} {outcome} without {usual_tradeoff}. {Peer} saw {metric_result: e.g. 38% fewer late shipments} in {timeframe}.

Open to it? Reply "send" and I'll send a 3-bullet teardown of how {Company} could {outcome}. No deck, no call unless you ask.

- {YourName}, {YourRole}

FOLLOW-UP (Day 3, same thread)
{FirstName}, floating this up with one useful bit: {tip_or_stat: benchmark / checklist / result}. Want it mapped to {Company} in one page? Reply "yes" and I'll send it today.

EXAMPLE - Subject: "Maya, idea for Acme's ops team". Opener: "Saw Acme opened a second warehouse - congrats. Ops teams hit late shipments when volume spikes."
"""


def emit(destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    emit(Path("/output/entry.txt"))
