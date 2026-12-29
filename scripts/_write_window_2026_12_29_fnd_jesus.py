#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Founders, The Life of Jesus."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scripts._window_lib import dump, en_std, validate_file  # noqa: E402


def main():
    eid = "fnd-life-of-jesus"
    meta = {
        "episode_number": 443,
        "title": "The Life of Jesus",
        "guest": "Paul Johnson, via David Senra",
        "guest_role": "Author, Jesus: A Biography from a Believer",
        "date": "2026-12-24",
        "duration_minutes": 34,
        "youtube_url": "https://www.youtube.com/watch?v=37ipQzeNOL4",
        "links": {
            "youtube": "https://www.youtube.com/watch?v=37ipQzeNOL4",
            "apple_podcasts": "https://podcasts.apple.com/podcast/founders/id1141877104",
        },
    }
    concl = (
        "David Senra reads Paul Johnson, a believer writing about Jesus the man. "
        "The earliest document is from the 50s of the first century. Over 100,000 "
        "English biographies exist. Johnson sets the life against Herod, who killed "
        "more than 40 wives, children, and relatives. The birth is about 4 BC. The "
        "Gospels skip about 18 years. He teaches for about three years and asks more "
        "than 300 questions. The close is a protest against a cruel order."
    )
    bg = (
        "Founders, Dec 24, about 34 minutes. The feed leaves this episode unnumbered. "
        "It sits after #442. Senra has already covered Johnson on Churchill, Alexander, "
        "Caesar, Socrates, Mozart, Picasso, and Disney. Whisper of the audio, because "
        "YouTube captions were blocked. Johnson writes as a believer. Senra separates "
        "the resurrection, which believers hold, from the life a non-believer can still study."
    )
    facts = [
        (
            "The scale of the record is the opening claim. Johnson calls Jesus the most "
            "influential human being in history, and the most written about. The earliest "
            "surviving document is from the 50s of the first century. Within about half a "
            "century of the death, four Greek biographies had been written and all four "
            "survived. English alone now has over 100,000 printed biographies. By AD 50 "
            "the religion was established in half a dozen countries, and the first place "
            "of worship dates from about then. Johnson says the problem is not "
            "too few sources. It is too many, and the difficulty of getting behind the "
            "text. He writes about the man, and says the divine nature is not something "
            "a biography can settle."
        ),
        (
            "The world he is born into is the contrast. Rome is turning from republic to "
            "empire. Italy, Spain, Greece, Egypt, and the land now called Turkey hold "
            "about 50 to 60 million people under Roman law. About 50 years before the "
            "birth, Caesar added Gaul. The empire ran on muscle, with about 15 million "
            "slaves, about one third of the population. Herod the Great, for more than "
            "30 years, made himself the richest individual in the empire and stayed "
            "under Rome. He built ports, rebuilt the temple in Jerusalem, and put baths, "
            "aqueducts, and markets in more than a dozen cities. He also killed more "
            "than 40 wives, children, and close relatives. The last year of Herod is "
            "the year of the birth, estimated around 4 BC. Nazareth is a small Galilean "
            "town of workshops. Joseph is a carpenter and, in Senra words, a prosperous "
            "tradesman. The household keeps the feasts and goes to Jerusalem at Passover."
        ),
        (
            "The public life is a teaching life, and the record is thin at the start. "
            "At 12 he is left in Jerusalem and found after three days in the temple. "
            "The first recorded words are a question. The Gospels then skip about 18 "
            "years and pick up at the baptism, around age 30. John is arrested and "
            "beheaded for speaking against the powerful. There is no reliable evidence "
            "of what Jesus looked like. The repeated traits are attention, eye contact, "
            "confidence, and an authority that did not have to be acquired. He chooses "
            "12 apostles. Before that, Nazareth turns violent: a mob takes him toward "
            "a cliff. The first followers are fishermen, there in part to stand around "
            "him. He wants them full time. He teaches for about three years, often at "
            "meals, and prays alone. He tries to keep cures quiet because he does not "
            "want to be taken for a holy magician. More than 300 questions sit in the "
            "four Gospels. The Good Samaritan is an answer to who is my neighbor. "
            "Wealth, Johnson says, is not the sin. The use of it is. The trials are "
            "prejudice, false witness, and men passing the decision to someone else. "
            "He is crucified. Believers add the resurrection. Johnson says the life "
            "is still a protest against a cruel order."
        ),
    ]
    mental = {
        "name": "A crowded record × Herod as the contrast × teaching by question and story",
        "components": (
            "The sources are abundant, not scarce: four Greek lives, and over 100,000 "
            "English biographies. Read the man against the ruler. Herod is the richest "
            "man in the empire and a killer of more than 40 people close to him. The "
            "birth is about 4 BC. Eighteen years are missing. The public work is about "
            "three years of teaching, more than 300 questions, and stories people can "
            "remember, especially the Good Samaritan. Healings are kept quiet on purpose. "
            "The twelve are a full-time recruiting choice, made after a hometown mob. "
            "The end is a public execution. The resurrection splits believers from "
            "everyone else. The life, Johnson argues, can still be studied as a protest."
        ),
        "application": (
            "Private:Paul Johnson is the book. Private:Herod is the contrast, not a "
            "security. The episode is a reading of a biography. There is no listed "
            "company on the tape. The usable point is the method: a question, a short "
            "story, and a refusal to be known only for the spectacle."
        ),
    }
    insights = [
        {"view": "The problem is too many sources.", "question": "How large is the record?",
         "answer": "An earliest document from the 50s, four Greek biographies within about half a century, and over 100,000 English biographies. Nearly a million churches. Johnson writes about the man and leaves the divine claim outside the biography."},
        {"view": "Herod is the contrast.", "question": "What world is the birth set against?",
         "answer": "Rome holds about 50 to 60 million people. About 15 million slaves are about a third of the population. Herod is the richest man in the empire and kills more than 40 wives, children, and relatives. The birth is about 4 BC."},
        {"view": "The public life is teaching.", "question": "What does the three-year mission look like?",
         "answer": "About 18 years are missing. He chooses 12, teaches for about three years, and asks more than 300 questions in the four Gospels. He tries to keep healings private. The Good Samaritan answers who is my neighbor."},
    ]
    invest = [
        {"ticker": "Private:Paul Johnson", "company": "Paul Johnson biography", "direction": "Long", "confidence": "Low",
         "thesis": "A believer biography of Jesus the man, read by Senra — low",
         "rationale": "No listed security. The episode is the book. Johnson separates the man a historian can describe from the claim a believer holds."},
    ]
    quotes = [
        "over 100,000 printed biographies of Jesus in English alone",
        "He killed over 40 of his wives, children and close relatives",
        "No prophet is acceptable in his hometown",
    ]
    chrono = {"subject": "Paul Johnson · Jesus the man · Herod", "events": [
        {"date": "0004 BC", "event": "Estimated birth, in the last year of Herod"},
        {"date": "AD 50", "event": "Earliest surviving document; first place of worship about then"},
        {"date": "AD 30", "event": "Public mission begins around age 30, after about 18 silent years"},
        {"date": "AD 33", "event": "About three years of teaching, then the crucifixion"},
        {"date": "2026-12-24", "event": "Founders publishes the Johnson episode"},
    ]}
    en = en_std(eid, "Founders", "David Senra", meta, 3,
                ["Private:Paul Johnson", "Private:Herod", "Private:Nazareth"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window Founders Jesus", "whisper-small")
    dump(ROOT / f"data/approved/{eid}.json", en)
    validate_file(ROOT / f"data/approved/{eid}.json")


if __name__ == "__main__":
    main()
