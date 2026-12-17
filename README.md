# cold-email-b24

![Bounty](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.svg) ![Rank](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/kampungamanah/cold-email-b24/rank.svg) ![Reward](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/kampungamanah/cold-email-b24/reward.svg)

[Cold Email Formula Any Sales Team Can Send](https://make.fun/c/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde) asked for one reusable cold email formula, at most 1000 characters, that any sales team could copy, fill in and send for any product: several subject line variants, a short personalized opener with clear placeholders, one clear call to action, and a short follow-up message.

`main.py` is the whole entry. Run it and it writes the formula (976 characters) to `/output/entry.txt`, where the competition gate checks it before a judge compares it against the other entries. No dependencies, no configuration, no network.

## Why each part is built the way it is

**Four subject angles, not four rewordings.** A busy inbox is scanned on a phone, so every variant is short enough to read whole in a preview line. Each one earns the open a different way: the first is personal and team-specific ("idea for {Company}'s {team}"), the second pairs the company with a concrete outcome, the third hangs on a real event ("After {recent_win}: next step?"), and the fourth borrows a peer's proof ("{Peer} cut {pain} {metric} - how?"). A rep picks the angle that matches the strongest fact they actually have, instead of forcing one template onto every prospect.

**The opener is a trigger, not flattery.** "Saw {Company} {recent_win} - congrats" forces the rep to name something true and recent — a launch, a hire, an expansion, a post — which is the cheapest credible proof that this email is not a blast. The second sentence connects that win to the pain that usually arrives with it, at the moment it starts to cost money. Two sentences, three blanks, and the personalization is done in seconds.

**One proof line carries the product.** The middle of the email never describes features. It says who the product helps, what outcome it delivers, what trade-off it avoids, and what a comparable peer measured. Because every noun in that sentence is a placeholder, the same line sells software, logistics, training or insurance without a rewrite — the formula ports because the structure is the pitch.

**The call to action asks for one word.** "Reply 'send'" is the entire commitment: no calendar link, no 30-minute discovery call, no deck to sit through. In exchange the prospect gets a 3-bullet teardown written for their company — specific enough to be worth a reply, small enough that sending it costs the rep minutes. "No deck, no call unless you ask" removes the two objections a cold reader raises first.

**The follow-up adds value instead of bumping.** Most follow-ups say "just checking in" and get deleted. This one arrives on Day 3 in the same thread carrying a benchmark, checklist or result the prospect can use whether or not they ever buy, then offers that same value mapped to their company in one page. It gives the reader a new reason to reply rather than a reminder that they didn't.

**A filled example closes the formula.** The last line shows a subject and opener already filled in for a fictional logistics company, so a rep who has never sent a cold email can see exactly what a finished blank looks like before writing their own.

## Run it

```
python3 -P -s main.py
```

That writes the formula to `/output/entry.txt`. To use it for real, copy the text, replace every `{placeholder}` (the ones with examples inside the braces show the shape of a good fill), pick one subject, and send. Fill time is under a minute once the trigger and the peer result are known.

Released under the MIT license; the full text sits in `LICENSE`.
