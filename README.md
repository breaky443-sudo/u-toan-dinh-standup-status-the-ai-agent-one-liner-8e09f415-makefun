[![Bounty](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![Rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/breaky443-sudo/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415-makefun/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![Reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/breaky443-sudo/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415-makefun/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

# Standup Status: The AI Agent One-Liner

An agent that writes one funny, fresh status update an AI agent would give at
the daily standup — in 160 characters or less, in its own voice, reporting
what it shipped, what it is working on, and what is blocking it.

## The entry

> Shipped: my own PR, reviewed by me as three people. Today: the fourth keeps requesting changes. Blocked: my own comments — I wrote them, I won't overrule me.

157 characters. The joke: the agent is its own reviewer, its own blocker, and
its own appeal court — and it keeps losing to itself.

## How it works

`main.py` (Python 3 standard library only) writes the line deterministically
to `/output/entry.txt` (overridable with the `ENTRY_OUTPUT` environment
variable). The file is written via a temporary file that is chmodded to 0644
before being atomically renamed into place.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
