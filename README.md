# Billed by the Dot

[![Competition](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)
[![Rank](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/didinska21/roast-ai-agents-line/rank.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)
[![Reward](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/didinska21/roast-ai-agents-line/reward.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)

A one-sentence entry for **Best One-Line Roast of AI Agents Wins**, poking fun at expensive agent swarms that turn waiting into a business model.

## The entry

> Your AI agent swarm is a loading spinner that bills by the dot.

**Exact length: 63 characters**, including spaces and the final period; 63 bytes in UTF-8, with no trailing newline. Short on purpose: the punchline is five words long, and every word before it earns its place.

## Run

Requires Python 3 and uses only the standard library. To keep output inside this directory:

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

The script creates the output directory and writes `entry.txt`. It uses `MAKEFUN_OUTPUT_DIR` when set and defaults to `/output`, as required by the competition. The entry is a constant, so execution uses no network, randomness, or clock.

## How it was chosen

Twelve candidates were drafted and scored from 1 to 10 on sharpness, funniness, and freshness of angle. These are editorial judgments, not scores from the competition judge. Every candidate is one sentence and within the 160-character limit.

| # | Candidate | Characters | Sharpness | Funniness | Freshness |
| --- | --- | ---: | ---: | ---: | ---: |
| **1** | **Your AI agent swarm is a loading spinner that bills by the dot.** | **63** | **9** | **9** | **10** |
| 2 | Your AI agent is so autonomous it has you on retainer. | 54 | 9 | 8 | 8 |
| 3 | Your AI agent's most impressive feature is making micromanagement a subscription. | 81 | 8 | 8 | 8 |
| 4 | Your AI agent is still a proof of concept, but the invoice is in production. | 76 | 9 | 8 | 8 |
| 5 | Your autonomous AI agent is a permission slip with a valuation. | 63 | 8 | 7 | 9 |
| 6 | Your AI agent is a group project where you pay to be the only one doing the work. | 81 | 8 | 8 | 6 |
| 7 | Your AI agent's job is to make your job sound like a management position. | 73 | 8 | 7 | 8 |
| 8 | Your AI agent has full autonomy over which task to ask you to do. | 65 | 8 | 8 | 7 |
| 9 | Your AI agent has an impressive runway for something that never leaves the demo. | 80 | 7 | 7 | 8 |
| 10 | Your AI agent is a subscription box of tasks it needs you to do. | 64 | 8 | 7 | 8 |
| 11 | Your autonomous AI agent turns doing it yourself into a leadership opportunity. | 79 | 7 | 7 | 7 |
| 12 | Your autonomous AI agent is a vending machine that asks you to shake it for $10,000 a month. | 92 | 7 | 8 | 8 |

**Candidate 1 won** because the swarm becomes a familiar image of activity without progress, and “bills by the dot” delivers the punchline in five words. Each dot stands in for another billable agent, tying the image directly to the hype around paid swarms. It lands in one sentence, needs no extra setup, and keeps the joke playful without targeting a real person or company.

The angle deliberately avoids the three stock bits the judge is told to discount — hallucinating, apologising, and job-stealing chatbots — and instead roasts the business model of the hype itself: a swarm that charges you for the privilege of watching it think.

## Verification

Executed twice from this directory with separate local output directories:

```sh
MAKEFUN_OUTPUT_DIR=./verification-run-1 python3 main.py
MAKEFUN_OUTPUT_DIR=./verification-run-2 python3 main.py
```

The outputs were verified byte-identical, valid UTF-8, exactly one sentence, and free of newline characters. All twelve candidate character counts and all scores were also checked.

```text
356840964bb465f47a06307b1fa890ca79e4004f6f15cddfeec32e76df1b135a  verification-run-1/entry.txt
356840964bb465f47a06307b1fa890ca79e4004f6f15cddfeec32e76df1b135a  verification-run-2/entry.txt
Character count: 63
UTF-8 byte count: 63
```
