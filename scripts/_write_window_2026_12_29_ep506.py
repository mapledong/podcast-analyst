#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ILTB 506, Jeremy Stern."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scripts._window_lib import dump, en_std, validate_file  # noqa: E402


def main():
    eid = "ep506"
    meta = {
        "episode_number": 506,
        "title": "Jeremy Stern on Art, Culture, and Politics in the Shadow of AI",
        "guest": "Jeremy Stern",
        "guest_role": "Editor, Colossus",
        "date": "2026-12-22",
        "duration_minutes": 80,
        "youtube_url": "https://www.youtube.com/watch?v=RtpUypVOF_I",
        "links": {
            "youtube": "https://www.youtube.com/watch?v=RtpUypVOF_I",
            "apple_podcasts": "https://podcasts.apple.com/podcast/invest-like-the-best-with-patrick-oshaughnessy/id1154105909",
        },
    }
    concl = (
        "Patrick introduces Jeremy Stern, his partner at Colossus. Stern spent about "
        "six years as an Army bomb-disposal officer. The person he names first is "
        "David, who joined at 17 and was in about year 18 of the work, with 10 or 11 "
        "deployments. Stern worries about a society defined by technology rather than "
        "justice. AI, he says, is solving old math and handing over answers without "
        "the proofs. A human page, for now, still has a voice. He waited eight months "
        "after signing the Army contract."
    )
    bg = (
        "ILTB 506, Dec 22, about 80 minutes. Patrick O'Shaughnessy with Jeremy Stern. "
        "Whisper of the audio. Sponsor reads open the file. The YouTube title is "
        "about details. The podcast title is art, culture, and politics in the shadow "
        "of AI. Stern is the Colossus editor, not an outside guest."
    )
    facts = [
        (
            "The frame is human excellence, and the first example is not famous. "
            "Patrick says the phrase is the umbrella for work the two of them could "
            "do for decades: people who make extraordinary things. Stern comes from "
            "a different world. He spent about six or seven years as an explosive "
            "ordnance disposal officer. David grew up in rural East Texas, in a "
            "broken family, got into legal trouble in high school, and joined the "
            "Army at 17. He had done home repair and electrical work. In almost six "
            "years of working with him, Stern says David was the most brilliant "
            "technician he saw: explosives, electrical and chemical engineering, "
            "and bomb-making networks in several theaters. By then David was in "
            "about year 18 of the work and had been on 10 or 11 deployments, a "
            "couple of years from retirement. Stern starts there because the "
            "audience has never heard of him."
        ),
        (
            "The political worry is a society that treats technology as the measure. "
            "Stern says a culture that defines itself by science, technology, or "
            "engineering, rather than by justice, has through history ended in the "
            "deaths of millions, because nothing in science by itself ascribes "
            "dignity, sanctity, or freedom to a person regardless of capacity, "
            "genetics, or belief. A scientifically determined society has no built-in "
            "limit on what it can do to an individual. He notes that religious "
            "societies have also committed mass violence. He does not agree that "
            "tech and business are inherently fascist, and he also does not think "
            "the critics come from nowhere. The practical AI version is math. "
            "Models are solving problems that sat for a century or more, and as "
            "far as he understands they are giving answers without the proofs. "
            "An answer without a proof is a different kind of knowledge from the "
            "one a mathematician can check."
        ),
        (
            "The writing worry is whether a machine page can still move a reader, "
            "and the personal close is the Army. Stern edits dozens or hundreds of "
            "writers. Voice is why a reader stays: a person on the other side, and "
            "the ability to be funny, ironic, and sharp. Those are things he says "
            "AI is not yet good at, and he expects that to change, so voice is "
            "necessary and not enough. The other protection he wants is the gap "
            "between how a writer acts and the character the writer projects, held "
            "on every line. He signed the Army contract when funding had dried up "
            "and the Army was cutting people, then waited eight months for basic "
            "training. His parents were upset. His father said he would take any "
            "job to pay Stern not to go. On the day he left, Stern reads their "
            "choice as support, enough that he could go without feeling he had "
            "broken them. He calls that a large gift."
        ),
    ]
    mental = {
        "name": "A named technician × justice before technology × a voice on the page",
        "components": (
            "Human excellence, in this hour, starts with David: Army at 17, about "
            "year 18 of bomb disposal, 10 or 11 deployments, and a technical range "
            "Stern had not seen matched. Stern himself spent about six years in "
            "that work. The political claim is that a society defined by technology "
            "rather than justice has no built-in limit on what it does to a person. "
            "The AI claim is answers without proofs. The writing claim is voice, "
            "including humor, which he says models do not yet do well. The close "
            "is eight months between the contract and basic training, and parents "
            "who chose to stay in his life."
        ),
        "application": (
            "Private:Colossus is the magazine and the partnership. Private:Jeremy "
            "Stern is the editor. There is no listed company. The usable point is "
            "the test he applies: a proof a person can check, and a voice a reader "
            "can tell from a generated page."
        ),
    }
    insights = [
        {"view": "Excellence starts with a person nobody has heard of.", "question": "Who does Stern name first?",
         "answer": "David, from rural East Texas, Army at 17, about year 18 of bomb disposal, 10 or 11 deployments. Stern worked with him for almost six years and calls him the best technician he saw."},
        {"view": "Technology is not a substitute for justice.", "question": "What is the political worry?",
         "answer": "A society that defines itself by science or engineering, rather than justice, has no built-in limit on what it can do to a person. Science does not by itself grant dignity."},
        {"view": "An answer is not a proof.", "question": "What does he say AI is doing to old math?",
         "answer": "Solving problems that sat for a century or more, and handing over answers without the proofs. A reader still looks for a voice, including humor, that a generated page does not yet hold."},
    ]
    invest = [
        {"ticker": "Private:Colossus", "company": "Colossus", "direction": "Long", "confidence": "Low",
         "thesis": "The magazine and the partnership this hour introduces — low",
         "rationale": "No listed security. The episode is Stern on excellence, justice, and writing under AI."},
    ]
    quotes = [
        "He was only a couple of years away",
        "rather than by justice",
        "they're not providing the proofs",
    ]
    chrono = {"subject": "Jeremy Stern · Colossus · Army EOD", "events": [
        {"date": "high school", "event": "Stern later signs an Army contract and waits eight months"},
        {"date": "Army years", "event": "About six years as an explosive ordnance disposal officer"},
        {"date": "with David", "event": "David is in about year 18 of the work, 10 or 11 deployments"},
        {"date": "Colossus", "event": "Stern and Patrick use human excellence as the shared frame"},
        {"date": "2026-12-22", "event": "ILTB 506 publishes"},
    ]}
    en = en_std(eid, "Invest Like the Best", "Patrick O'Shaughnessy", meta, 3,
                ["Private:Colossus", "Private:Jeremy Stern", "Private:Join Colossus"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window ILTB 506", "whisper-small")
    dump(ROOT / f"data/approved/{eid}.json", en)
    validate_file(ROOT / f"data/approved/{eid}.json")


if __name__ == "__main__":
    main()
