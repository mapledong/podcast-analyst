#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Founders 442, Mike Tyson and Cus D'Amato."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scripts._window_lib import dump, en_std, validate_file  # noqa: E402


def main():
    eid = "fnd-442-how-mike-tyson-was-brainwashed-into-greatness"
    meta = {
        "episode_number": 442,
        "title": "How Mike Tyson Was Brainwashed Into Greatness",
        "guest": "Mike Tyson, via David Senra",
        "guest_role": "Author, Iron Ambition",
        "date": "2026-12-18",
        "duration_minutes": 43,
        "youtube_url": "https://www.youtube.com/watch?v=ipqc-ooMFng",
        "links": {
            "youtube": "https://www.youtube.com/watch?v=ipqc-ooMFng",
            "apple_podcasts": "https://podcasts.apple.com/podcast/founders/id1141877104",
        },
    }
    concl = (
        "Senra reads Tyson Iron Ambition. After Ali loses to Larry Holmes on October 2, "
        "1980, Cus D'Amato puts a 14-year-old on the phone and says the boy will be "
        "champion. At 13 Tyson is five foot six and 196 pounds, and Cus already calls "
        "him a future national champion. Belief comes before ability. Fear, Cus says, "
        "is a friend if it is controlled like fire. The first pro fight is set for "
        "March 6, 1985. Cus dies of pneumonia before Tyson, at 20, becomes the youngest "
        "champion. The last order is to keep fighting."
    )
    bg = (
        "Founders 442, Dec 18, about 43 minutes. Senra on Tyson book about Cus D'Amato. "
        "Whisper hears Cus as Customado. The open is a saved clip of the Ali phone call, "
        "not a page of the book. Tyson is 50 at the end of the book and still trying to "
        "explain Cus to his own children."
    )
    facts = [
        (
            "The promise is made before the ability. On October 2, 1980, Ali fights Holmes. "
            "The Catskill group drives about 30 miles to Albany and back in silence. The "
            "next morning Cus calls Ali, curses Holmes, and hands the phone to a 14-year-old. "
            "He tells Ali the boy will be heavyweight champion. Tyson later cannot explain "
            "why a 14-year-old with a few amateur fights would say he would avenge Ali. "
            "The book line Senra keeps is that belief comes before ability. At 13 Tyson "
            "is five foot six and 196 pounds. Cus tells him he will be a national champion "
            "and an Olympic champion, and asks if he wants it. After the juvenile center, "
            "Tyson lives with Cus. Cus does the talking, including why a fighter gets "
            "sick with fear before a fight."
        ),
        (
            "Fear is the lesson, and the tape is the work. Cus says nature gave fear so "
            "people survive, and that fear is a friend. The fighter who controls it, the "
            "way one controls fire, is the one who can use the state just before the bell. "
            "Tyson says he studied a hundred years of boxing, knew the fighters, and spent "
            "about 10 hours a day on tape. Then he read conquerors, Hannibal, Alexander, "
            "Constantine, on the idea that the first person who succeeded at a thing is "
            "the start of the line, and the rest are the same people in different clothes. "
            "He grew up in a crime-ridden neighborhood. His mother, he says, was a "
            "prostitute. At 50 he still says his children cannot feel that hunger."
        ),
        (
            "The first pro fight almost does not happen, and Cus does not see the title. "
            "The fight is set for March 6, 1985. A few days before, Tyson sits in a car "
            "and says he will not fight. He is found, and he later calls it reverting to "
            "a scared kid. In the dressing room he cries, then the bell and the cold "
            "handshake with Cus, and he fights. Early in the pro run he is 8 and 0. On "
            "October 9 he stops Donnie Long in the first round. Sixteen days later he "
            "stops Robert Collet in 37 seconds. On November 1 he stops Sterling Benjamin "
            "in one round. Cus is in the hospital. The last talk is private. Cus says he "
            "is dying of pneumonia. Tyson says if Cus dies he will not fight. Cus tells "
            "him to fight, or he will haunt him. Cus does not live to see Tyson, at 20, "
            "become the youngest champion. Tyson is 50 and still working out what Cus meant."
        ),
    ]
    mental = {
        "name": "Belief before ability × fear as a tool × the last order",
        "components": (
            "Cus tells a 14-year-old, and Ali, that the boy will be champion, before the "
            "record exists. At 13 the body is five foot six and 196 pounds, and the "
            "sentence is already national and Olympic champion. Fear is named, then "
            "controlled. About 10 hours a day of tape, and a hundred years of fighters, "
            "are the work under the belief. The March 1985 debut almost gets skipped. "
            "Three first-round stoppages in October and November sit under Cus dying of "
            "pneumonia. The last instruction is to keep fighting. The title, at 20, "
            "arrives after that."
        ),
        "application": (
            "Private:Mike Tyson is the book. Private:Cus D'Amato is the trainer who dies "
            "before the title. Private:Muhammad Ali is the call after the Holmes fight. "
            "No listed company. The usable point is the sequence: a promise, a fear "
            "practice, and a last order to continue."
        ),
    }
    insights = [
        {"view": "The promise comes before the record.", "question": "What does Cus tell Ali?",
         "answer": "After the Holmes fight on October 2, 1980, Cus puts a 14-year-old on the phone and says he will be champion. Tyson has only a few amateur fights. Belief, in the book, comes first."},
        {"view": "Fear is trained, not denied.", "question": "What does Cus teach besides punches?",
         "answer": "Fear is a friend if it is controlled like fire. Tyson also watches about 10 hours of tape a day and studies a hundred years of fighters."},
        {"view": "Cus does not see the title.", "question": "What is the last conversation?",
         "answer": "Cus is dying of pneumonia. Tyson says he will quit if Cus dies. Cus tells him to keep fighting. Tyson is 20 when he becomes the youngest champion, after Cus is gone."},
    ]
    invest = [
        {"ticker": "Private:Mike Tyson", "company": "Mike Tyson", "direction": "Long", "confidence": "Low",
         "thesis": "Iron Ambition, the Cus years, read by Senra — low",
         "rationale": "No listed security. The episode is the book and the trainer."},
    ]
    quotes = [
        "He's going to be heavyweight champ of the world",
        "You will be a national champion",
        "become the youngest champion of all time",
    ]
    chrono = {"subject": "Tyson · Cus D'Amato · Iron Ambition", "events": [
        {"date": "1980-10-02", "event": "Ali loses to Holmes; Cus promises Tyson will be champion"},
        {"date": "1985-03-06", "event": "First pro fight is scheduled; Tyson nearly walks away"},
        {"date": "1985-10", "event": "Three first-round stoppages while Cus is in the hospital"},
        {"date": "1985", "event": "Cus dies of pneumonia and tells Tyson to keep fighting"},
        {"date": "age 20", "event": "Tyson becomes the youngest champion, after Cus has died"},
        {"date": "2026-12-18", "event": "Founders 442 publishes"},
    ]}
    en = en_std(eid, "Founders", "David Senra", meta, 3,
                ["Private:Mike Tyson", "Private:Cus D'Amato", "Private:Muhammad Ali"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window Founders 442", "whisper-small")
    dump(ROOT / f"data/approved/{eid}.json", en)
    validate_file(ROOT / f"data/approved/{eid}.json")


if __name__ == "__main__":
    main()
