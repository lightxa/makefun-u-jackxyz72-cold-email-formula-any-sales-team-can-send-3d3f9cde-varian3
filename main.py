"""Cold email formula v3: lead with a draft already made for the prospect.

Instead of pitching a meeting or pricing the problem, the rep does one small
piece of real work first, shows a line of it, and asks only for permission to
send it. The follow-up improves the draft rather than bumping the thread.
"""
import os

ENTRY = """THE DRAFT-IN-HAND FORMULA (fill every [ ])

SUBJECT (pick one):
1. I drafted [deliverable] for [Company]
2. [Name], want to see your [deliverable]?
3. A rough [deliverable] for [Company] - tear it apart?

Hi [Name],

I used [public source: pricing page / job post / menu] to draft a [deliverable: email / quote / ad] for [Company] with [Product]. One line from it: "[concrete line from the draft]".

It took [X minutes], needs no new [tool/process], and [Product] plugs into [current tool] to [specific outcome]. Happy to be wrong on details; your edits would sharpen it.

Want me to send the one-page draft? Reply "send" and it is yours, no call attached. Reply "no" and I delete it.

[Your name], [Product]

FOLLOW-UP (day 3, same thread):
[Name], I tightened the draft: [one improvement, e.g. a shorter mobile version]. Reply "send" and I will drop both versions here. Wrong person? A name is plenty.

SEND RULE: Only send if the draft truly exists; one real detail beats ten compliments.
"""


def main():
    assert ENTRY.strip()
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
