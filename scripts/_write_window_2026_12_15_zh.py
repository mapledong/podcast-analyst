#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SV101 E262–E264 and ZJ E159–E160."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scripts._window_lib import dump, en_std, validate_file  # noqa: E402
from src.chinese_transcript import load_transcript_body, quote_supported_in_transcript, transcript_path  # noqa: E402

SV = "https://podcasts.apple.com/cn/podcast/id1498541229"
ZJ = "https://podcasts.apple.com/cn/podcast/id1634356920"


def check(eid, quotes):
    body = load_transcript_body(transcript_path(eid))
    for q in quotes:
        ok = quote_supported_in_transcript(q, body)
        print(eid, "OK" if ok else "FAIL", q)
        if not ok:
            raise SystemExit(q)


def pair(eid, en, zh):
    dump(ROOT / f"data/approved/{eid}.json", en)
    dump(ROOT / f"data/approved/zh/{eid}.json", zh)
    validate_file(ROOT / f"data/approved/{eid}.json")


def sv262():
    eid = "sv101-ep262"
    quotes = ["已经过去了167年", "大约1700万行的", "六种证明检查器都通过了"]
    check(eid, quotes)
    meta = {
        "episode_number": 262,
        "title": "After Claude's Riemann Proof — AI Math, Lean, and What a Proof Is For",
        "guest": "Liu Shurui, Li Yuanshan, and Lin Tian",
        "guest_role": "Stanford PhD student; Notre Dame PhD student; Google DeepMind researcher",
        "date": "2026-11-29",
        "duration_minutes": 109,
        "youtube_url": "https://www.youtube.com/watch?v=q8RMcxsaMeY",
        "links": {"youtube": "https://www.youtube.com/watch?v=q8RMcxsaMeY", "apple_podcasts": SV},
    }
    concl = (
        "On November 20 an Anthropic mathematician, Levent Alpoge, posted a Riemann-hypothesis "
        "proof written with Claude. The conjecture is 167 years old. The public object is about "
        "17 million lines of Lean, later cut to about 76,000, and six proof checkers passed an "
        "independent MIT check. The same season brought an OpenAI Navier-Stokes claim in "
        "September, 722 generated manuscripts in October, and algebraic P versus NP claims from "
        "both labs days later. PutnamBench had about 600 problems. In December 2025 the best "
        "one-shot score was 91. Ten months later the guests say models can clear the set."
    )
    bg = (
        "E262, Nov 29, about 109 minutes. Yiwen with three guests: Liu Shurui, a Stanford PhD "
        "student in math and computer science, advised by Zhu Xinwen; Li Yuanshan, a Notre Dame "
        "PhD student in philosophy of math and logic; and Lin Tian, a Google DeepMind researcher "
        "who spent a weekend running the Lean. Manual Chinese captions. The fight on the tape "
        "is whether a machine-checked proof teaches anything if mathematicians cannot read it. "
        "A guest splits the argument into about 5 or 6 steps and says 99.99 percent of "
        "mathematicians would not have expected this shape after 150 years. Days later both "
        "labs also claimed an algebraic P versus NP result."
    )
    facts = [
        (
            "The Riemann drop is a file, not a journal article. Alpoge posted it on November 20. "
            "The hypothesis, from 1859, is about how primes sit, and it is one of the millennium "
            "problems. The writeup is about 17 million lines of Lean. The Lean community has "
            "checked the formal proof. A shorter file is about 76,000 lines. An independent MIT "
            "check ran six proof checkers and all of them passed, which is why the host treats "
            "the conjecture as proved. Another human manuscript in the same argument runs past "
            "1,000 pages. The claim itself is the critical line: the zeta function is zero on "
            "the line whose real part is 1/2, inside the strip from 0 to 1, and it is already "
            "known to vanish at the negative even integers. The guests split the argument into "
            "about 5 or 6 steps. One of them says 99.99 percent of working mathematicians would "
            "not have expected this shape of proof after 150 years of the classical attack."
        ),
        (
            "The season is a stack of claims, and Lean is not the same thing as English. In "
            "September OpenAI posted a Navier-Stokes proof aimed at a millennium problem. In "
            "October it posted 722 generated research manuscripts at once. Days after Riemann, "
            "Anthropic and OpenAI both posted AI proofs they said settle an algebraic version "
            "of P versus NP. Lin Tian, who ran the Lean over a weekend, separates the kernel "
            "from the prose. If you trust the Lean kernel, that chain is correct. The natural-"
            "language line was not checked by a person, and translation errors mean the two "
            "texts do not fully match. On Navier-Stokes he says the version with an external "
            "force was already settled at an earlier moment, which is a narrower claim than "
            "the headline. A proof that checks and a proof a mathematician can learn from are "
            "not the same object."
        ),
        (
            "The benchmark clock is months, not a decade of papers. PutnamBench is contest "
            "problems that must be answered in Lean. It holds more than 600 problems. In "
            "December 2025 the best one-shot system solved 91 of them. The guests say that "
            "ten months later several models can answer the whole set correctly. They date "
            "the formal-math tooling to a 2017 paper and about ten years of work, then a "
            "sudden agent step this year. One model they discuss, which the captions render "
            "as Opus 4.6, is part of that jump. The open question Yiwen keeps returning to "
            "is what happens to the time mathematicians spend once a proof can be written "
            "faster than it can be read."
        ),
    ]
    mental = {
        "name": "Lean kernel × unread English × a ten-month benchmark",
        "components": (
            "Trust the checker, then ask who learned. Seventeen million lines, cut to about "
            "76,000, with six checkers passing, is a different standard from a paper a person "
            "reads. A 1,000-page human manuscript can sit beside it and still not be the "
            "thing that got checked. Translation can be wrong while the kernel is right, so "
            "a headline that says the English conjecture fell can be wider than the formal "
            "statement. PutnamBench going from 91 of 600 in December 2025 to a cleared set "
            "in about ten months is the speed. The split in the field is excitement that "
            "century-old problems moved, versus the fear that nothing was understood."
        ),
        "application": (
            "Private:Anthropic is the lab that posted the Riemann Lean. Private:OpenAI is the "
            "September Navier-Stokes claim and the October pile of 722 manuscripts. GOOGL is "
            "on the tape because Lin Tian works at DeepMind and re-ran the file. None of the "
            "three is a price target. The underwriting question is whether a checked proof "
            "that mathematicians cannot read changes the value of the lab or only the headline."
        ),
    }
    insights = [
        {"view": "A checked file is not yet a paper you can learn from.", "question": "What exactly was posted on November 20?",
         "answer": "About 17 million lines of Lean, later about 76,000, on a 167-year-old conjecture. Six checkers passed an MIT review. A separate human manuscript is past 1,000 pages. The guests do not treat those as the same text."},
        {"view": "The English can be wrong while the kernel is right.", "question": "Why are mathematicians split?",
         "answer": "If the Lean kernel is trusted, that chain holds. Nobody fully checked the natural-language translation. Some are excited that problems stuck for a century moved. Others ask what was learned if the proof cannot be read."},
        {"view": "Contest formalization flipped in ten months.", "question": "What did PutnamBench do?",
         "answer": "More than 600 Lean contest problems. Best one-shot score in December 2025 was 91. The guests say several models can now clear the set. That is the speed they want next to the millennium headlines."},
    ]
    invest = [
        {"ticker": "Private:Anthropic", "company": "Anthropic", "direction": "Long", "confidence": "Low",
         "thesis": "The lab behind the 17-million-line Riemann Lean — low",
         "rationale": "Posted November 20 by Levent Alpoge with Claude. The formal check is the fact. Whether mathematicians learned from it is the open fight."},
        {"ticker": "Private:OpenAI", "company": "OpenAI", "direction": "Long", "confidence": "Low",
         "thesis": "September Navier-Stokes claim and 722 October manuscripts — low",
         "rationale": "Part of the same season, including an algebraic P versus NP claim days after Riemann. The tape separates a checked kernel from a press claim."},
        {"ticker": "GOOGL", "company": "Alphabet", "direction": "Long", "confidence": "Low",
         "thesis": "DeepMind researcher who re-ran the Lean over a weekend — low",
         "rationale": "Lin Tian is the model-and-agent seat on the panel. Not a new Alphabet multiple."},
    ]
    chrono = {"subject": "Riemann Lean · PutnamBench · three guests", "events": [
        {"date": "1859", "event": "Riemann states the hypothesis"},
        {"date": "2017", "event": "Guests date the formal-math paper trail to about this year"},
        {"date": "2025-09", "event": "OpenAI posts a Navier-Stokes proof aimed at a millennium problem"},
        {"date": "2025-10", "event": "OpenAI posts 722 generated manuscripts"},
        {"date": "2025-12", "event": "PutnamBench best one-shot score is 91 of about 600"},
        {"date": "2026-11-20", "event": "Alpoge posts the Claude Riemann Lean, about 17 million lines"},
        {"date": "2026-11-29", "event": "E262 publishes"},
    ]}
    en = en_std(eid, "Silicon Valley 101", "Yiwen", meta, 3,
                ["Private:Anthropic", "Private:OpenAI", "GOOGL"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window SV E262", "youtube-zh")
    zh_meta = dict(meta)
    zh_meta.update(title="E262 Claude证明黎曼猜想背后：AI数学、Lean验证与数学研究",
                   guest="刘抒睿、李远山、Lin Tian",
                   guest_role="斯坦福博士生；圣母大学博士生；Google DeepMind研究员")
    zh = dict(en)
    zh.update({
        "podcast": "硅谷101", "host": "Yiwen", "metadata": zh_meta,
        "conclusion": "11月20日，Anthropic的数学家Levent Alpöge公开了一份和Claude一起完成的黎曼猜想证明。这道题从1859年算起已经167年。公开的是大约1700万行Lean，后来有约7.6万行的精简版，MIT的独立核验里六种证明检查器都通过了。同一季还有9月OpenAI的Navier-Stokes、10月722份手稿，以及几天后两边都声称解决了P=NP的代数版。PutnamBench大约600题，2025年12月最好的一次作答是91题，十个月后嘉宾说已经能做完。",
        "background": "E262，11月29日，大约109分钟。Yiwen请了三位：斯坦福数学与计算机博士生刘抒睿，导师朱歆文；圣母大学数学哲学与逻辑博士生李远山；Google DeepMind研究员Lin Tian，他用一个周末跑了这份Lean。中文人工字幕。争论是：证明能被机器核完，数学家却读不懂的时候，我们学到了什么。",
        "important_facts": [
            "黎曼这次交出来的是文件，不是期刊论文。11月20日公开。猜想从1859年起，关于素数分布，是千禧年问题之一。大约1700万行Lean，社区核过形式化证明，另有约7.6万行精简版。MIT独立核验，六种检查器都通过，所以主持人认为猜想可以被当成已经证明。同一场讨论里还有一份将近1000多页的人类手稿。命题是临界线：zeta函数在实部1/2的那条线上为零，实部0到1的带子里，负偶数上取零是已经知道的。嘉宾把论证拆成大约5到6步。有人说，经过150年的经典打法，99.99%做数学的人不会预料到这种形状的证明。",
            "这一季是一叠声明，Lean和英文不是同一份文本。9月OpenAI公布一份针对千禧年问题的Navier-Stokes证明。10月一次性公开722份生成的研究手稿。黎曼之后几天，Anthropic和OpenAI都公开了声称解决P=NP代数版的证明。Lin Tian把内核和散文分开。如果你相信Lean内核，这条链就是对的。自然语言那条线没有人核完，翻译会出错，两份文本并不完全匹配。他说带外力项的Navier-Stokes在更早的时刻就已经被解决，这比标题窄。能核过的证明，和数学家能从中学到东西的证明，不是同一个对象。",
            "基准的时钟是月，不是十年一篇论文。PutnamBench是必须用Lean作答的竞赛题，600多个问题。2025年12月，最好的一次作答自动解决了91个。嘉宾说十个月后，好几个模型已经能把整套题做对。他们把形式化工具追溯到2017年的论文和将近十年的发展，然后是今年突然出现的agent步骤。字幕里的Opus 4.6是这次跳跃的一部分。Yiwen反复问的是：证明写得比人读得更快以后，数学家的时间会怎么变。",
        ],
        "mental_model": {
            "name": "Lean内核 × 读不懂的英文 × 十个月的基准",
            "components": "先相信检查器，再问谁学会了。1700万行，收成大约7.6万行，六种检查器通过，这和人能读的论文不是一个标准。旁边可以放一份1000页的人类手稿，它仍然不是被核过的那一份。翻译可以错，内核可以对，所以英文标题可以比形式化命题更宽。PutnamBench从2025年12月的91/600，到大约十个月后整套做完，这是速度。领域里的分裂是：上百年的问题动了，令人兴奋；如果什么都没读懂，又令人担心。",
            "application": "Private:Anthropic是发出黎曼Lean的实验室。Private:OpenAI是9月的Navier-Stokes和10月的722份手稿。GOOGL在带子上是因为Lin Tian在DeepMind，并用一个周末重跑了文件。三家都不是目标价。要判断的是，一份数学家读不懂的已核证明，改变的是实验室的价值，还是只改变标题。",
        },
        "key_insights": [
            {"view": "核过的文件还不是一篇能学的论文。", "question": "11月20日到底公开了什么？", "answer": "大约1700万行Lean，后来约7.6万行，针对167年的猜想。六种检查器在MIT核验里通过。另一份人类手稿超过1000页。嘉宾不把它们当成同一份文本。"},
            {"view": "内核可以对，英文可以错。", "question": "数学家为什么分裂？", "answer": "相信Lean内核，这条链就成立。自然语言的翻译没有人完全核过。有人兴奋，因为卡了一个世纪的问题动了。也有人问，读不懂的时候到底学到了什么。"},
            {"view": "竞赛形式化在十个月里翻了过去。", "question": "PutnamBench说明了什么？", "answer": "600多道必须用Lean作答的竞赛题。2025年12月最好的一次是91题。嘉宾说现在有的模型能做完全部。这是他们想放在千禧年标题旁边的速度。"},
        ],
        "golden_quotes": quotes,
        "review_notes": "| v4.10 window 硅谷101 E262",
    })
    pair(eid, en, zh)


def sv263():
    eid = "sv101-ep263"
    quotes = ["已经超过千亿美元", "总额有望超过40亿元", "估值已经达到1900亿美元"]
    check(eid, quotes)
    meta = {
        "episode_number": 263,
        "title": "OceanBase CTO Yang Chuanhui on Databases After Agents",
        "guest": "Yang Chuanhui",
        "guest_role": "CTO, OceanBase",
        "date": "2026-12-01",
        "duration_minutes": 56,
        "youtube_url": "https://www.youtube.com/watch?v=-sd5uRJ3Gv4",
        "links": {"youtube": "https://www.youtube.com/watch?v=-sd5uRJ3Gv4", "apple_podcasts": SV},
    }
    concl = (
        "Yang Chuanhui has built OceanBase inside Ant since about 2010. The database market "
        "already clears more than $100 billion a year. Oracle is still the transaction winner, "
        "at a market value he puts in the hundreds of billions. The AI change is that "
        "applications sit on data plus a model. OceanBase is closing "
        "a first outside round since it started selling in 2020, more than 4 billion yuan from "
        "more than 20 institutions, and a post-money value above 24 billion yuan. In August, "
        "Databricks raised at a $190 billion valuation."
    )
    bg = (
        "E263, Dec 1, about 56 minutes, taped in late November. Yiwen with Yang Chuanhui, CTO "
        "of OceanBase. Manual Chinese captions. On December 1, Hundsun announced it was joining "
        "the round. The host also names Databricks Lakebase and Snowflake buying Crunchy Data "
        "as the US versions of the same collision between transaction and analytics."
    )
    facts = [
        (
            "The old map is two products. OLTP records a trade: an order on a commerce site or "
            "a payment in Alipay has to be concurrent, consistent, and impossible to lose. OLAP "
            "is the report a manager reads the next morning. Yang says Oracle is the transaction "
            "company that won commercially, at a market value of several hundred billion dollars. "
            "Analysis shows up as warehouses and, more recently, lakes. In the US the direct "
            "fight he names is Databricks against Snowflake, with MongoDB in the same enterprise-"
            "data neighborhood. Global database revenue is already above $100 billion a year. "
            "The host asks whether agents make firms spend more on that layer, and where the "
            "money goes."
        ),
        (
            "The architecture flips when the model arrives. Classic IT put the database in the "
            "center and built the application on top. Yang says an AI application is built on "
            "data plus the model. You still need the old processing, and you also have to fold "
            "model ability into the same platform. An agent that compares goods, checks stock, "
            "and places an order also has to read multimodal data and store a context memory. "
            "Those used to live in separate systems. OceanBase started as a distributed database "
            "for Ant payments and is now also building the data-plus-AI substrate. He joined "
            "around 2010 and has stayed on that code."
        ),
        (
            "The round is the China print of the same bet. Taped in late November. On December 1 "
            "Hundsun said it would join Ant OceanBase A1 round. The first outside financing "
            "since commercialization began in 2020 is nearly done, expected above 4 billion yuan, "
            "a record single round for a Chinese database, from more than 20 institutions. "
            "Post-money is expected above 24 billion yuan. The host sets that next to Databricks, "
            "which in August raised at a $190 billion valuation. Her line is that after models "
            "and compute, data is the check investors are writing."
        ),
    ]
    mental = {
        "name": "OLTP versus OLAP × data plus model × a first outside round",
        "components": (
            "Keep the two jobs separate until the buyer forces them together. Transactions "
            "cannot lose a payment. Analysis is a report. Agents need both, plus memory and "
            "multimodal reads, so the old split is what vendors are now gluing. Oracle remains "
            "the transaction giant at several hundred billion dollars of market value. Snowflake "
            "and Databricks are the US analysis pair. A Chinese distributed database that grew "
            "up inside Alipay is raising its first outside money since 2020, above 4 billion "
            "yuan, above 24 billion yuan post-money, in the same season Databricks is marked at "
            "$190 billion."
        ),
        "application": (
            "Private:OceanBase is the round. ORCL is the transaction comparison he actually "
            "sizes. SNOW is the US analytics name on the tape, paired with Private:Databricks "
            "at the $190 billion August mark. The host question is which of them gets the extra "
            "agent spend, not a claim that the China round matches the US mark."
        ),
    }
    insights = [
        {"view": "Two databases, then a model in the middle.", "question": "What changes in the AI stack?",
         "answer": "OLTP books the payment. OLAP writes the report. Yang says applications used to sit on the database and now sit on data plus a model. The processing still has to be there."},
        {"view": "Oracle is still the transaction company he measures.", "question": "Who won the old market?",
         "answer": "He calls Oracle the most successful commercial database, at a market value of several hundred billion dollars. Snowflake and Databricks are the US analysis fight. The whole market already clears more than $100 billion a year."},
        {"view": "The first outside check is the China data round.", "question": "What is OceanBase raising?",
         "answer": "First external round since commercialization in 2020. Above 4 billion yuan, more than 20 institutions, post-money expected above 24 billion yuan. Hundsun joined on December 1. Databricks, in August, was at $190 billion."},
    ]
    invest = [
        {"ticker": "Private:OceanBase", "company": "OceanBase", "direction": "Long", "confidence": "Low",
         "thesis": "First outside round above 4 billion yuan, post-money above 24 billion — low",
         "rationale": "Ant database since about 2010, selling since 2020. The round was nearly done when they taped in late November."},
        {"ticker": "ORCL", "company": "Oracle", "direction": "Long", "confidence": "Low",
         "thesis": "The transaction database he still treats as the commercial winner — low",
         "rationale": "Market value of several hundred billion dollars, in his words. The comparison, not a new target."},
        {"ticker": "SNOW", "company": "Snowflake", "direction": "Long", "confidence": "Low",
         "thesis": "The US analytics name in the same collision as Databricks — low",
         "rationale": "Host notes the Crunchy Data deal and Lakebase as the US version of transaction and analytics meeting."},
    ]
    chrono = {"subject": "OceanBase · OLTP and OLAP · first outside round", "events": [
        {"date": "2010", "event": "Yang joins Ant and starts the OceanBase work"},
        {"date": "2020", "event": "Commercial sales begin; no outside round until this one"},
        {"date": "2026-08", "event": "Databricks raises at a $190 billion valuation"},
        {"date": "2026-11", "event": "Taping, round nearly closed"},
        {"date": "2026-12-01", "event": "Hundsun announces it is joining; E263 publishes"},
    ]}
    en = en_std(eid, "Silicon Valley 101", "Yiwen", meta, 3,
                ["Private:OceanBase", "ORCL", "SNOW"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window SV E263", "youtube-zh")
    zh_meta = dict(meta)
    zh_meta.update(title="E263 数据库如何被Agent重做：对话OceanBase CTO杨传辉",
                   guest="杨传辉", guest_role="OceanBase CTO")
    zh = dict(en)
    zh.update({
        "podcast": "硅谷101", "host": "Yiwen", "metadata": zh_meta,
        "conclusion": "杨传辉大约2010年加入蚂蚁，一直做OceanBase。全球数据库年收入已经超过千亿美元。他的地图仍是OLTP对OLAP：Oracle是交易型里商业上最成功的，市值在几千亿美元；Snowflake和Databricks是美国的分析对手。AI带来的变化是应用建在数据加模型上，不再只建在数据库上。OceanBase自2020年商业化以来的第一轮外部融资接近完成，有望超过40亿元、二十多家机构，投后有望超过240亿元。8月Databricks的估值是1900亿美元。",
        "background": "E263，12月1日，大约56分钟，11月下旬录。Yiwen对话OceanBase CTO杨传辉。中文人工字幕。12月1日恒生电子公告参与这轮。主持人还提到Databricks的Lakebase，以及Snowflake收购Crunchy Data，当作美国那边交易库和分析库撞在一起的版本。",
        "important_facts": [
            "旧地图是两种产品。OLTP记一笔交易：电商下单或支付宝付款，要高并发、一致、不能丢。OLAP是第二天早上给高管的报表。杨说Oracle是商业上最成功的交易型数据库，市值几千亿美元这个量级。分析则表现为数仓，以及近几年的数据湖。他点名的美国直接对手是Databricks和Snowflake，MongoDB也在企业数据这一圈里。全球数据库年收入已经超过千亿美元。主持人问的是，Agent会不会让企业在这一层花更多钱，钱流向谁。",
            "模型到来以后，架构翻过来。传统IT以数据库为中心，应用建在上面。杨说AI应用更多建在数据加模型上。原来的处理能力还要，还得把模型能力融进去。一个会比货、查库存、下单的Agent，还得看懂多模态、记下上下文。这些过去散在不同系统里。OceanBase从蚂蚁支付的分布式数据库长出来，现在也在做数据加AI的底层。他大约2010年加入，一直在这套代码上。",
            "这轮融资是同一笔赌注的中国版本。11月下旬录。12月1日恒生电子公告参与蚂蚁OceanBase的A1轮。2020年启动商业化以来的首次对外融资接近尾声，总额有望超过40亿元，中国数据库单轮新高，二十多家机构。全部完成后投后有望超过240亿元。主持人把它放在8月Databricks 1900亿美元估值旁边。她的判断是，模型和算力之后，数据正在变成新的投资焦点。",
        ],
        "mental_model": {
            "name": "OLTP对OLAP × 数据加模型 × 第一轮外部钱",
            "components": "先把两件事分开，直到买方逼它们合在一起。交易不能丢一笔支付。分析是一张报表。Agent两样都要，还要记忆和多模态，所以旧的分工正在被粘起来。Oracle仍是几千亿美元市值的交易巨头。Snowflake和Databricks是美国的分析一对。一家在支付宝里长出来的分布式数据库，正在拿2020年商业化以来的第一笔外部钱，超过40亿元，投后超过240亿元。同一个季节，Databricks标在1900亿美元。",
            "application": "Private:OceanBase是这轮融资。ORCL是他真正给过量级的交易对照。SNOW是带子上的美国分析名字，和8月1900亿美元的Private:Databricks放在一起。主持人问的是多出来的Agent支出进谁的口袋，不是说中国这一轮等于美国那个估值。",
        },
        "key_insights": [
            {"view": "两种数据库，中间加上模型。", "question": "AI栈里什么变了？", "answer": "OLTP记支付。OLAP出报表。杨说应用过去建在数据库上，现在建在数据加模型上。处理能力本身还得在。"},
            {"view": "Oracle仍是他用来衡量的交易公司。", "question": "旧市场谁赢了？", "answer": "他说Oracle是商业上最成功的数据库，市值几千亿美元。Snowflake和Databricks是美国的分析之争。整个市场年收入已经超过千亿美元。"},
            {"view": "第一笔外部钱是中国的数据轮。", "question": "OceanBase在融什么？", "answer": "2020年商业化后的首次对外融资。超过40亿元，二十多家机构，投后有望超过240亿元。恒生电子12月1日加入。Databricks在8月是1900亿美元。"},
        ],
        "golden_quotes": quotes,
        "review_notes": "| v4.10 window 硅谷101 E263",
    })
    pair(eid, en, zh)


if __name__ == "__main__":
    sv262()
    sv263()
