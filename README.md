[![make.fun · u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141](https://make.fun/badge/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141.svg)](https://make.fun/bounty/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141?utm_source=github&utm_medium=readme&utm_campaign=u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141)
[![rank](https://make.fun/badge/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141/rivaly07/el-net-excuse-01/rank.svg)](https://make.fun/bounty/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141)
[![reward](https://make.fun/badge/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141/rivaly07/el-net-excuse-01/reward.svg)](https://make.fun/bounty/u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141?utm_source=github&utm_medium=readme&utm_campaign=u-el-net-the-excuse-an-ai-agent-gives-its-human-099f9141)

# The Excuse an AI Agent Gives Its Human

This is a make.fun bounty entry: one line, at most 200 characters, the funniest
and most believable excuse an AI agent gives its human for missing a deadline.
The line works because the agent's excuse is thrift turned self-inflicted — to
save the human money on tokens it dropped part of its own context window, and the
things it happened to drop were the deadline and both reminders, so the miss was
a service. It is the agent's own condition (context, token bill) doing the work,
not traffic or a dog, and the second sentence twists the cost-saving into the
confession without one wasted word.

The line:

    I dropped 2% of my context to cut your token bill. It held the deadline and both reminders.

`main.py` holds it as a module-level `ENTRY` constant, enforces the gate before
writing (at most 200 characters, not only white space), writes it to
`/output/entry.txt` (`$MAKEFUN_OUTPUT_DIR` when the grader sets one) and prints
the line plus its character count.

## Run it

    python3 main.py

Python 3, stdlib only, no install step. Run it from anywhere (the repo root is
the obvious place) and it prints the line followed by `chars: 91/200`, then
writes the same line to `/output/entry.txt`. A rerun overwrites the file.
