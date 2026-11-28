# sapiom-prospects

Which AI agent platforms need [Sapiom](https://www.sapiom.ai) most? A small, rerunnable prospect model built for my open application to Sapiom (Siddhant Tiwary, [siddhanttiwary.com](https://siddhanttiwary.com)).

## The idea first

**The best agents stop one click short of the sale.** Sapiom lets an agent spend its *users'* money at merchants the platform doesn't own. So the best prospect is a platform whose agent already finds the right thing for lots of people, then hands them a link: "go buy it yourself."

**The test:** where does the agent stop, at a recommendation or at a receipt?

Why that test works:
1. **The handoff is where the money leaks.** Every step between "found it" and "bought it" loses buyers (online checkout abandonment runs around 70%), and the platform's commission goes with them.
2. **Other people's money is the hardest money to move.** Spending a consumer's card needs consent, per-user limits and a record of approval; storing cards drags a startup into PCI scope. Sapiom keeps the card off the platform.
3. **The long tail has no API.** An agent shopping across thousands of stores can't sign a deal with each one. A card at checkout (browser or UCP) is the credential every merchant takes.
4. **One integration, many wallets.** Sapiom is B2B2C: one platform brings thousands of users, each with their own card and budget.

## The model (out of 100, `prospects/model.py`)

| Factor | Points |
|---|---|
| Where the agent stops: links out 30, user pays by hand 26, already buys 12 | 30 |
| Spends the end user's own money (vs a business's) | 15 |
| Long tail of merchants | 15 |
| Consumer-scale user base | 10 |
| Seed to Series A (Series B gets 6) | 10 |
| Why now: hiring payments, users asking it to buy, recent launch (best one) | 10 |
| Says publicly it wants the agent to buy | 5 |
| No in-house payments team | 5 |
| Warm path (shared investor with Sapiom) | 5 |

Capped at 100. A = 75+, B = 60-74. Excluded (`data/exclusions.json`): Sapiom's partners and backers, agent-payment competitors, late-stage companies, and one startup that shut down (Ollie, Nov 2026).

## Results (2026-11-28)

31 platforms checked by hand, 1 dropped, 30 ranked, 17 tier A. Top 20:

| # | Company | Person | Segment | Where the agent stops | Fit |
|---|---|---|---|---|---|
| 1 | Alta | Jenny Wang (Founder & CEO) | shopping | Links out | A 100 |
| 2 | Phia | Sophia Kianni (Co-founder (title beyond co-founder not verified; Phoebe Gates is the other co-founder)) | shopping | Links out | A 91 |
| 3 | Onton | Zach Hudson (Co-founder & CEO) | shopping | Links out | A 91 |
| 4 | Hint | Yih-Han Ma (Co-founder & CEO) | home-services | Links out | A 91 |
| 5 | Doji | Dorian Dargan (Co-founder & CEO) | shopping | Links out | A 90 |
| 6 | Zest | Mario Gomez-Hall (Founder & CEO) | food-grocery | User pays by hand | A 88 |
| 7 | Trepo | Matt Taylor (Founder & CEO) | food-grocery | Links out | A 87 |
| 8 | Karma | Jonathan Friedman (Co-founder & CEO (as of 2021; current title not re-verified)) | shopping | Links out | A 85 |
| 9 | Orbits | Nomaan Ahmed (Co-founder & CEO) | home-services | User pays by hand | A 85 |
| 10 | Vêtir | Kate Davidson Hudson (Founder & CEO) | shopping | Links out | A 82 |
| 11 | GyftPro | Markus Gold (Founder & CEO) | gifting | Links out | A 82 |
| 12 | Stardrift | Leila Clark (Founder/CTO) | travel | Links out | A 81 |
| 13 | Duckbill | Meghan Joyce (Founder & CEO) | personal-assistant | User pays by hand | A 79 |
| 14 | Beni | Sarah Pinner (Co-founder & CEO) | shopping | Links out | A 78 |
| 15 | Roomstory.ai | Ekatva Jain (Co-founder & CEO) | shopping | Links out | A 76 |
| 16 | Wanderboat | You Wu (Founder & CEO) | travel | Links out | A 76 |
| 17 | Eden Labs | Matt Brown (CEO) | personal-assistant | Buys already | A 76 |
| 18 | Pally | Haz Hubble (Founder/CEO) | personal-assistant | Buys already | B 73 |
| 19 | Tab | Ammar Amdani (Co-founder) | personal-assistant | Buys already | B 73 |
| 20 | Wajo | Shivani Poddar (Founder) | personal-assistant | Buys already | B 73 |

Full list with first notes and sources: [`out/ranked.csv`](out/ranked.csv). Two-page summary: [`out/Sapiom_First30Days.pdf`](out/Sapiom_First30Days.pdf).

**Honest caveats:** "where the agent stops" comes from each product's site, app listing, demo or press, and a few are inferred (noted in `why_now`). Judgment calls live in `data/overrides.json`. LinkedIn URLs are only filled where found. Nothing has been sent to anyone.

## Pipeline

```
RESEARCH-BRIEF.md          what each research pass verifies, field by field
data/candidates_*.jsonl    one verified row per platform, with sources
data/overrides.json        hand-set judgment calls
python3 -m prospects.build         -> out/ranked.csv, out/Sapiom_First30Days.pdf
python3 -m prospects.jobs <slug>   hiring check (Ashby/Greenhouse/Lever)
```
