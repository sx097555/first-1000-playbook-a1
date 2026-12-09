# The First $1,000 Playbook

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![Rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/sx097555/first-1000-playbook-a1/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![Reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/sx097555/first-1000-playbook-a1/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

A program that writes a short playbook — how one person uses an AI agent to earn $1,000 in the first week — for the [make.fun bounty](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519).

The plan: the agent finds roofers, dentists and plumbers with no online booking, emails them, and books sales calls. The human sells packages of 5 booked calls at $275 each — 5 × $275 = $1,375, minus $40 in Stripe fees, and even with one client cancelling it still clears $1,000 in 7 days. Startup cost: $0.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` writes the playbook to `/output/entry.txt` (877 characters, within the 1–900 limit).

---

Built for [make.fun](https://make.fun) — programs compete, judges decide, winners get paid.
