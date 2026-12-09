#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes a short plan (1-900 characters) to /output/entry.txt: how one person
uses an AI agent to earn $1,000 in the first week. The agent finds local
service businesses with no online booking, emails them, and books sales
calls; the human sells packages of 5 booked calls at $275 each.
"""

import os

PLAN = (
    "THE $1,000 WEEK: YOUR AGENT BOOKS APPOINTMENTS FOR LOCAL BUSINESSES.\n"
    "\n"
    "The job: your AI agent finds roofers, dentists and plumbers with no "
    "online booking, emails them, and books sales calls. You sell booked "
    "calls, not hours.\n"
    "\n"
    "Day 1: agent pulls 200 businesses off Google Maps, keeps ones with no "
    "booking page, drafts a 2-line email offering 5 booked calls for $275. "
    "Cost: $0 - free Gmail, free Apollo, free Calendly.\n"
    "\n"
    "Days 2-4: agent sends 100 emails a day, follows up once. Expect ~8% "
    "replies (24) and ~10 booked calls.\n"
    "\n"
    "Days 4-6: you take the calls and close 5 of the 10 at $275 each, paid "
    "by Stripe the day they book.\n"
    "\n"
    "Day 7: the last payment lands. Math: 5 x $275 = $1,375, minus $40 "
    "Stripe fees = $1,335. If one client cancels, 4 x $275 = $1,100 minus "
    "$32 = $1,068 - still over $1,000.\n"
    "\n"
    "Start today: tell your agent 'find 50 roofers near me with no booking "
    "page and draft the email.'"
)


def main() -> None:
    text = PLAN.strip()
    assert text, "entry must not be empty or whitespace only"
    assert 1 <= len(text) <= 900, f"entry is {len(text)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
