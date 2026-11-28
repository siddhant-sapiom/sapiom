"""The fit model: which agent platforms need Sapiom most.

THESIS: Sapiom lets an agent spend its USERS' money at merchants the platform
doesn't own. So the best prospect is a platform whose agent already finds the
right thing for many people, then hands them a link: "go buy it yourself."

TEST:   "Where does the agent stop: at a recommendation or at a receipt?"

Why (economics, not vibes):
 1. The handoff is where the money leaks. Every extra step between "found it"
    and "bought it" loses buyers (online checkout abandonment runs ~70%), and
    with them the platform's commission. An agent that can't pay gives away
    the last, most valuable step of its own funnel.
 2. Other people's money is the hardest money to move. Spending a consumer's
    card needs consent, per-user limits and a record of what was approved.
    Storing cards puts the platform in PCI scope. Sapiom keeps the card off the
    platform and reports budgets to the card networks.
 3. The long tail has no API. An agent that shops across thousands of merchants
    can't sign a deal with each one; a card at checkout (browser or UCP) is the
    only credential every merchant accepts.
 4. One integration, many wallets. Sapiom is B2B2C: one platform brings
    thousands of end users, each with their own card and budget. The more users
    a platform has, the more Sapiom's per-user budgets are worth to it.

One JSON line per company in data/candidates_*.jsonl. Fields:
  company, domain, person, title, linkedin, segment,
  agent_does        what the agent does for the user, one line
  ends_at           "link_out"     agent recommends, user leaves to buy (the leak)
                    "assisted"     agent fills carts/forms but the user pays by hand
                    "agent_buys"   agent already completes purchases (has a payment stack)
                    "none"         agent never buys anything (skip)
  buy_plans         true if the company says publicly it wants the agent to buy/book
  whose_money       "consumer" | "business"
  merchants         "long_tail" | "mixed" | "single"   (how many different sellers)
  users             "consumer_scale" | "prosumer" | "enterprise"
  stage             "pre-seed" | "seed" | "series-a" | "series-b" | "later"
  in_house_payments "no" | "unknown" | "yes"
  signals           list of: "hiring_payments", "community_pain", "launch_recent", "yc_recent"
  warm_path         text or "" (only if real and sourced)
  why_now           one line with the evidence
  first_note        <= 25 words
  sources           URLs proving the person AND where the agent stops
"""

W = {
    "ends_at": {"link_out": 30, "assisted": 26, "agent_buys": 12},
    "buy_plans": 5,
    "whose_money": {"consumer": 15, "business": 6},
    "merchants": {"long_tail": 15, "mixed": 8, "single": 0},
    "users": {"consumer_scale": 10, "prosumer": 7, "enterprise": 3},
    "stage": {"pre-seed": 8, "seed": 10, "series-a": 10, "series-b": 6, "later": 0},
    "in_house_payments": {"no": 5, "unknown": 3, "yes": 0},
    "signals": {"hiring_payments": 10, "community_pain": 8, "launch_recent": 6, "yc_recent": 5},
}
SIGNAL_CAP = 10
WARM = 5   # capped at 100


def score(c):
    s = W["ends_at"].get(c.get("ends_at"), 0)
    s += W["buy_plans"] if c.get("buy_plans") else 0
    s += W["whose_money"].get(c.get("whose_money"), 0)
    s += W["merchants"].get(c.get("merchants"), 8)
    s += W["users"].get(c.get("users"), 3)
    s += W["stage"].get(c.get("stage"), 0)
    s += W["in_house_payments"].get(c.get("in_house_payments", "unknown"), 3)
    s += min(SIGNAL_CAP, max([W["signals"].get(x, 0) for x in c.get("signals", [])] or [0]))
    s += WARM if is_warm(c.get("warm_path", "")) else 0
    return min(100, s)


def is_warm(text):
    t = (text or "").strip().lower()
    return bool(t) and not t.startswith("yc")


def tier(p):
    return "A" if p >= 75 else "B" if p >= 60 else "C"


def disqualify(c, excl):
    n = c.get("company", "").lower()
    for g, names in excl.items():
        if g.startswith("_"):
            continue
        if any(x.lower() == n for x in names):
            return f"excluded: {g}"
    if c.get("ends_at") in (None, "none"):
        return "agent never buys anything"
    if c.get("stage") == "later":
        return "too late-stage (builds payments in-house)"
    if not c.get("sources"):
        return "no source"
    if not c.get("person"):
        return "no named decision-maker"
    return ""
