#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Business Breakdowns, Nubank Coming to America."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scripts._window_lib import dump, en_std, validate_file  # noqa: E402


def main():
    eid = "bb-nubank-coming-to-america"
    meta = {
        "episode_number": 250,
        "title": "Nubank: Coming to America",
        "guest": "David Velez",
        "guest_role": "Founder and CEO, Nubank",
        "date": "2026-12-24",
        "duration_minutes": 69,
        "youtube_url": "",
        "links": {"apple_podcasts": "https://podcasts.apple.com/podcast/business-breakdowns/id1559120677"},
    }
    concl = (
        "Business Breakdowns reruns the October 13 Velez conversation and adds a "
        "December update. November: 143 million customers, $6.3 billion of quarterly "
        "revenue, $1.1 billion of net income. Investor day points at 2031, with monthly "
        "revenue per active customer from about $18 to about $30, return on equity "
        "above 40 percent, and a new $2 billion buyback. The US now has customers in "
        "all 50 states. Consumer finance is still about a $10 trillion industry, about "
        "90 percent of it in branches."
    )
    bg = (
        "Business Breakdowns, Dec 24, about 69 minutes. The conversation first ran on "
        "Invest Like the Best on October 13. The December open adds the November print, "
        "the investor day, the buyback, and the US footprint. Whisper of the audio. "
        "A Portrait sponsor read opens the file and is not the thesis. Last time they "
        "spoke, Nubank had about 35 million customers."
    )
    facts = [
        (
            "The December wrapper is the new print. November: 143 million customers, "
            "record quarterly revenue of $6.3 billion, record net income of $1.1 billion. "
            "The first investor day, in December, sets a 2031 picture. Monthly revenue "
            "per active customer goes from about $18 to about $30. Return on equity is "
            "described as above 40 percent. Brazil profit could more than double over "
            "five years. Management authorized a new $2 billion buyback. Velez talks "
            "about the US as brand new, and the update says there are now customers in "
            "all 50 states. Five years earlier the customer count on this conversation "
            "was about 35 million. The later figure in the talk itself is about 140 million."
        ),
        (
            "The industry claim is that the shift is early. Global consumer financial "
            "services is about a $10 trillion industry. About 90 percent still runs "
            "through branches owned by incumbent banks. All the fintechs and neobanks "
            "together are under 10 percent. Velez compares that with media before "
            "streaming took the shelf. Brazil is the proof he offers. Close to 120 "
            "million customers, about 65 percent of Brazilian adults. About 60 percent "
            "of customers use Nubank as the primary account, not a second wallet. He "
            "says Nubank is the only digital bank that has fully passed the largest "
            "incumbent, and that Mexico and Colombia are moving the same way. About "
            "3 billion people still lack access to credit. Mexico and Colombia card "
            "penetration is about 13 percent."
        ),
        (
            "The cost gap is the pre-AI advantage. About 140 million customers and "
            "10,000 employees, against competitors with about 100 million customers, "
            "100,000 employees, and 6,000 branches. Cost to serve is about 3 percent "
            "of a traditional bank, and that is before AI. The saving can go back as "
            "lower fees, better rates, and a better product. He sorts the remaining "
            "problems into access, cost, and intelligence. Branch real estate is part "
            "of a $600 billion pool he says banks keep. US remittances of about $100 "
            "billion leave the country at a fee he puts near 5 percent. AI, in his "
            "telling, either cuts the cost again or raises the ambition, including a "
            "path toward 100 countries. The bear case he is answering is that fintech "
            "is late. His answer is the 90 percent still in branches."
        ),
    ]
    mental = {
        "name": "143 million × $18 to $30 × 3 percent cost to serve",
        "components": (
            "Separate the December print from the October conversation. 143 million "
            "customers, $6.3 billion of quarterly revenue, $1.1 billion of net income. "
            "The 2031 sketch is about $18 of monthly revenue per active customer moving "
            "to about $30, with return on equity above 40 percent, and a $2 billion "
            "buyback. Brazil is about 120 million customers and 65 percent of adults, "
            "with about 60 percent using the account as primary. The cost gap is 10,000 "
            "people against 100,000 and 6,000 branches, and a cost to serve about 3 "
            "percent of an incumbent, before AI. The industry is still about 90 percent "
            "branches. The US is customers in all 50 states, described as brand new."
        ),
        "application": (
            "NU is the listed company. The December numbers are the update on top of "
            "the October conversation. Brazil primary-account share and the cost gap "
            "are the operating case. The US footprint is early. Do not treat the "
            "rerun as a new interview."
        ),
    }
    insights = [
        {"view": "The December print is the new fact.", "question": "What changed after the October conversation?",
         "answer": "143 million customers, $6.3 billion of quarterly revenue, $1.1 billion of net income. Investor day: revenue per active customer from about $18 to about $30 by 2031, return on equity above 40 percent, and a $2 billion buyback. US customers in all 50 states."},
        {"view": "Brazil is already the primary account.", "question": "How far has the share shift gone?",
         "answer": "Close to 120 million customers, about 65 percent of adults, and about 60 percent using Nubank as the primary bank. He says no other digital bank has fully passed the largest incumbent."},
        {"view": "The cost gap exists before AI.", "question": "Why can a digital bank charge less?",
         "answer": "140 million customers and 10,000 employees, against 100 million customers, 100,000 employees, and 6,000 branches. Cost to serve is about 3 percent of a traditional bank, before AI."},
    ]
    invest = [
        {"ticker": "NU", "company": "Nu Holdings", "direction": "Long", "confidence": "Medium",
         "thesis": "143 million customers, $1.1 billion quarterly profit, and a 2031 revenue-per-customer path — medium",
         "rationale": "Brazil is the primary account for about 60 percent of customers. Cost to serve is about 3 percent of an incumbent. The US is in all 50 states and still new."},
    ]
    quotes = [
        "143 million customers, record quarterly revenue of $6.3 billion",
        "65% of the Brazilian adult population is a customer of us",
        "cost to serve a customer is about 3% of what a traditional incumbent bank is",
    ]
    chrono = {"subject": "Nubank · December print · Brazil primary account", "events": [
        {"date": "2021", "event": "Prior conversation, about 35 million customers"},
        {"date": "2026-10-13", "event": "Velez conversation first runs on Invest Like the Best"},
        {"date": "2026-11", "event": "143 million customers, $6.3 billion revenue, $1.1 billion net income"},
        {"date": "2026-12", "event": "First investor day: $18 to $30 revenue per customer by 2031, $2 billion buyback"},
        {"date": "2026-12-24", "event": "Business Breakdowns publishes the rerun with the update"},
    ]}
    en = en_std(eid, "Business Breakdowns", "Matt Reustle & Zack Fuss", meta, 3,
                ["NU", "Private:Nubank", "Private:Nu Holdings"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window BB Nubank", "whisper-small")
    en["keywords"] = ["NU", "Private:Nubank", "Private:Nu Holdings"]
    dump(ROOT / f"data/approved/{eid}.json", en)
    validate_file(ROOT / f"data/approved/{eid}.json")


if __name__ == "__main__":
    main()
