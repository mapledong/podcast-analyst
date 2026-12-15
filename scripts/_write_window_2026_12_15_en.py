#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ILTB 503–505, Acquired LEGO, Founders 441."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scripts._window_lib import dump, en_std, validate_file  # noqa: E402

ILTB = "https://podcasts.apple.com/podcast/invest-like-the-best-with-patrick-o-shaughnessy/id1154105909"
ACQ = "https://podcasts.apple.com/podcast/id1050462261"
FND = "https://podcasts.apple.com/podcast/founders/id1141877104"


def save(eid, podcast, host, meta, kws, concl, bg, facts, mental, insights, invest, quotes, chrono, source="youtube-auto"):
    en = en_std(eid, podcast, host, meta, 3, kws, concl, bg, facts, mental, insights, invest, quotes, chrono,
                f"| v4.10 window {eid}", source)
    dump(ROOT / f"data/approved/{eid}.json", en)
    validate_file(ROOT / f"data/approved/{eid}.json")


def ep503():
    meta = {
        "episode_number": 503,
        "title": "Michael Dell — Tailwinds, the EMC Deal, and an Early AI S-Curve",
        "guest": "Michael Dell",
        "guest_role": "Founder and CEO, Dell Technologies",
        "date": "2026-12-03",
        "duration_minutes": 106,
        "youtube_url": "https://www.youtube.com/watch?v=eRiXHKfFoM8",
        "links": {"youtube": "https://www.youtube.com/watch?v=eRiXHKfFoM8", "apple_podcasts": ILTB},
    }
    concl = (
        "Michael Dell treats this AI wave as larger than the internet, because computing "
        "is turning into intelligence. The firm he started with $1,000 is heading for about "
        "$200 billion of sales this year. Server and networking revenue has grown more than "
        "100 percent for three or four quarters, and the backlog is still rising. Going "
        "private in 2013 let the company invest through "
        "volatile quarters and pay most of the debt down within 18 months. The 2014 EMC "
        "purchase, about $75 billion, needed only $4 billion of equity because EMC held 80 "
        "percent of VMware."
    )
    bg = (
        "EP503, Dec 3, about 106 minutes. Patrick O'Shaughnessy with Michael Dell, who "
        "started the company about 40 years ago with $1,000 and no venture capital. They "
        "compare the 1990s direct model with this cycle. Whisper is not involved. Auto "
        "English captions. A Vanta read in the middle is a sponsor, not the thesis. Dell "
        "also walks through the gift he and Susan made to Invest America accounts after "
        "the July 2025 law."
    )
    facts = [
        (
            "The operating print is an early enterprise curve, not a finished one. More than "
            "five billion people are online, which is why he ranks this leap above the "
            "internet. Sales this year are about $200 billion, against $6 million in the "
            "mid-1980s. Server and networking revenue has grown more than 100 percent for "
            "the last three or four quarters, and the backlog keeps getting larger. He has "
            "counted six, seven, or eight scares since ChatGPT. This one is serious. Every "
            "wave he has seen in 42 years mixes skepticism, excess, and opportunity. Not "
            "every project will work. Inside the Fortune 200, 500, and 2000, and in smaller "
            "firms, use is still early and the technology does work. In early November 2022, "
            "at the supercomputing conference, Dell showed an eight-way AI server and did "
            "not expect many orders. ChatGPT arrived weeks later. Customers they lost often "
            "came back because the winner could not deliver. Credit providers will finance "
            "AI infrastructure only up to a limit inside a portfolio. People also dislike "
            "data centers. Those are the two risks he names first."
        ),
        (
            "The EMC deal is the audacity case. After the 2013 go-private, the public-company "
            "habit of short duration had blocked long investments. Once private, results "
            "were volatile quarter to quarter, mostly up, and within 18 months most of the "
            "debt was gone and net debt was almost zero. In 2014 Egon called and said they "
            "should buy EMC, then about $75 billion. Dell first thought the idea was "
            "bananas. EMC held an 80 percent economic interest in VMware, which was public, "
            "so that stock could carry a large debt load at a low point for rates. Equity "
            "in was only $4 billion. Dell put in a couple of billion from MSD. Servers and "
            "storage were the same ingredients, and an earlier alliance already put Dell "
            "servers inside EMC systems, so the cost case did not need heroic assumptions. "
            "He walked it through with Susan for a couple of days and changed his mind."
        ),
        (
            "Cash and the gift come from the same habit. With $1,000 at the start, a card "
            "could be charged when the box shipped and suppliers paid in five or ten days, "
            "later net 30. Bigger customers wanted net 30 too. Growth above 100 percent "
            "still needed cash in the business. Sole-source suppliers spend $10, $20, or "
            "$30 billion of capex at a time and want a buyer who is still there in three "
            "and five years, including when the market is down. He and Susan began with "
            "anonymous gifts, then saw that a named gift pulled other donors in. The "
            "foundation, set up in the late 1990s, focused on children in urban poverty and "
            "treated grants like investments. Brad Gerstner brought Invest America in 2021. "
            "The act passed in mid-2025. Their gift is more than $6 billion. The design is "
            "$250, for the 250th birthday, to 25 million of the 70 million children in "
            "America, not to every child."
        ),
    ]
    mental = {
        "name": "Early S-curve × $4 billion of equity × cash before growth",
        "components": (
            "Mark the wave by what Fortune 2000 buyers are actually installing, not by the "
            "mood on Wall Street. More than 100 percent growth in servers and networking "
            "for three or four quarters, plus a rising backlog, is the evidence he trusts. "
            "Excesses are real and some projects fail. A private period can reset duration: "
            "18 months took net debt near zero after the go-private. A deal that looks too "
            "big can be a small equity check if a liquid stake, here 80 percent of VMware, "
            "carries the debt. Suppliers spending $10 to $30 billion at a time stay with "
            "the buyer who is not seasonal. The same cash discipline that started with "
            "$1,000 is why a $6 billion gift can be sized as $250 times 25 million children."
        ),
        "application": (
            "DELL is the operating bet: about $200 billion of sales and an early enterprise "
            "AI curve, with credit limits and local opposition as the constraints. "
            "Private:EMC and Private:VMware are the 2014 structure, not live tickers. The "
            "gift is philanthropy, not a security."
        ),
    }
    insights = [
        {"view": "The enterprise is early, and the scare is real.", "question": "What is Dell watching in this drawdown?",
         "answer": "Server and networking revenue is up more than 100 percent for three or four quarters and the backlog is larger. He has seen six to eight scares since ChatGPT. This one is serious, and some projects will fail. Use inside large and small firms is still early."},
        {"view": "Four billion of equity bought a seventy-five billion company.", "question": "Why did EMC stop looking impossible?",
         "answer": "EMC owned 80 percent of public VMware, so that stock supported the debt at low rates. Equity in was $4 billion, with a couple of billion from MSD. Servers and storage already shared parts."},
        {"view": "The gift is sized, not symbolic.", "question": "What did the Dells actually fund?",
         "answer": "More than $6 billion. $250, for the 250th birthday, to 25 million of 70 million children. Named gifts, he learned, pull other donors in."},
    ]
    invest = [
        {"ticker": "DELL", "company": "Dell Technologies", "direction": "Long", "confidence": "Medium",
         "thesis": "About $200 billion of sales and servers up more than 100 percent, still early in enterprises — medium",
         "rationale": "Backlog is rising. He separates a working enterprise curve from excesses that will fail. Credit capacity and local opposition to data centers are the constraints he names."},
        {"ticker": "Private:EMC", "company": "EMC", "direction": "Long", "confidence": "Low",
         "thesis": "The 2014 deal that needed $4 billion of equity against a $75 billion price — low",
         "rationale": "Historical. An 80 percent stake in VMware carried the debt. Not a security you can buy now."},
        {"ticker": "Private:VMware", "company": "VMware", "direction": "Long", "confidence": "Low",
         "thesis": "The public stake that made the EMC debt possible — low",
         "rationale": "Used in 2014 as collateral and as a business Dell already understood. Not a current listing."},
    ]
    quotes = [
        "growth in our server and networking business of more than 100% for the last three or four quarters",
        "we only had to put up $4 billion in equity",
        "If you only have $1,000, you have to spend each dollar very carefully",
    ]
    chrono = {"subject": "Michael Dell · servers · EMC · Invest America", "events": [
        {"date": "1984", "event": "Starts the company with $1,000"},
        {"date": "1980s", "event": "About $6 million of sales in the mid-1980s; servers in the late 1980s"},
        {"date": "2013", "event": "Go-private closes; most debt paid down within 18 months"},
        {"date": "2014", "event": "Agrees to buy EMC, about $75 billion, with $4 billion of equity"},
        {"date": "2021", "event": "Hears the Invest America idea from Brad Gerstner"},
        {"date": "2022-11", "event": "Shows an eight-way AI server; ChatGPT follows within weeks"},
        {"date": "2025-07", "event": "Invest America Act is law; Dell gift exceeds $6 billion"},
        {"date": "2026-12-03", "event": "EP503 publishes"},
    ]}
    save("ep503", "Invest Like the Best", "Patrick O'Shaughnessy", meta,
         ["DELL", "Private:EMC", "Private:VMware"], concl, bg, facts, mental, insights, invest, quotes, chrono)


def ep504():
    meta = {
        "episode_number": 504,
        "title": "Ben and Asher Spector — Flapping Airplanes and Data Efficiency",
        "guest": "Ben Spector and Asher Spector",
        "guest_role": "Flapping Airplanes",
        "date": "2026-12-10",
        "duration_minutes": 94,
        "youtube_url": "https://www.youtube.com/watch?v=IMz8Y8AfAt8",
        "links": {"youtube": "https://www.youtube.com/watch?v=IMz8Y8AfAt8", "apple_podcasts": ILTB},
    }
    concl = (
        "Flapping Airplanes is a 23-person lab that owns the stack aside from the chips. "
        "The bet is data efficiency, not a race to "
        "assemble the most GPUs. A modern pre-train already uses about as many flops as a "
        "human lifetime at 10 petaflops, so they do not expect a thousand-fold compute win. "
        "Labs train on something like 100 trillion to a quadrillion tokens. A person sees "
        "about 1 to 10 billion tokens of language, and a model trained on that much of the "
        "best text is, in their test, about as useful as a rock."
    )
    bg = (
        "EP504, Dec 10, about 94 minutes. Patrick with Ben and Asher Spector of Flapping "
        "Airplanes. Auto English captions. The YouTube title is about wasted GPU cycles. "
        "The lab name is easy to mishear as Flappy. They also describe Prod, a student "
        "accelerator where they watched cohorts form, hire, and raise, and say their own "
        "fundraise went well. No round size is stated."
    )
    facts = [
        (
            "The industry path they reject is sameness. On the order of 10 frontier labs, "
            "about six or seven American and three or four Chinese, train the same "
            "architectures at similar scale, often on the same data, for the same customers. "
            "Asher says Kimi appeared to buy Anthropic data outright. The public story then "
            "becomes who owns the most GPUs. They still want GPUs. Compute, data, and scale "
            "matter. The opening they want is that this is not the end of research history, "
            "the way Google once made a new search engine look pointless. Many people at the "
            "company have never trained a large model, so they treat lab mythology as false "
            "and start from first principles. He calls that the atheist approach. Evals are "
            "getting better and models do generalize, but a frontier-math score moving from "
            "50 percent to 80 to 99 does not describe human usefulness. The median human "
            "score on that test is 0 percent."
        ),
        (
            "The flop budget of a brain is why compute is not their wedge. About 100 billion "
            "neurons, and the number he uses is about 300 trillion synapses in an adult. A "
            "three-year-old peaks near a quadrillion synapses, then prunes. An average "
            "synapse fires about four times a second, so about one quadrillion fires a "
            "second. He prices a fire at about 10 flops, a multiply-add, not millions of "
            "flops of chemistry and not less than one. That is about 10 petaflops. Times "
            "about a billion seconds of adulthood, about 30 years, you get about 10 to the "
            "25th flops, which he says matches a solid modern pre-train. He does not see "
            "evidence for being a thousand times, or a hundred thousand times, more "
            "flop-efficient than that brain. Data is the stark gap."
        ),
        (
            "Language, not vision or evolution, is the comparison he defends. Labs are "
            "internally around 100 trillion to a quadrillion tokens, and post-training adds "
            "another factor of a few. A person at 1 to 10 tokens a second, and most people "
            "read slower than 10, lands around 1 to 10 billion tokens from childhood to "
            "adulthood. Train on 1 to 10 billion tokens of the best text available and the "
            "model is roughly as dumb as a rock. People born blind are not less intelligent, "
            "so he does not treat vision as the missing data. Evolution-as-pretrain fails an "
            "information bottleneck: the genome is about 3.2 billion base pairs, about 800 "
            "megabytes, maybe 400 compressed. Humans and cats share about 92 percent, so the "
            "delta is tens of megabytes, much of it body plan. DNA looks like tens of "
            "megabytes of source code, not a full pre-train. The efficiency gap he will "
            "chase is thousands of times, and he thinks tens of thousands."
        ),
    ]
    mental = {
        "name": "Same data × brain flops × a language budget",
        "components": (
            "If ten labs share architectures, data, and customers, the residual contest is "
            "who buys the most GPUs. That contest is the one Flapping Airplanes refuses to "
            "treat as the whole game. A lifetime of brain activity at about 10 petaflops "
            "already looks like a modern pre-train, so a huge compute-efficiency claim "
            "needs new evidence. The data claim does not. A quadrillion tokens versus 1 to "
            "10 billion tokens of language, and a rock-dumb model at the human dose, is the "
            "gap. Blindness and the cat genome are the controls: intelligence tracks "
            "language, and DNA cannot store a pre-train. First principles beat inherited "
            "training folklore when the team has not already trained a giant model."
        ),
        "application": (
            "Private:Flapping Airplanes is the data-efficiency bet, 23 people, stack owned "
            "except the chips. NVDA is still the chip they want more of, not the thing they "
            "think decides the winner. Private:Anthropic is the data set he says a Chinese "
            "lab bought, which is his evidence that everyone is training on the same text."
        ),
    }
    insights = [
        {"view": "Ten labs on one data set is not a research program.", "question": "Why are frontier models so alike?",
         "answer": "About six or seven US labs and three or four Chinese labs train similar architectures at similar scale on overlapping data for the same customers. He thinks Kimi bought Anthropic data. The leftover story is who has the most GPUs."},
        {"view": "Compute is already in the human ballpark. Data is not.", "question": "Where is the thousand-fold gap?",
         "answer": "About 10 petaflops times a billion seconds is about 10 to the 25th flops, near a modern pre-train. Labs use 100 trillion to a quadrillion tokens. A person sees about 1 to 10 billion tokens of language."},
        {"view": "A human dose of the best text still fails.", "question": "What happens if you train small on purpose?",
         "answer": "One to 10 billion tokens of the highest-quality text produces a model he calls roughly as dumb as a rock. That is why he wants a different algorithm, not only more GPUs."},
    ]
    invest = [
        {"ticker": "Private:Flapping Airplanes", "company": "Flapping Airplanes", "direction": "Long", "confidence": "Low",
         "thesis": "A 23-person lab betting the gap is data efficiency, not more GPUs — low",
         "rationale": "They own land, the data center, and the software stack aside from chips. No round size is on the tape. The fundraise is described as having gone well."},
        {"ticker": "NVDA", "company": "Nvidia", "direction": "Long", "confidence": "Low",
         "thesis": "Still the chips they want, while refusing the most-GPUs-wins story — low",
         "rationale": "Compute still matters. It is not, on their numbers, where a thousand-fold improvement over a brain is available."},
        {"ticker": "Private:Anthropic", "company": "Anthropic", "direction": "Long", "confidence": "Low",
         "thesis": "The data set he says a peer lab simply bought — low",
         "rationale": "Used as evidence that frontier training sets have converged, not as a new price target."},
    ]
    quotes = [
        "we are the most vertically integrated company in the world for capital",
        "median human score at frontier math is 0%",
        "the model is roughly as dumb as a rock",
    ]
    chrono = {"subject": "Spector · Flapping Airplanes · data efficiency", "events": [
        {"date": "2020s", "event": "Ben and Asher work together; Asher had started Modal"},
        {"date": "2025", "event": "First-principles training work they say has gone well for about a year"},
        {"date": "2026", "event": "Lab is about 23 people and has raised, size undisclosed"},
        {"date": "2026-12-10", "event": "EP504 publishes"},
        {"date": "2026-12-10", "event": "Patrick records the brain-flop and token comparison"},
    ]}
    # chronology needs 5 events
    chrono["events"].insert(0, {"date": "2010s", "event": "Student accelerator Prod gives them repeated looks at founding, hiring, and raising"})
    save("ep504", "Invest Like the Best", "Patrick O'Shaughnessy", meta,
         ["Private:Flapping Airplanes", "NVDA", "Private:Anthropic"], concl, bg, facts, mental, insights, invest, quotes, chrono)


def ep505():
    meta = {
        "episode_number": 505,
        "title": "Todd Combs — Buffett, Anthropic, and JPMorgan Strategic Capital",
        "guest": "Todd Combs",
        "guest_role": "Strategic investment group, JPMorgan",
        "date": "2026-12-15",
        "duration_minutes": 121,
        "youtube_url": "https://www.youtube.com/watch?v=YYp8i_GjTSA",
        "links": {"youtube": "https://www.youtube.com/watch?v=YYp8i_GjTSA", "apple_podcasts": ILTB},
    }
    concl = (
        "Todd Combs says the Berkshire review was at least 95 percent qualitative. In 2012 "
        "he could underwrite about seven in ten five-year pictures. Later it was about one "
        "in ten. A lunch screen near 15 times earnings produced Apple. At JPMorgan an "
        "initial $10 billion sits inside a $1.5 trillion, 10-year plan. About $5 to $6 "
        "billion is already in 10 or 12 late private names. His first check was Anthropic "
        "at a $350 billion round, more certain to him than the $30 or $60 billion rounds."
    )
    bg = (
        "EP505, Dec 15, about 121 minutes. Patrick with Todd Combs, long Buffett deputy and "
        "now at JPMorgan. The booking sat on the calendar for about a year, so the timing "
        "next to Buffett news is accidental. Auto English captions. Vanta and Ridgeline "
        "reads are sponsors. Five areas he names: frontier technology, defense, "
        "reindustrialization, energy, and the biopharma supply chain."
    )
    facts = [
        (
            "The Berkshire method was a conversation, not a model. After two deals in 2012 "
            "surprised the office, Buffett sent him to Jamie, Lloyd, and Morgan Stanley so "
            "Berkshire would see every deal, about 200 to 250 a year. Very few closed. "
            "Review was at least 95 percent qualitative. A "
            "shorthand scored business quality, management, and valuation from one to ten. "
            "The question was what the business looks like in five years, because a mature "
            "moat is usually eroding. In 2012 he could underwrite maybe seven in ten of "
            "those pictures. Later in the decade, still before COVID, he would be fortunate "
            "to underwrite one in ten. Before lunch, Buffett would "
            "take the S&P 500, look for about 15 times earnings or less, a better than 50 "
            "percent chance of compounding earnings at least 7 percent for five years, and "
            "about a 95 percent chance of higher earnings in five years. Apple, General "
            "Dynamics, and Walmart fell out of that list. Buffett filed Apple as a brand, "
            "not as a tech company. Change is the enemy of the incumbent."
        ),
        (
            "Size ended the public-equity job. He told Warren and Charlie he would stay "
            "while they were there. Size is the enemy of alpha. A $25 to $30 billion "
            "portfolio in the most competitive public market could not keep producing it. "
            "He took over Lou Simpson book at Geico, about $2.5 billion, and Warren doubled "
            "it within six months and doubled it again within another six or nine. The "
            "investable set went from 500 to 1,000 names to about 50 that could move "
            "Berkshire. Around 2018 Buffett asked what edge anyone had on large household "
            "names. Inside Geico he ran four or five startups with teams of no more than 19 "
            "people, each from zero to more than $1 billion of revenue in 6 to 12 months. "
            "A billion-dollar private stake still would not have moved Berkshire. He has "
            "owned Visa and Mastercard since the IPOs. Most firms lack pricing power. Most "
            "CEOs think they have it."
        ),
        (
            "The JPMorgan book is late, private, and on the balance sheet. Jamie announced a "
            "one-and-a-half-trillion-dollar, 10-year strategic resiliency initiative. Combs "
            "has an initial $10 billion of JPMorgan capital, no fund, no LPs, and a veto "
            "from Jamie. He can hold forever. Impact is required and so is an economic "
            "return. A bit less return is acceptable. Everything so far is private. About "
            "$5 to $6 billion is in 10 or 12 investments, late stage, not 300 seed names. "
            "His first "
            "investment in the seat was Anthropic at the $350 billion round. The earlier "
            "$30 billion and $60 billion rounds were still a coin flip, with OpenAI ahead. "
            "At 350 he put the odds those few things happen at 95 percent or better, the "
            "way Apple or Amazon at a $200 or $250 billion market cap could be underwritten "
            "to a trillion. Time could be three, five, or seven years. Anchoring on the old "
            "price is the error. A higher price was not a more expensive bet."
        ),
    ]
    mental = {
        "name": "Five-year moat × size kills alpha × price is not the probability",
        "components": (
            "Score the business, the manager, and the price, then ask what is left in five "
            "years. A screen near 15 times earnings, with a coin-flip-or-better chance of 7 "
            "percent growth and a 95 percent chance earnings are higher, is how Apple showed "
            "up. That underwriting got harder: seven in ten pictures in 2012, one in ten "
            "later. A $25 to $30 billion public book shrinks the set to about 50 names. "
            "Small teams inside Geico could still go from zero to more than $1 billion of "
            "revenue in a year. On the new book, a $350 billion Anthropic round can be the "
            "higher-probability bet versus $30 or $60 billion, if the remaining hurdles are "
            "the ones you already believe. Do not anchor on the earlier mark."
        ),
        "application": (
            "Private:Anthropic is the first JPMorgan check he describes, at the $350 billion "
            "round. JPM is the balance sheet: $10 billion initial, $5 to $6 billion already "
            "out across 10 or 12 names. BRK.B is the method, not a new position. AAPL is the "
            "brand that cleared the lunch screen, not a fresh buy case on this tape."
        ),
    }
    insights = [
        {"view": "The five-year picture got much harder.", "question": "What changed in the Berkshire screen?",
         "answer": "In 2012 he could sketch about seven in ten businesses five years out. Before COVID that was closer to one in ten. The lunch list was about 15 times earnings, 7 percent growth with a 50 percent chance, and a 95 percent chance of higher earnings. Apple, General Dynamics, and Walmart were on it."},
        {"view": "A bigger book sees fewer names.", "question": "Why leave the Berkshire equity seat?",
         "answer": "Size is the enemy of alpha. $25 to $30 billion, down from a universe of 500 to 1,000 names to about 50. A billion-dollar private stake still would not move Berkshire."},
        {"view": "A higher round can be the safer one.", "question": "Why was Anthropic at $350 billion his first check?",
         "answer": "The $30 and $60 billion rounds were closer to a coin flip. At $350 billion he put the odds near 95 percent, the same shape as underwriting Apple or Amazon from about $200 billion toward a trillion. Anchoring on the old price is the mistake."},
    ]
    invest = [
        {"ticker": "Private:Anthropic", "company": "Anthropic", "direction": "Long", "confidence": "Medium",
         "thesis": "First JPMorgan check, at the $350 billion round, higher odds than at $30 or $60 billion — medium",
         "rationale": "He may be slightly off on the earlier round sizes. The point he stands on is probability times asymmetry, not the sticker."},
        {"ticker": "JPM", "company": "JPMorgan", "direction": "Long", "confidence": "Low",
         "thesis": "$10 billion of balance-sheet capital inside a $1.5 trillion, 10-year plan — low",
         "rationale": "About $5 to $6 billion is already in 10 or 12 late private companies. No LPs. Jamie holds a veto. Returns can be a bit lower if the project is real."},
        {"ticker": "AAPL", "company": "Apple", "direction": "Long", "confidence": "Low",
         "thesis": "The brand that cleared a 15-times lunch screen, not a 2026 price target — low",
         "rationale": "Buffett did not underwrite it as a technology company. It sat with General Dynamics and Walmart on a list that, he says, mostly worked."},
    ]
    quotes = [
        "It was 95 plus percent qualitative",
        "size is the enemy of alpha",
        "a higher price doesn't mean more expensive",
    ]
    chrono = {"subject": "Todd Combs · Berkshire method · JPMorgan book", "events": [
        {"date": "2012", "event": "Buffett asks him to see every deal after two surprises"},
        {"date": "2012", "event": "Can underwrite about seven in ten five-year pictures"},
        {"date": "2018", "event": "Investable public set for Berkshire is down to about 50 names"},
        {"date": "2019", "event": "Five-year underwriting closer to one in ten, still pre-COVID"},
        {"date": "2025", "event": "JPMorgan resiliency plan: $1.5 trillion over 10 years, $10 billion initial"},
        {"date": "2026", "event": "About $5 to $6 billion in 10 or 12 late private investments"},
        {"date": "2026-12-15", "event": "EP505 publishes"},
    ]}
    save("ep505", "Invest Like the Best", "Patrick O'Shaughnessy", meta,
         ["Private:Anthropic", "JPM", "AAPL"], concl, bg, facts, mental, insights, invest, quotes, chrono)


def fnd441():
    meta = {
        "episode_number": 441,
        "title": "The Mind of Warren Buffett",
        "guest": "Warren Buffett, in his own words via David Senra",
        "guest_role": "Compilation from letters and prior episodes",
        "date": "2026-12-10",
        "duration_minutes": 46,
        "youtube_url": "https://www.youtube.com/watch?v=DgozY2GqWGo",
        "links": {"youtube": "https://www.youtube.com/watch?v=DgozY2GqWGo", "apple_podcasts": FND},
    }
    concl = (
        "David Senra stopped a different episode when he heard Warren Buffett had died, and "
        "cut this one from about 13 earlier shows plus the letters. A moat is a verb. "
        "Geico wins on a cost structure rivals cannot match. See's wins on meaning. "
        "Neither maintains itself. There is no master plan. When it rains gold, use a "
        "bucket. In the 25 days after Lehman, that stance put $15.6 billion to work."
    )
    bg = (
        "Founders 441, Dec 10, about 46 minutes. Senra is between this cut and a longer "
        "future episode that will walk every shareholder letter. Auto English captions. "
        "The Napoleon book he has covered twice is the model: the subject in his own words. "
        "No sponsor is the thesis. The death is the reason he gives for making the episode now."
    )
    facts = [
        (
            "A moat is daily work. Every day, in countless ways, each business grows weaker "
            "or stronger over 10 or 20 years. Delighting customers, cutting unnecessary cost, and improving the "
            "product adds strength. Indifference and bloat make it wither. The daily effect "
            "is too small to see. The cumulative effect is the franchise you want in a "
            "decade or two. When short-term profit and that work conflict, the moat wins. "
            "Managers produce extraordinary results by ordinary acts done very well: protect "
            "the franchise, control cost, extend products from existing strengths, and do "
            "not get diverted. If the people running it cannot say what they did this year "
            "to widen the moat, today profit may be a lagging indicator. Geico tries to be "
            "cheaper through a cost structure rivals cannot copy. See's can charge more "
            "because the candy means something a substitute does not. In both cases the moat "
            "does not maintain itself."
        ),
        (
            "Opportunity cost replaces a strategic plan. The advantage he names is the "
            "absence of a plan, so there is no ordained direction and no staff studying "
            "promoter ideas. Something sensible shows up and they act. Munger puts the same "
            "rule on Li Lu: once, in 95 years, he gave family money to an outsider, and he "
            "will not fund anything that is not better than doing more of that. Allocating "
            "capital is not the same as activity. The failure mode is a fine business whose "
            "product is glamorous, a consultant who sells diversification, and a decade "
            "later 150 percent of the original earnings with the core neglected. They "
            "started at 100 percent from the original business. Good ideas are rare. When "
            "it is raining gold, reach for a bucket, not a thimble. Speculation is most "
            "dangerous when it looks easiest. A fat wallet sedates judgment. The less "
            "prudence others show, the more he wants in his own affairs."
        ),
        (
            "Liquidity is the offense. Borrowed money has made people rich and poor. When "
            "leverage works it magnifies gains. It is addictive, and few step back. Any "
            "series of impressive positive numbers, multiplied by a single zero, is zero. "
            "Credit is like oxygen: unnoticed until it is gone. Having loads of liquidity "
            "lets them sleep, and in chaos they can play offense while others scramble to "
            "survive. That is what allowed $15.6 billion of investment in 25 days after the "
            "Lehman bankruptcy in 2008. Two standing orders: never stop widening the moat, "
            "and never forget that your brain will deceive you. Managers misfire when they "
            "start with the answer they want and work backward. A great business needs an "
            "enduring moat around high returns on capital. The test is whether, with ample "
            "capital and skilled people, you would want to compete with it. In a commodity, "
            "low cost is the whole game, and you cannot be much smarter than your dumbest "
            "competitor. The record is mostly which boat you boarded."
        ),
    ]
    mental = {
        "name": "Moat as a verb × bucket not thimble × no zero",
        "components": (
            "Ask what widened the moat this year. If nobody can answer, the current profit "
            "may be yesterday. Geico and See's are two different verbs, cost and meaning, "
            "and both decay if ignored. Compare every use of cash with the best thing you "
            "already know how to do more of. A consultant-led buying spree took one firm "
            "from 100 percent of earnings in the core to 150 percent with the core ignored. "
            "Rare odds deserve size. Leverage can delete the whole series. $15.6 billion in "
            "25 days of 2008 is what unused cash is for. Do not start with the answer and "
            "hunt for a reason."
        ),
        "application": (
            "BRK.B is the company that could write the $15.6 billion check because it was "
            "not levered into the panic. Private:GEICO is the cost moat. Private:See's "
            "Candies is the meaning moat. Neither is a separate listing. The action is the "
            "daily widening, not a new ticker from this episode."
        ),
    }
    insights = [
        {"view": "Today profit can be a lagging indicator.", "question": "What is a moat if you treat it as a verb?",
         "answer": "Delight, cost, and product, every day, in steps you cannot see. Geico wins on a cost structure. See's wins on meaning. If managers cannot name this year work, the earnings may already be old."},
        {"view": "Activity is not accomplishment.", "question": "Why refuse a strategic plan?",
         "answer": "No ordained direction, no promoter staff. Compare each idea with the best use of the same cash. One firm followed a diversification study from 100 percent of earnings in the core business to 150 percent while neglecting that business."},
        {"view": "A single zero ends the series.", "question": "What did unused cash do in 2008?",
         "answer": "$15.6 billion went out in 25 days after Lehman, while levered peers scrambled. Credit is unnoticed until it is gone. Leverage magnifies gains and then will not let go."},
    ]
    invest = [
        {"ticker": "BRK.B", "company": "Berkshire Hathaway", "direction": "Long", "confidence": "Low",
         "thesis": "The unlevered balance sheet that invested $15.6 billion in 25 days of 2008 — low",
         "rationale": "Senra is compiling letters, not issuing a price. The mechanism is liquidity plus a moat treated as daily work."},
        {"ticker": "Private:GEICO", "company": "GEICO", "direction": "Long", "confidence": "Low",
         "thesis": "A cost moat rivals cannot match, and one that does not maintain itself — low",
         "rationale": "Inside Berkshire. The lesson is the cost structure, not a stub trade."},
        {"ticker": "Private:See's Candies", "company": "See's Candies", "direction": "Long", "confidence": "Low",
         "thesis": "A meaning moat that supports a higher price, also not self-maintaining — low",
         "rationale": "The pair with GEICO. Two moats, two mechanisms, same maintenance rule."},
    ]
    quotes = [
        "widening the moat must take precedence",
        "When it's raining gold, reach for a bucket, not a thimble",
        "invest $15.6 billion in 25 days of panic",
    ]
    chrono = {"subject": "Buffett letters · moat · 2008 liquidity", "events": [
        {"date": "1958", "event": "See's-style brand moat becomes a standing Berkshire example in later letters"},
        {"date": "1990s", "event": "Letters describe moat-widening as daily and nearly invisible"},
        {"date": "2008-09", "event": "$15.6 billion invested in 25 days after Lehman"},
        {"date": "2010s", "event": "Senra records about 13 episodes that this cut draws from"},
        {"date": "2026-12", "event": "Senra hears Buffett has died and stops the episode in progress"},
        {"date": "2026-12-10", "event": "Founders 441 publishes"},
    ]}
    save("fnd-441-the-mind-of-warren-buffett", "Founders", "David Senra", meta,
         ["BRK.B", "Private:GEICO", "Private:See's Candies"], concl, bg, facts, mental, insights, invest, quotes, chrono)


def lego():
    meta = {
        "episode_number": None,
        "title": "LEGO",
        "guest": "Ben Gilbert and David Rosenthal",
        "guest_role": "Hosts, Acquired",
        "date": "2026-12-07",
        "duration_minutes": 241,
        "youtube_url": "https://www.youtube.com/watch?v=1F9aMrQKhA0",
        "links": {"youtube": "https://www.youtube.com/watch?v=1F9aMrQKhA0", "apple_podcasts": ACQ},
    }
    # episode_number may be required as int. Check other acquired files.
    concl = (
        "Acquired tells LEGO as a modular system, not a toy SKU. A brick made today fits "
        "every brick since 1958, and the company has made on the order of a trillion of "
        "them. Minifigures outnumber living humans, more than 10 billion. The family still "
        "owns it, and they mold every plastic brick themselves. From 1993 to 2003 invested "
        "capital returned less than zero. In 2003 sales fell 30 percent, the loss was about "
        "$160 million, and debt was about $800 million. Adults are now about half of revenue."
    )
    bg = (
        "Acquired fall 2026 season finale, Dec 7, about 241 minutes. Ben Gilbert and David "
        "Rosenthal. Auto English captions on the audio upload. They flag one beard-and-"
        "paternity story about Jorgen Vig Knudstorp as unchecked color from a Danish book. "
        "The financial reconstruction of 1993 to 2003 is the part they treat as researched. "
        "Family ownership runs through Kirkbi. Legoland was separated during the rescue."
    )
    facts = [
        (
            "The system is the product. LEGO is the largest toy company, and by count the "
            "largest tire maker, because the minifigure tires add up. More than 10 billion "
            "minifigures have been made, possibly 14 billion, more than the number of people "
            "alive. A brick from today clicks into a Star Wars set, an Eiffel Tower, or any "
            "house set, and into every brick since the 1958 design. Output is above 200 "
            "million bricks in 24 hours. Since 1958 that is about a trillion bricks. There "
            "were bricks before 1958. They mold 100 percent of the plastic themselves, in a "
            "way that is not the cheapest, from a village headquarters in Denmark. The "
            "family, the founder great-grandchildren, owns and controls the group. The "
            "stated purpose is children exploring creativity and mental development, not "
            "profit as the only score. Six standard bricks can make a duck in more than 915 "
            "million combinations, which is the modular claim in one object."
        ),
        (
            "The wooden shop is the origin, and the 1980s are the scale-up that hid trouble. "
            "Ole Kirk Christiansen is 24 when he settles his family in rural Denmark as a "
            "carpenter, a contemporary of Disney in time and not in place. In early 1932, "
            "in the depression, adults stop buying furniture. By fall he has renamed the "
            "shop a woodwork and toy factory. He runs a naming contest. Nobody else enters. "
            "He submits LEGO, a contraction of leg godt, play well. Years later they notice "
            "that LEGO also means I gather in Latin. He focuses on miniature everyday "
            "objects. The 1958 brick is the one that still fits. A patent follows. Through "
            "the 1980s, with Kjeld in charge, themes, and a McDonald's partnership, revenue "
            "rises fivefold and reaches about $1 billion by the end of the decade. Mattel "
            "and Hasbro are each around $2 billion. A lot of that growth is new countries "
            "opening, which looks like health and conceals a shift toward video games. The "
            "same pattern showed up, they say, when Home Depot growth was new stores."
        ),
        (
            "The rescue is a return-on-capital autopsy, then an adult customer. In early "
            "2003 Kjeld and Paul ask Jorgen Vig Knudstorp, 34, ex-McKinsey, head of "
            "strategic development, to look at a mess they do not yet size. Product "
            "profitability cannot be computed. Reporting only shows profit and loss. He "
            "rebuilds a decade of invested capital, 1993 to 2003, and finds a negative "
            "return on the whole of it. He predicts a 2003 net loss of at least $160 "
            "million. Sales that year fall 30 percent. The loss lands near $160 million. "
            "Debt is about $800 million, taken for Legoland parks and for family dividends, "
            "and there are no earnings to service it. He tells the board they are on a "
            "burning platform and may run out of cash. Jesper Ovesen, from Novo Nordisk and "
            "Danske Bank, confirms the books. Kirkbi, the family office, is the owner that "
            "remains. Legoland leaves the toy company. The later growth they emphasize is "
            "adults. By the time of the episode adults are about half of revenue, which was "
            "not true in 2016, and adults make 100 percent of purchase decisions even for "
            "children. In early 2018 Nils and Julia decide to label sets 18 plus, under "
            "Adults Welcome. The design cycle is about two years, so 2018 through 2020 is "
            "research before those products exist. A thousand-dollar set, on the order of "
            "8,000 pieces, is the profit engine of that customer."
        ),
        (
            "Clones show up when the patent clock runs out, and the brick alone is not the "
            "defense. A friend of the show puts the moat as everything "
            "around the brick: quality, manufacturing precision, brand trust, themes, "
            "characters, retail, marketing, and the money to keep investing. The brand is "
            "the base. The system is what a cheaper copy cannot rebuild. Ben and David say "
            "A cheaper brick might have worked in the first 10 or 15 years after 1958, or "
            "in the stagnant 1970s. By the 1980s a copy had to be a different company."
        ),
        (
            "Ownership stays in the family and the parks leave. Kirkbi, a name built from "
            "Kirk and the family, is the owner that remains after the rescue. Legoland, the "
            "theme-park subsidiary, exits the toy company so the debt tied to parks is not "
            "the toy P&L. The mission they repeat is children and creativity, which is why "
            "a pure profit rule never fully takes the chair. That same rule is what let "
            "dividends and park debt pile up before 2003. The repair is not a new owner. "
            "It is a 34-year-old insider who can see product-level losses, plus a CFO from "
            "Novo Nordisk and Danske Bank who confirms the hole. The $160 million loss and "
            "the $800 million of debt are the figures they stand on."
        ),
    ]
    mental = {
        "name": "One brick since 1958 × negative decade × adults as half",
        "components": (
            "A system that still clicks after sixty-plus years is harder to copy than a "
            "cheaper brick. Output above 200 million bricks a day, about a trillion since "
            "1958, and more than 10 billion minifigures, is the installed base. In-house "
            "molding is the expensive choice that keeps the click. New-country growth in "
            "the 1980s, fivefold to about $1 billion, can look like a healthy core while "
            "the customer is leaving for screens. From 1993 to 2003 the invested capital "
            "returned less than zero, and 2003 was a 30 percent sales drop, a $160 million "
            "loss, and $800 million of debt. The fix starts when someone can say which "
            "product makes money. The second fix is to sell to the person who already "
            "pays: adults, about half of revenue now, and 100 percent of the decisions. "
            "A two-year design cycle means the 2018 decision shows up around 2020."
        ),
        "application": (
            "Private:LEGO is the family-controlled system. MAT and HAS are the scale "
            "comparison from the end of the 1980s, about $2 billion each while LEGO "
            "reached about $1 billion, not a 2026 pair trade. The live question is whether "
            "the adult half, and the brick that still fits, keep the return on capital "
            "positive after a decade that did not."
        ),
    }
    insights = [
        {"view": "The brick is a platform with a trillion units.", "question": "What has been true since 1958?",
         "answer": "A new brick fits every brick since that design. More than 200 million bricks ship in a day. The cumulative count is about a trillion. Minifigures are above 10 billion and may be 14 billion. They mold all of the plastic themselves."},
        {"view": "A decade of investment can destroy value in silence.", "question": "What did 1993 to 2003 actually return?",
         "answer": "Less than zero, once capital was tied to activities instead of a company-level profit and loss. The next year sales dropped by nearly a third. Jorgen told the board the platform was on fire and cash might run out."},
        {"view": "The buyer was always an adult.", "question": "Why label sets 18 plus in 2018?",
         "answer": "Adults are about half of revenue now, unlike 2016, and they make every purchase decision, including for children. The design cycle is about two years, so Adults Welcome is a 2018 decision that ships later. Complex sets, up to about 8,000 pieces, carry the profit."},
        {"view": "A cheaper brick was a 1970s idea.", "question": "When could a clone have won?",
         "answer": "In the first 10 or 15 years after 1958, or in the stagnant 1970s. After themes and scale, the copy has to rebuild quality, retail, characters, and the system, not just the stud."},
        {"view": "The family kept the company and let the parks go.", "question": "Who owns LEGO after the rescue?",
         "answer": "Kirkbi, the family office, stays. Legoland leaves the toy company so park debt is not the brick P&L. Control is still the founder great-grandchildren."},
    ]
    invest = [
        {"ticker": "Private:LEGO", "company": "LEGO", "direction": "Long", "confidence": "Medium",
         "thesis": "Family-owned brick system, adults about half of revenue, after a decade that returned less than zero — medium",
         "rationale": "Control sits with the founder great-grandchildren through Kirkbi. In-house molding and the 1958 click are the hard-to-copy parts. Not a public stock."},
        {"ticker": "MAT", "company": "Mattel", "direction": "Long", "confidence": "Low",
         "thesis": "The toy giant LEGO was chasing at about $2 billion of revenue in the late 1980s — low",
         "rationale": "Historical scale marker next to Hasbro. Not a current recommendation from this episode."},
        {"ticker": "HAS", "company": "Hasbro", "direction": "Long", "confidence": "Low",
         "thesis": "The other late-1980s comparison, also about $2 billion while LEGO hit $1 billion — low",
         "rationale": "Same role as Mattel in the narrative. The episode does not underwrite either stock today."},
    ]
    quotes = [
        "that one brick also fits in with every other brick produced since 1958",
        "all of the capital invested in the last decade from '93 to 2003 in totality provided a negative return",
        "adults today are around half the revenue",
    ]
    chrono = {"subject": "LEGO · 1958 brick · 2003 rescue · adult sets", "events": [
        {"date": "1932", "event": "Ole Kirk Christiansen renames the shop and coins LEGO, play well"},
        {"date": "1958", "event": "The brick that still fits is designed and patented"},
        {"date": "1970s", "event": "A stagnant decade when a cheaper clone might still have worked"},
        {"date": "1989", "event": "Revenue about $1 billion after a fivefold 1980s, versus Mattel and Hasbro near $2 billion"},
        {"date": "1993", "event": "Start of the decade whose invested capital later shows a negative return"},
        {"date": "2003", "event": "Sales down 30 percent, about $160 million loss, about $800 million of debt"},
        {"date": "2004", "event": "Knudstorp tells the board they are on a burning platform"},
        {"date": "2016", "event": "Adults are not yet half of revenue"},
        {"date": "2018", "event": "Decision to label sets 18 plus under Adults Welcome"},
        {"date": "2020", "event": "Two-year design cycle means the adult line can ship"},
        {"date": "2026-12-07", "event": "Acquired season finale publishes"},
    ]}
    advantage = (
        "The click has been stable since 1958, and they still mold every plastic brick "
        "themselves. That is more expensive than outsourcing, and it is why a brick from "
        "today fits one from the year the patent was filed. Around the brick sit quality, "
        "precision, themes, retail, and a balance sheet that can fund the next set. A "
        "cheaper copy could have mattered in the first 10 or 15 years, and maybe in the "
        "1970s. It is a weak plan after the system is installed: more than 200 million "
        "bricks a day and about a trillion since 1958. Family control through Kirkbi lets "
        "them hold a mission about children instead of selling the company in 2003. The "
        "same control also let dividends and park debt build until the return on a decade "
        "of capital was negative. The advantage that survives is the system plus an owner "
        "who can fire the bad P&L without firing the family. Adults, about half of revenue "
        "and 100 percent of the purchase decisions, are the customer the system now serves "
        "on purpose."
    )
    meta["episode_number"] = 216
    meta["links"]["acquired"] = "https://www.acquired.fm/episodes/lego"
    en = {
        "episode_id": "acq-lego",
        "podcast": "Acquired",
        "host": "Ben Gilbert & David Rosenthal",
        "metadata": meta,
        "episode_rating": {"overall": 3},
        "keywords": ["Private:LEGO", "MAT", "HAS"],
        "conclusion": concl,
        "background": bg,
        "important_facts": facts,
        "mental_model": mental,
        "competitive_advantage": advantage,
        "key_insights": insights,
        "top_investment_implications": invest,
        "golden_quotes": quotes,
        "chronology": chrono,
        "review_notes": "| v4.10 window acq-lego",
        "extraction_meta": {
            "model": "manual-gpt-agent-v4.10",
            "transcript_source": "youtube-auto",
            "status": "approved",
            "template_version": "5.4-acquired",
        },
    }
    dump(ROOT / "data/approved/acq-lego.json", en)
    validate_file(ROOT / "data/approved/acq-lego.json")


if __name__ == "__main__":
    ep503()
    ep504()
    ep505()
    fnd441()
    lego()
