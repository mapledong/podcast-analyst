#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ILTB 507, Max Levchin."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scripts._window_lib import dump, en_std, validate_file  # noqa: E402


def main():
    eid = "ep507"
    meta = {
        "episode_number": 507,
        "title": "Max Levchin on the PayPal Mafia, Building Affirm, and AI's Blind Spot",
        "guest": "Max Levchin",
        "guest_role": "Founder and CEO, Affirm",
        "date": "2026-12-29",
        "duration_minutes": 73,
        "youtube_url": "https://www.youtube.com/watch?v=zTKaVulhRok",
        "links": {
            "youtube": "https://www.youtube.com/watch?v=zTKaVulhRok",
            "apple_podcasts": "https://podcasts.apple.com/podcast/invest-like-the-best-with-patrick-oshaughnessy/id1154105909",
        },
    }
    concl = (
        "Levchin says AI lowers the cost of trying an idea, so more ideas should be "
        "tried. The blind spot he names is exploration. PayPal filtered for people "
        "who might start a company, fought for about four years, and was sold for "
        "about a billion dollars. Affirm is the 15-year company: about $200 billion "
        "of loans, no late fees, and simple interest that cannot cost more than the "
        "disclosed price. Most finance people still cannot compute the rate on a "
        "$1,000 loan that costs $66 over three months."
    )
    bg = (
        "ILTB 507, Dec 29, about 73 minutes. Patrick O'Shaughnessy with Max Levchin. "
        "Whisper of the audio. Sponsor reads for Ramp, WorkOS, and Rogo open the file "
        "and are not the thesis. Whisper hears Affirm as a firm and acquired as required."
    )
    facts = [
        (
            "The AI claim is about trying more ideas, and about a gap. Levchin says "
            "that if a person is limited by ideas, AI mostly makes the current work "
            "faster. If the limit is the time to produce, more ideas get a slot. "
            "Market research, a prototype, and a picture of the prototype are cheap "
            "enough that the excuse to wait until tomorrow goes away. He is optimistic "
            "and specific about the state of the field. Human knowledge is a space "
            "with gaps, and the pace of filling those gaps is accelerating, including "
            "mathematical hypotheses he did not expect to see proved. The blind spot "
            "is exploration. AI has not yet contributed much to the open search, the "
            "what-ifs. Voice control of an image, the Blade Runner scene he once "
            "treated as a joke, is now ordinary. Thinking the command, rather than "
            "saying it, is the next step he expects, and the person is still the one "
            "thinking."
        ),
        (
            "The PayPal mafia, in his telling, is three things. The hiring filtered "
            "for smart, driven people, including the question of whether this was "
            "the last job or whether they would start a company. PayPal was a "
            "crucible: a small group, about four years of fighting to survive, then "
            "a sale for about a billion dollars, and it was suddenly over. The "
            "friendships from that heat were tighter than almost anything before or "
            "after. He is not claiming to be an authority on mafias. He is describing "
            "selection plus pressure plus an abrupt end. After PayPal he did not want "
            "a second payments company. The next stretch was not a hit. His wife "
            "Nellie told him he was miserable in the same way, and that he should do "
            "what he was good at, which was financial services."
        ),
        (
            "Affirm is the 15-year answer, about three times as long as anything he "
            "had done before. He got angry at late fees, undisclosed fees, and a "
            "model that he says depends on betting against the customer. He wrote "
            "that he wanted honest financial products, and the mission has not "
            "changed a word: build financial products that improve lives. About "
            "$200 billion of loans have been issued. No late fee has been charged. "
            "Interest is simple, not compounded, disclosed and precomputed, so the "
            "cost cannot be higher than the price shown and can be lower if the "
            "borrower pays early. He is surprised by how closely the company mapped "
            "to the original idea. The party trick is a $1,000 loan, $66 of simple "
            "interest, paid off in three months: what is the rate. Most people, "
            "including people in finance, cannot do it cleanly. That difficulty is "
            "why an opaque product could stay profitable. He is bullish on AI in "
            "part because that math can be made plain. Affirm is the longest company "
            "of his career, and he keeps finding the next broken piece inside it."
        ),
    ]
    mental = {
        "name": "Cheaper tries × a sale for about a billion × $200 billion with no late fee",
        "components": (
            "AI makes a prototype cheap, so the scarce thing is the idea and the "
            "willingness to try. The gap he names is exploration, not the filling "
            "of known gaps. PayPal selected for future founders, boiled the group "
            "for about four years, and ended in a sale for about a billion. Affirm "
            "is 15 years, about $200 billion of loans, no late fees, and simple "
            "interest with a price that cannot rise. The $1,000, $66, three-month "
            "puzzle is why the old math stayed hidden. Nellie is the person who "
            "told him to go back to financial services after the stretch that was "
            "not a hit."
        ),
        "application": (
            "AFRM is the company. The operating claims on this tape are the loan "
            "volume, the absence of late fees, and simple interest. PYPL is the "
            "earlier company, sold for about a billion, and the source of the "
            "hiring story. Neither is a new price target. The read is the product "
            "rule: the disclosed cost is the maximum cost."
        ),
    }
    insights = [
        {"view": "Cheap prototypes raise the number of tries.", "question": "What does AI change for a builder?",
         "answer": "Research and a prototype are cheap enough to do now. If the limit was production time, more ideas get tried. The gap he names is exploration. Models fill known gaps and do not yet do the open search."},
        {"view": "The mafia is selection plus pressure.", "question": "Why did PayPal produce so many founders?",
         "answer": "Hiring asked whether this was the last job. About four years of survival, then a sale for about a billion, melted the group together. The end was abrupt."},
        {"view": "The price shown is the maximum price.", "question": "What did Affirm refuse to charge?",
         "answer": "About $200 billion of loans over 15 years, no late fees, and simple interest that cannot cost more than the disclosed amount. Paying early can cost less. The $1,000 and $66 puzzle is why the old math stayed opaque."},
    ]
    invest = [
        {"ticker": "AFRM", "company": "Affirm", "direction": "Long", "confidence": "Low",
         "thesis": "About $200 billion of loans, no late fees, simple interest with a capped disclosed price — low",
         "rationale": "The founder case is the product rule, not a new multiple. Fifteen years, and he says the shape matched the original idea."},
        {"ticker": "PYPL", "company": "PayPal", "direction": "Long", "confidence": "Low",
         "thesis": "The crucible he describes, sold for about a billion after about four years — low",
         "rationale": "Historical, not a current operating case. The point on this tape is the hiring filter and the pressure."},
    ]
    quotes = [
        "We've never charged a penny of late fees",
        "about $200 billion of loans issued",
        "to build financial products that improve lives",
    ]
    chrono = {"subject": "Levchin · PayPal · Affirm", "events": [
        {"date": "PayPal years", "event": "About four years of fighting to survive, then a sale for about a billion"},
        {"date": "after PayPal", "event": "A stretch that was not a hit; Nellie tells him to return to financial services"},
        {"date": "Affirm start", "event": "Mission written: build financial products that improve lives"},
        {"date": "15 years on", "event": "About $200 billion of loans issued, no late fees"},
        {"date": "2026-12-29", "event": "ILTB 507 publishes"},
    ]}
    en = en_std(eid, "Invest Like the Best", "Patrick O'Shaughnessy", meta, 3,
                ["AFRM", "PYPL", "Private:Affirm"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window ILTB 507", "whisper-small")
    en["keywords"] = ["AFRM", "PYPL", "Private:Affirm"]
    dump(ROOT / f"data/approved/{eid}.json", en)
    validate_file(ROOT / f"data/approved/{eid}.json")


if __name__ == "__main__":
    main()
