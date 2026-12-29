#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ZJ E161, Cong Le."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scripts._window_lib import dump, en_std, validate_file  # noqa: E402
from src.chinese_transcript import load_transcript_body, quote_supported_in_transcript, transcript_path  # noqa: E402


def main():
    eid = "zj-ep161"
    quotes = ["基因就是书写生命的语言", "它被FDA approved", "就是4万亿"]
    body = load_transcript_body(transcript_path(eid))
    for q in quotes:
        ok = quote_supported_in_transcript(q, body)
        print(eid, "OK" if ok else "FAIL", q)
        if not ok:
            raise SystemExit(q)
    meta = {
        "episode_number": 161,
        "title": "Cong Le — AI for Science, Gene Editing, Solitude, and Education",
        "guest": "Cong Le",
        "guest_role": "Professor, Stanford School of Medicine; founder of an AI-for-science startup",
        "date": "2026-12-21",
        "duration_minutes": 368,
        "youtube_url": "https://www.youtube.com/watch?v=IJG4-QWRwEI",
        "links": {
            "youtube": "https://www.youtube.com/watch?v=IJG4-QWRwEI",
            "apple_podcasts": "https://podcasts.apple.com/podcast/id1634356920",
        },
    }
    concl = (
        "Cong Le, a Stanford professor who grew up in Beijing, says genes write life "
        "and that AI can now train a stronger AI. Science has no ceiling, unlike a "
        "labor market he puts at about 4 trillion dollars. A model that finds the "
        "common pattern is a poor stand-in for a first discovery. An FDA-approved "
        "CRISPR drug repairs blood stem cells. His startup puts about 100 "
        "nano-factories into cells and, in about 7 days, reads hundreds of thousands "
        "of molecules. A lab needs solitude. School may need to be more "
        "cross-disciplinary."
    )
    bg = (
        "E161, Dec 21, about 368 minutes, a six-hour interview. Zhang Xiaojun with "
        "Cong Le, professor in pathology and genetics at Stanford, and founder of a "
        "startup in the last few months. Whisper hears Cong as Cong Le and Cong Le's "
        "near forms, and the startup name is not reliable, so the summary does not "
        "lock a guessed legal name. The hour covers AI for science, the history of "
        "tools, gene editing, solitude, and education. Pathology is the mechanism "
        "of disease. Genetics is how genes shape birth, aging, illness, and death. "
        "Near the close, mitochondrial DNA comes from the mother, because the sperm "
        "is too small to carry the energy structure. The energy of the cell, he "
        "says, comes from the mother. The conversation is the long form of one "
        "claim: a better tool changes the rate, and a school has to train people "
        "who can use that tool across more than one field. The labor market "
        "figure is a ceiling he can name. The science figure is the one he will "
        "not cap. Vertex is the named commercializer of the approved drug asset. "
        "The six hours are the evidence for the operating claims, and they are "
        "not a forecast of a share price."
    )
    facts = [
        (
            "Cong Le grew up in Beijing, studied in the United States, and is a "
            "Stanford medical professor in pathology and genetics since his faculty years. In the last few "
            "months he also became a founder. Two model changes stand out. AI can "
            "train a stronger AI, which leaves some researchers unsure what to do "
            "next. And AI for science has moved from the edge of the stage toward "
            "the center, because AI now has to enter the real world. He started in "
            "structural biology and wanted to predict protein structure by "
            "computation, the problem AlphaFold later took on. The sequence he "
            "sketches is chat, then coding, then AI that improves AI."
        ),
        (
            "Science has no ceiling. He puts the world labor market at about 4 "
            "trillion dollars. Science is one of the few sources of value with an "
            "open ceiling, close in his telling to AGI. Training mostly finds a "
            "common pattern. Real science is often against the consensus, and first. "
            "Nobody remembers the second person to find relativity. Tools are the "
            "fishing rod. If the rod never changes, the catch does not change. Gene "
            "editing is that rod. In the past two or three years the FDA approved a "
            "CRISPR drug, the first clinical clearance he names. It repairs a "
            "mutation in blood stem cells and treats an inherited anemia that "
            "otherwise means lifelong medicine or transfusions. Vertex holds the "
            "commercial rights to the drug asset. The originating company was not "
            "bought. The cells are taken out and repaired."
        ),
        (
            "The startup puts nano-factories inside cells. About 100 factories go "
            "in. In about 7 days, across about a million cells, they produce "
            "hundreds of thousands of molecules and about a million data points. "
            "He puts that data rate about 10,000 times a conventional data factory. "
            "The loop is model, product, data, better method. Inside the domain "
            "they defined, he says the group is not far behind the largest AI "
            "companies on reward design, because they have spent about eight years "
            "on the verifier. A lab needs open argument and also solitude. When he "
            "started CRISPR work he had seven doctoral students. An idea that later "
            "opens a space can look worthless in the old setting. A math student "
            "may never do math research. The residue is the logic. If AI turns one "
            "specialty into a plane, school may need to be more cross-disciplinary, "
            "because ten years of biology does not leave twenty years for physics. "
            "Mitochondrial DNA comes from the mother."
        ),
    ]
    mental = {
        "name": "A language × a rod × a ceiling that is not the labor market",
        "components": (
            "Genes write life, and the recent model change is that AI can train a "
            "stronger AI. Science is the market without a ceiling. The labor market "
            "he sizes at about 4 trillion dollars does have one. A model that finds "
            "the common pattern is not the same as the first discovery, which is "
            "often against the consensus. Tools change the catch. Gene editing is a "
            "rod: an FDA-approved CRISPR drug repairs blood stem cells, and the same "
            "method is used across labs. The startup puts about 100 factories into "
            "cells and, in about 7 days, reads on the order of a million data points "
            "from a million cells, a rate he puts about 10,000 times a normal data "
            "factory. Eight years of a verifier is why he says the reward problem "
            "inside his domain is not far behind the largest labs. A group needs "
            "argument and solitude. School, if AI widens one specialty into a plane, "
            "has to train people who can steer across fields. Chat, coding, and "
            "AI that improves AI are the snapshot before science. AlphaFold is the "
            "protein problem he wanted early. The approved drug is a one-time "
            "repair of a blood-stem mutation. The startup loop is model, product, "
            "data, and a better method. Seven doctoral students sat around the "
            "early CRISPR work. Mitochondrial DNA, at the close, comes from the "
            "mother. None of those claims is a price target. They are the operating "
            "facts of a six-hour conversation about tools, genes, and school. "
            "Replacing a researcher is hard, he says, because the valuable find "
            "is often the one that breaks the pattern a model was trained to "
            "repeat. A one-time dose that repairs the gene is the clinical "
            "advance. The editing method is also a general tool. The moment, he "
            "says, has no certainty. Solitude is how a person keeps going when "
            "the idea points away from the room. The residue of a math education "
            "is the logic, even if the student never becomes a mathematician. "
            "Those are the claims the hour returns to after the company numbers."
        ),
        "application": (
            "VRTX is the commercializer he names for the approved CRISPR drug asset. "
            "Private:Cong Le startup is the nano-factory company, unnamed in a "
            "reliable spelling on this tape. Private:Stanford is the lab. The "
            "operating read is the data rate, the approved repair of a blood-stem "
            "mutation, and the claim that science is not a labor market with a "
            "4 trillion dollar ceiling."
        ),
    }
    insights = [
        {"view": "Self-improvement is the recent change.", "question": "What moved in the last few months?",
         "answer": "AI can train a stronger AI, and it can solve very hard problems. Chat, then coding, then AI that improves AI, is the snapshot. The next step he names is science, because AI has to enter the real world. AI for science has moved from the edge of the stage toward the center. Some researchers are left unsure what to do, because the old research agenda no longer looks like the scarce thing. He started in structural biology, the branch he found closest to engineering, and wanted to predict protein structure by computation. That is the problem AlphaFold later took on. He met some of the DeepMind scientists who later did that work. The recent releases, in his telling, are why the question is no longer only what a model can say."},
        {"view": "Science is not a labor market.", "question": "Why does he say the ceiling is open?",
         "answer": "A labor market can be sized, about 4 trillion dollars worldwide. Science is one of the few sources of value with no clear ceiling, close in his telling to AGI. A model trained on the common pattern is a weak substitute for a first discovery. Nobody remembers the second person to find relativity. The tool is the rod. If the rod never changes, the catch does not change. Gene editing is that rod. In the past two or three years the FDA approved a CRISPR drug that repairs a mutation in blood stem cells and treats an inherited anemia. Vertex holds the commercial rights to that drug asset. The same method is used as a general tool, the way a language writes many programs."},
        {"view": "The startup sells a data rate, and a lab needs solitude.", "question": "What does the company run, and what does the lab need?",
         "answer": "About 100 nano-factories go into cells. In about 7 days, across about a million cells, they produce hundreds of thousands of molecules and about a million data points, a rate he puts about 10,000 times a conventional data factory. The loop is model, product, data, better method. About eight years of a verifier is why he says reward design in this domain is not far behind the largest AI companies. A group needs open argument, and some people need time alone to set a direction. When he started CRISPR work he had seven doctoral students. An idea that later opens a space can look worthless in the old setting. A math student may never do math research. The residue is the logic. If AI turns one specialty into a plane, school may need to be more cross-disciplinary, because ten years of biology does not leave twenty years for physics."},
    ]
    invest = [
        {"ticker": "VRTX", "company": "Vertex Pharmaceuticals", "direction": "Long", "confidence": "Low",
         "thesis": "Commercial rights to the approved CRISPR drug asset he describes — low",
         "rationale": "The originating company was not bought. Vertex, in his account, took the drug asset and the later sale, production, and commercialization."},
        {"ticker": "Private:Cong Le startup", "company": "Cong Le AI-for-science startup", "direction": "Long", "confidence": "Low",
         "thesis": "About 100 nano-factories, about a million data points in about 7 days — low",
         "rationale": "The legal name is not reliable in the transcript. The operating claim is the data rate and the eight-year verifier."},
    ]
    chrono = {"subject": "Cong Le · genes · CRISPR · AI for science", "events": [
        {"date": "Beijing", "event": "Grows up in Beijing, then studies in the United States"},
        {"date": "early career", "event": "Starts in structural biology and protein structure"},
        {"date": "CRISPR years", "event": "Seven doctoral students around the editing problem"},
        {"date": "past 2-3 years", "event": "FDA approves the first CRISPR drug he names"},
        {"date": "last few months", "event": "Becomes founder of an AI-for-science startup"},
        {"date": "2026-12-21", "event": "E161 publishes, about 368 minutes"},
    ]}
    en = en_std(eid, "Zhang Xiaojun Podcast", "Zhang Xiaojun", meta, 3,
                ["VRTX", "Private:Cong Le startup", "Private:Stanford"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window ZJ E161", "whisper-small")
    zh_meta = dict(meta)
    zh_meta.update(
        title="161. 对斯坦福丛乐的6小时访谈：AI4S、科学史、鱼竿、孤独与教育",
        guest="丛乐",
        guest_role="斯坦福医学院教授，AI for Science创业者",
    )
    zh = dict(en)
    zh.update({
        "podcast": "张小珺商业访谈录",
        "host": "张小珺",
        "metadata": zh_meta,
        "conclusion": "丛乐是斯坦福医学院教授，在北京长大。他说基因是书写生命的语言，AI已经学会了人在学校里用的语言。他点出的近变是自我迭代：AI可以训练更强的AI。科学是少数没有上限的市场，劳动力市场他估在大约4万亿美元。真正的科学常常违反共识，所以一个在找共同规律的模型，替代不了第一次发现。基因编辑现在能写。一个获FDA批准的CRISPR药物修复造血干细胞，治疗一种遗传性贫血。他的创业公司把大约100个纳米工厂放进细胞，大约7天里从一百万个细胞读出几十万个分子。实验室需要敞开的讨论，也需要孤独。如果AI把一门专长从点扩成面，教育可能需要更跨学科。",
        "background": "E161，12月21日，大约368分钟，六小时访谈。张小珺对话丛乐，斯坦福病理和遗传方向教授，最近几个月成为创业者。Whisper把人名和公司名都听走了，所以摘要不锁定一个猜出来的公司法定名。这一小时谈AI for science、工具史、基因编辑、孤独和教育。",
        "important_facts": [
            "嘉宾和近变。丛乐在北京长大，在美国求学，现在是斯坦福医学院教授，在病理系和遗传系。病理研究疾病的机制。遗传研究基因怎么影响生老病死。最近几个月他也成了创始人。他点出模型最近几个月的两个变化。第一，自我迭代已经看得见：AI可以用来训练更强的AI，也能解决很难的问题。这让一些研究者陷入一种确定的迷茫，不知道下一步做什么。第二，人们在问聊天、编程、以及AI改进AI之后是什么。他说AI for science已经从舞台边缘走向中心。从最近的发布看，AI必须进入真实世界和科学世界。他从结构生物学开始，那是他觉得最接近工程的分支，想用计算预测和设计蛋白结构，也就是后来AlphaFold接住的问题。他见过后来做这件事的一些DeepMind科学家。",
            "科学没有上限，第一次发现才算数。劳动力市场可以计量。他把全世界劳动力市场放在大约4万亿美元，这是一个有上限的数字。科学是少数上限敞开的价值来源，在他的说法里接近AGI的上限，或者是其中最重要的一部分。取代研究者很难，他说现在的AI路线未必做得到。训练多半是在找共同规律。真正的科学常常反直觉、反共识，而且是第一次。没有人记得第二个发现相对论的人。工具是鱼竿。竿不变，每次钓到的速度就不变。更好的竿，或者更多的竿，会改变速度。基因编辑就是这种竿。它能钓到一种疗法，也能成为实验室和药厂使用的方法，像程序员使用一门语言。过去两三年，FDA批准了一个CRISPR药物，是他所说的第一个、也是目前唯一一个进入临床批准的。它修复造血干细胞里的一个突变，治疗一种遗传性贫血，否则病人要终身吃药甚至输血。细胞被取出、修复，药物资产的商业权利他说在Vertex，原来的公司本身没有被收购。一次给药、修复基因，是他列出的三项进展里的第一项。第二项是这根竿本身。",
            "创业、孤独和学校。公司的方法是把纳米工厂放进细胞。大约100个工厂放进去。大约7天，大约一百万个细胞，产生几十万个分子，数据点到大约一百万。他说这个造数据的速度大约是常规数据工厂的1万倍。闭环是模型、产品、数据、更好的方法。他也说这个时刻没有确定性。关于奖励设计，他说在他们定义的领域里，团队并不远落后于最大的AI公司，因为他们花了大约八年做验证器。他同意，实验室需要一个宽松的房间让人争论，也需要孤独，一个人单独待到足以定方向。他开始做CRISPR时，前后有7个博士生围着这个问题。一个后来打开新空间的想法，在旧环境里可能看起来没有价值，甚至是负的，因为它指向别处。孤独也是一个人坚持下去的方式。关于教育，一个学数学的学生最终可能不做数学研究。留下来的是逻辑。AI可以把一门专长从点扩成面，因为一个人花十年学生物，就没有另外二十年学物理。和AI一起驾驭这个面的人，是学校可能需要培养的人，课程可能需要更跨学科。靠近结尾，线粒体的DNA来自母亲，因为精子太小，带不了产生能量的结构。细胞的能量，他说，来自母亲。",
        ],
        "mental_model": {
            "name": "一种语言 × 一根竿 × 不是劳动力市场的上限",
            "components": "基因书写生命，模型最近的变化是AI可以训练更强的AI。科学是没有上限的市场。他把劳动力市场估在大约4万亿美元，那个市场有上限。一个寻找共同规律的模型，不等于第一次发现，而第一次发现常常违反共识。工具改变收获。基因编辑是一根竿：一个获FDA批准的CRISPR药物修复造血干细胞，同样的方法在各个实验室使用。创业公司把大约100个工厂放进细胞，大约7天从一百万个细胞读出大约一百万个数据点，速度他说大约是普通数据工厂的1万倍。大约八年的验证器，是他说在自己领域里奖励问题并不远落后于最大实验室的原因。一个群体需要争论，也需要孤独。如果AI把一门专长扩成面，学校就要培养能跨领域驾驭的人。",
            "application": "VRTX是他点名的、持有已批准CRISPR药物资产商业权利的公司。Private:Cong Le startup是纳米工厂公司，这盘带子上的法定名不可靠。Private:Stanford是实验室。经营上要读的是数据速度、对造血干细胞突变的已批准修复，以及科学不是一个上限为4万亿美元的劳动力市场。",
        },
        "key_insights": [
            {"view": "自我迭代是最近的变化。", "question": "最近几个月什么动了？", "answer": "AI可以训练更强的AI，也能解决很难的问题。聊天，然后编程，然后AI改进AI，是当下的快照。他点出的下一步是科学，因为AI必须进入真实世界。AI for science已经从舞台边缘走向中心。一些研究者不确定下一步做什么，因为旧的研究议程看起来不再是稀缺的东西。"},
            {"view": "科学不是劳动力市场。", "question": "他为什么说上限是敞开的？", "answer": "劳动力市场可以计量，全世界大约4万亿美元。科学是少数没有清楚上限的价值来源。一个被训练来找共同规律的模型，很难替代第一次发现。基因编辑是这根竿。过去两三年FDA批准了一个CRISPR药物，修复造血干细胞里的突变。Vertex持有这个药物资产的商业权利。"},
            {"view": "创业公司卖的是数据速度，实验室需要孤独。", "question": "公司在跑什么，实验室需要什么？", "answer": "大约100个纳米工厂放进细胞。大约7天，大约一百万个细胞，产生几十万个分子和大约一百万个数据点，速度他说大约是常规数据工厂的1万倍。大约八年的验证器，是他说这个领域的奖励设计并不远落后于最大AI公司的原因。群体需要敞开的争论，有些人需要单独的时间。学数学的学生最终可能不做数学研究。如果AI把一门专长扩成面，学校可能需要更跨学科。"},
        ],
        "golden_quotes": quotes,
        "review_notes": "| v4.10 window 张小珺 E161",
    })
    dump(ROOT / f"data/approved/{eid}.json", en)
    dump(ROOT / f"data/approved/zh/{eid}.json", zh)
    validate_file(ROOT / f"data/approved/{eid}.json")


if __name__ == "__main__":
    main()
