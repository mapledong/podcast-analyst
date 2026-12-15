#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SV101 E264, ZJ E159, ZJ E160."""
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


def sv264():
    eid = "sv101-ep264"
    quotes = ["就跌到了5万美元以下", "这种可能性在10%-25%之间", "大概是有1000亿美金的一个量"]
    check(eid, quotes)
    meta = {
        "episode_number": 264,
        "title": "AI Safety, Crypto Panic, and a One-to-Two-Year Eval Window",
        "guest": "Luke and Zhang Lu",
        "guest_role": "AI safety researchers; Zhang Lu is managing partner at Fusion Fund",
        "date": "2026-12-07",
        "duration_minutes": 100,
        "youtube_url": "https://www.youtube.com/watch?v=0JDvKMRKRaM",
        "links": {"youtube": "https://www.youtube.com/watch?v=0JDvKMRKRaM", "apple_podcasts": SV},
    }
    concl = (
        "A rumor that AI had partly broken RSA sent bitcoin under $50,000 before anyone could "
        "show the break. What Anthropic actually released at the end of November was four "
        "lattice-cryptography theory papers, still far from a bank cipher. The fear was the "
        "unpublished rest. NSA told national-security systems to speed the move off old crypto. "
        "OpenAI and Anthropic said unreleased models had found weaknesses, and the host says "
        "the three labs have paused that research while NSA weighs a limit. Dario Amodei has "
        "put catastrophic odds at 10 to 25 percent."
    )
    bg = (
        "E264, Dec 7, about 100 minutes. Hongjun. One block was taped in mid-November and "
        "another on December 3. Guests are Luke and Zhang Lu, managing partner of Fusion Fund, "
        "who has worked on AI safety. Manual Chinese captions. They spend the open separating "
        "four meanings of safety: a cipher, a theft, a misaligned model, and a person handing "
        "decisions to an agent. A Binance theft of 6.3 billion is the example of the second. He puts about $100 billion in the oldest wallets, the ones that cannot take an upgrade. NSA wants the move now."
    )
    facts = [
        (
            "The market traded a rumor, then the papers. Bitcoin fell below $50,000 on an "
            "unconfirmed line that AI had partly cracked RSA, with no public detail. At the "
            "end of November Anthropic released four cryptography papers. They are lattice "
            "theory, still theoretical, and the guest says they sit far from practice. What "
            "the market could not price was the work that was not released. NSA then advised "
            "national-security systems to accelerate migration now. OpenAI and Anthropic "
            "disclosed that unpublished models had found cryptographic weaknesses. The host "
            "says NSA is considering limits on model research in that direction, and that the "
            "three companies have already paused it. RSA, the guest adds, is still what banks "
            "and internal red-zone access controls widely use. Scholars he read on the way "
            "over put about $100 billion in the oldest bitcoin wallets, the ones that cannot "
            "be upgraded. Later coins have changed algorithms, and he thinks those are still "
            "safe for now."
        ),
        (
            "Safety is four arguments wearing one word. Anthropic S-1 language, as the host "
            "reads it, admits the technology could bring catastrophic or existential risk to "
            "humanity. Dario Amodei earlier estimate is 10 to 25 percent. That is not the same "
            "claim as a cipher, and not the same as the 6.3 billion Binance theft the host "
            "cites, which may have little to do with a model. It is also not the same as an "
            "agent used against a bank, or a lab alignment team, or someone asking whether a "
            "model could help build a biological weapon. Zhang and Luke start the structured "
            "half by forcing that list, because the tests you build depend on which danger "
            "you meant. A score of 95 on one benchmark does not answer the others."
        ),
        (
            "The eval window is personal, and short. Asked, not for the industry and not for "
            "a company, whether people can still beat models at the safety contest, the guest "
            "says there is 1 to 2 years. Inside that window, people with more experience can "
            "still design strong tests and monitoring if they spend enough time and money. He "
            "thinks that balance can hold if the effort continues. After about two years he "
            "expects the research emphasis to move, because more evaluation work stops paying "
            "for itself. The same conversation treats everyday choice as a second safety "
            "problem: a person might make 1,000 decisions a day and truly make 5. Handing the "
            "rest to an agent saves attention and also gives the agent the diet, the vote, "
            "and the purchase. One aside puts a 5 percent shift in voters as enough to matter."
        ),
    ]
    mental = {
        "name": "Unpublished cipher × four safeties × a two-year eval",
        "components": (
            "Price the paper you can read, and keep a separate line for the paper you cannot. "
            "Four lattice papers did not show a broken RSA. Bitcoin under $50,000 was the "
            "rumor. About $100 billion sits in old wallets that cannot take an upgrade, which "
            "is the narrow crypto exposure the guest will defend. NSA telling national systems "
            "to move, and three labs pausing, is the institutional response to the unpublished "
            "part. Then split the word safety before you fund a test. Catastrophic risk at "
            "10 to 25 percent, a 6.3 billion theft, and a model that picks dinner are not one "
            "product. The eval claim is one person, 1 to 2 years, if the experienced team is "
            "actually funded."
        ),
        "application": (
            "Private:Anthropic is the lab that shipped the four papers and the S-1 sentence. "
            "Private:OpenAI is named next to it on the unpublished weaknesses. Private:Fusion "
            "Fund is Zhang Lu seat. None of this is a bitcoin price. The $50,000 print is "
            "what a rumor did, and the $100 billion is the old-wallet slice, not the chain."
        ),
    }
    insights = [
        {"view": "The traded break was not the paper.", "question": "Why did bitcoin fall under $50,000?",
         "answer": "An unverified line said AI had partly broken RSA. Anthropic four November papers are lattice theory, far from a bank cipher. The scare is the unpublished rest. Old wallets of about $100 billion cannot be upgraded. Later bitcoin, he thinks, still can."},
        {"view": "One word is hiding four tests.", "question": "What does AI safety mean on this tape?",
         "answer": "A cipher, a 6.3 billion theft, a misaligned model, and an agent that makes the 995 decisions you did not. Dario 10 to 25 percent is the catastrophic line in the S-1 discussion. A 95 on one score does not cover the other three."},
        {"view": "Evals have a personal two-year shelf.", "question": "Can people still test the models?",
         "answer": "Speaking only for himself, yes for 1 to 2 years, if experienced people spend real time and money. After about two years he expects the payoff of more tests to fall, and the research focus to move."},
    ]
    invest = [
        {"ticker": "Private:Anthropic", "company": "Anthropic", "direction": "Long", "confidence": "Low",
         "thesis": "Four lattice papers, a pause, and an S-1 that names catastrophic risk — low",
         "rationale": "The released work is theory. The market moved on what was not released. Dario range on the tape is 10 to 25 percent."},
        {"ticker": "Private:OpenAI", "company": "OpenAI", "direction": "Long", "confidence": "Low",
         "thesis": "Named with Anthropic on unpublished models that found crypto weaknesses — low",
         "rationale": "The host says both disclosed that, and that research in the area has been paused while NSA considers a limit."},
        {"ticker": "Private:Fusion Fund", "company": "Fusion Fund", "direction": "Long", "confidence": "Low",
         "thesis": "Zhang Lu is the safety investor in the chair — low",
         "rationale": "Not a round size. She is there to separate the kinds of safety before the tests get built."},
    ]
    chrono = {"subject": "Hongjun · RSA rumor · Fusion Fund", "events": [
        {"date": "2025", "event": "Guests date the start of this safety argument to about 2025"},
        {"date": "2026-11", "event": "Anthropic releases four lattice-cryptography papers"},
        {"date": "2026-11", "event": "Bitcoin trades under $50,000 on an unverified RSA rumor"},
        {"date": "2026-11", "event": "First block of the episode is taped"},
        {"date": "2026-12-03", "event": "Second block is taped"},
        {"date": "2026-12-07", "event": "E264 publishes"},
    ]}
    en = en_std(eid, "Silicon Valley 101", "Hongjun", meta, 3,
                ["Private:Anthropic", "Private:OpenAI", "Private:Fusion Fund"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window SV E264", "youtube-zh")
    zh_meta = dict(meta)
    zh_meta.update(title="E264 密码破译、模型成精与AI安全：Luke和张璐",
                   guest="Luke、张璐", guest_role="AI安全讨论；张璐为Fusion Fund管理合伙人")
    zh = dict(en)
    zh.update({
        "podcast": "硅谷101", "host": "泓君", "metadata": zh_meta,
        "conclusion": "一条未经证实的传闻说AI可能部分破解了RSA，比特币就跌到5万美元以下。Anthropic在11月底真正放出来的是四篇格密码理论论文，离银行密码还远。市场怕的是没放出来的部分。NSA建议国家安全系统立刻加速迁移。OpenAI和Anthropic披露未发布的模型发现了密码弱点，主持人说三家已经暂停这块研究，NSA在考虑限制。招股书里Anthropic承认技术可能带来灾难性或生存性风险，Dario此前的估计是10%到25%。一位嘉宾只代表自己说，评估上还有1到2年窗口。",
        "background": "E264，12月7日，大约100分钟。泓君。一部分11月中旬录，一部分12月3日录。嘉宾是Luke，以及Fusion Fund管理合伙人张璐。中文人工字幕。开场先把安全拆开：密码、盗窃、没对齐的模型，以及把决定交给agent的人。币安63亿盗窃是第二种的例子。",
        "important_facts": [
            "市场交易的是传闻，论文是另一件事。未经证实的说法称AI可能部分破解RSA，比特币跌到5万美元以下，没有人给出细节。11月底Anthropic放出四篇密码学论文，是格密码理论，嘉宾说离现实很远。没法定价的是没发表的那部分。随后NSA建议国家安全系统立刻加速迁移。OpenAI和Anthropic披露，未发布的模型确实发现了密码弱点。主持人说NSA在考虑限制模型在密码学方向的研究，三家公司已经暂停。嘉宾补充，银行系统和内部红区访问，很多仍用RSA。他来的路上读到的学者估算，最早那批无法升级的比特币钱包大约有1000亿美元。后面的币一直在升级算法，他认为那些目前还安全。",
            "安全是一个词盖住四件事。主持人读Anthropic招股书，公司承认技术可能给全人类带来灾难性或生存性风险。Dario Amodei此前的估计是10%到25%。这和密码不是一回事，也和主持人举的币安63亿盗窃不是一回事，后者可能跟模型关系很小。也不是用agent打银行、实验室里的对齐团队、或者有人会不会用AI做生物武器。张璐和Luke把结构化的一半用来先列这张单，因为测什么取决于你怕的是哪一种。一个基准上的95分回答不了另外三种。",
            "评估窗口是个人判断，而且不长。问的是本人，不代表行业、不代表公司：人在安全竞赛里还做得过模型吗。回答是还有1到2年。这个阶段，经验多的人如果投入足够的时间和资源，仍然能设计出好的评估、测试和监控。他认为只要继续投，某种平衡还能维持。大约两年以后，他预计研究重点会转移，因为继续做评估的收益和效率会不成比例。同一段对话把日常选择当成第二种安全：一个人一天可能做1000个决定，真正自己做的只有5个。剩下的交给agent，省的是注意力，交出去的是晚饭、购买和投票。旁边有一句，影响5%的选民就够重要。",
        ],
        "mental_model": {
            "name": "没发表的密码 × 四种安全 × 两年评估",
            "components": "读得见的论文单独定价，读不见的另开一行。四篇格密码论文没有展示一条被打断的RSA。5万美元以下是传闻打出来的。大约1000亿美元在无法升级的旧钱包里，这是嘉宾愿意划出来的窄风险。后面的比特币换过算法。NSA让国家系统迁移，三家实验室暂停，是对未发表部分的机构反应。然后先拆开安全这个词再给测试拨款。10%到25%的灾难概率、63亿的盗窃、一个替你选餐馆的模型，不是同一个产品。评估的说法是一个人、1到2年、而且有经验的团队真的拿到预算。",
            "application": "Private:Anthropic是发出四篇论文、也在招股书里写下灾难风险的实验室。Private:OpenAI和它一起被点名，说未发布模型发现了密码弱点。Private:Fusion Fund是张璐的位置。这些都不是比特币的价格。5万美元是传闻做成的，1000亿是旧钱包那一片，不是整条链。",
        },
        "key_insights": [
            {"view": "被交易的破解不是那篇论文。", "question": "比特币为什么跌破5万美元？", "answer": "未经证实的说法称AI部分破解了RSA。Anthropic 11月的四篇论文是格密码理论，离银行密码很远。怕的是没发表的部分。大约1000亿美元的旧钱包无法升级。他认为后面的比特币目前还安全。"},
            {"view": "一个词盖住四种测试。", "question": "这期说的AI安全是什么？", "answer": "密码、63亿的盗窃、没对齐的模型，以及替你做掉995个决定的agent。Dario的10%到25%是招股书讨论里的灾难线。一个分数上的95分盖不住另外三种。"},
            {"view": "评估有一个个人的两年货架期。", "question": "人还测得过模型吗？", "answer": "只代表他本人：1到2年可以，如果有经验的人真的花时间和钱。大约两年后，他预计更多测试的回报会下降，研究重点会挪走。"},
        ],
        "golden_quotes": quotes,
        "review_notes": "| v4.10 window 硅谷101 E264",
    })
    pair(eid, en, zh)


def zj159():
    eid = "zj-ep159"
    quotes = ["恐怕确实会是这样了", "我会尽我的全力阻止那一天的发生", "700多篇由内部模型生成的数学研究手稿"]
    check(eid, quotes)
    meta = {
        "episode_number": 159,
        "title": "Fields Medalist Deng Yu on the Last Purely Human Prize",
        "guest": "Deng Yu",
        "guest_role": "Mathematician, 2026 Fields Medalist",
        "date": "2026-11-30",
        "duration_minutes": 197,
        "youtube_url": "https://www.youtube.com/watch?v=WYq7e40YvRQ",
        "links": {
            "youtube": "https://www.youtube.com/watch?v=WYq7e40YvRQ",
            "apple_podcasts": ZJ,
            "xiaoyuzhou": "https://www.xiaoyuzhoufm.com/episode/6b0b07524f8498e1dc57b4d1",
        },
    }
    concl = (
        "Deng Yu received the Fields Medal on July 23, 2026, and sat for this interview in "
        "Chicago. In January, when people called this class the last purely human medal, he "
        "did not believe it. By the taping he is afraid they are right. The turn was "
        "May, a short number-theory proof against a unit-distance conjecture. Five months "
        "later, models were on problems he thought might stay closed for decades. He still "
        "calls AI a tool. On September 11, 25 Fields medalists signed a statement on how AI "
        "companies release math. On October 6 OpenAI released more than 700 generated manuscripts."
    )
    bg = (
        "E159, Nov 30, about 197 minutes, recorded in Chicago. Zhang Xiaojun with Deng Yu. "
        "Manual Chinese captions. He heard he would receive the medal in January and collected "
        "it in Philadelphia with Wang Hong and others on July 23. He has been in Chicago two "
        "years. Earlier stops on the tape include MIT, where he was an undergraduate, and "
        "Princeton. The novel in his hands is a science-fiction title. The wechat name Sayaka "
        "is a character from a manga. Those are color. The argument is the medal, the May "
        "shock, and the September letter."
    )
    facts = [
        (
            "The calendar is the point. Notified in January 2026. Medal on July 23. At the "
            "start of the year the line that this might be the last purely human Fields class "
            "was, to him, a guess. He did not buy it. Mathematicians, he says, only began to "
            "take the models seriously around May, when a short proof with deep number-theory "
            "ideas refuted a unit-distance conjecture. Many people he knows started paying "
            "attention then. Almost nobody, including him, thought that five months later the "
            "same systems would be attempting problems humans had treated as closed for "
            "decades. Two or three years ago he did not believe this pace. Even in May he "
            "thought it would arrive, but not this fast. By July and August some fields still "
            "looked safe. He thought the gap between fields might be a year or half a year. "
            "He underestimated the speed. Half a year sooner would not, he says, have been a "
            "different fact. Four years out he can still imagine a purely human medal, then a "
            "mixed one, then a machine."
        ),
        (
            "He will use the tool and he will not surrender the job. In 2026, AI, for him, remains an "
            "instrument. Technical chores that used to be done by hand can move to the model "
            "if it is strong enough, so that people can chase deeper questions. The future he "
            "rejects is one in which people stop thinking and hand every problem over. He says "
            "he does not know what that day would look like, and that he will do everything he "
            "can to stop it. He feels the urgency. Math is where the jump after coding showed "
            "up, for reasons he states as training facts. Post-training needs a clear reward: "
            "a proof is right or wrong, and that standard can be checked mechanically once the "
            "argument is formalized in Lean or another proof language. Math also has a large "
            "body of hard problems and literature to train on. Both conditions hold."
        ),
        (
            "The letter is about conduct, not about banning the tool. On September 11, 2026, "
            "25 Fields medalists including Deng signed as the first names on a statement, "
            "Artificial Intelligence in Mathematics: A Serious Misalignment. The trigger he "
            "describes is an AI-company claim of a Navier-Stokes singularity proof in the case "
            "with an external force. Other medalists contacted him. The objection is the way "
            "the result was released, which they did not think was fully appropriate, and the "
            "same objection covers the October method of dropping several hundred papers at "
            "once. Part of the statement aims at one company specific acts. He is explicit "
            "that the letter is not a demand to keep AI out of mathematics. He and people he "
            "knows want the tool. They want the release practice changed. On October 6 OpenAI "
            "published more than 700 manuscripts generated by an internal model, covering more "
            "than 300 problems and more than 300 sets of results, and the mathematical "
            "community argued hard. He will not say formalization removes 100 percent of doubt."
        ),
    ]
    mental = {
        "name": "May shock × tool not substitute × a letter about the dump",
        "components": (
            "Date the belief change. January was a guess he rejected. May was a short, deep "
            "proof against a unit-distance conjecture, and that is when mathematicians he "
            "respects started watching. Five months later the same systems were on problems "
            "he had filed as decades away. A Kerr stability result that would have been "
            "Fields-level in a quiet year can now be overshadowed, which is the status shock, "
            "not a claim that the human proof got worse. Use the model for the technical "
            "chore because math has a mechanical right-or-wrong and a large literature. Do "
            "not hand it the question. The September 11 letter, 25 medalists, is aimed at how "
            "a Navier-Stokes claim and an October 6 drop of more than 700 manuscripts were "
            "published. It is not a ban. A formal proof still does not, in his mouth, erase "
            "every doubt. Four years out he can imagine a mixed medal. The class after that "
            "may not be mixed. The Philadelphia ceremony on July 23, with Wang Hong and the "
            "others, is the human event sitting in the middle of that calendar. Chicago is "
            "two years of ordinary life around it. MIT as an undergraduate and Princeton "
            "afterward are the training path, not the argument. What changed is the five "
            "months from a unit-distance proof to millennium-scale attempts. A medalist who "
            "still wants the tool, and who will fight the day people stop thinking, is a "
            "different position from a ban. The letter asks for a release a working "
            "mathematician can read, not for the lab to shut the model off. July 23 in "
            "Philadelphia is the human date in the middle of that calendar."
        ),
        "application": (
            "Private:OpenAI is the lab named on the October 6 release of more than 700 "
            "manuscripts. The September letter is about company conduct around a Navier-Stokes "
            "claim and that dump. There is no price, no round, and no second listed firm on "
            "this tape. The investment content is the pace: a Fields medalist moved from "
            "disbelief in January to afraid they are the last purely human class by November, "
            "and he plans to spend the tool on harder questions rather than quit the subject."
        ),
    }
    insights = [
        {"view": "January was a guess. May was the evidence.", "question": "When did he start believing the last-human line?",
         "answer": "Not in January, when he was told about the medal and heard the line. Around May a short number-theory proof knocked down a unit-distance conjecture, and people he knows began to watch. Five months later the models were on problems he thought might stay shut for decades. He had not believed this two or three years ago, and even in May he did not expect this speed. Half a year earlier would not, he says, have been a different fact. A Kerr-black-hole stability proof by Peter Hintz, under a large angular-momentum assumption, would have been medal-level in a quieter year and can now be overshadowed. That is the status change he is sitting in, between the January call and the July 23 ceremony in Philadelphia. The four-year picture he will actually say out loud is modest. There may still be a purely human medal next time. He expects a human-plus-machine medal in the mix. The class after that may be the machine. Chicago, two years of ordinary life, and the MIT and Princeton years are the path that made the human medal. They are not, on this tape, a shelter from the five-month jump."},
        {"view": "The tool is allowed. The surrender is not.", "question": "What will he try to stop?",
         "answer": "A day when people give up their own thinking and hand every problem to a model. He does not know what that day looks like. He says he will do everything he can to prevent it. The same mouth calls AI a tool that can take the technical chore so a person can chase a deeper question. Math moved after coding because a proof is checkable and the literature is large. A list of 1,000 questions is useful only if someone still decides which 10 follow from each one. Formal Lean is the mechanical half of that reward. It does not, in his account, pick the next question. The person who still knows which ten questions matter is the job he is refusing to automate."},
        {"view": "The letter attacks the release, not the mathematics.", "question": "What did 25 medalists sign on September 11?",
         "answer": "A statement on a serious misalignment between AI companies and mathematicians. The occasions are a Navier-Stokes singularity claim with an external force, and the October 6 OpenAI drop of more than 700 generated manuscripts on more than 300 problems. He says they are not against using AI in math. They are against specific ways of publishing. Formalization does not, for him, remove every remaining doubt. Part of the letter is aimed at one company acts, and the October pile is the example he will discuss in detail. A view he had just seen, and had not read carefully, says a major result should not be sat on. His side still thinks the form of a dump matters if you are going to call the work major science. The medal on July 23 does not, in this telling, freeze the subject. It marks the last moment he is willing to call purely human without a further fight."},
    ]
    invest = [
        {"ticker": "Private:OpenAI", "company": "OpenAI", "direction": "Long", "confidence": "Low",
         "thesis": "Named on the October 6 drop of more than 700 math manuscripts — low",
         "rationale": "Deng objection is the form of the release, not a ban on the tool. No valuation is discussed."},
    ]
    chrono = {"subject": "Deng Yu · Fields 2026 · September letter", "events": [
        {"date": "2018", "event": "An earlier mathematical life he dates on the tape, before the medal"},
        {"date": "2024", "event": "About two years in Chicago by the time of the interview"},
        {"date": "2026-01", "event": "Learns he will receive the Fields Medal; rejects the last-human guess"},
        {"date": "2026-05", "event": "A short number-theory proof against a unit-distance conjecture changes his watch"},
        {"date": "2026-07-23", "event": "Receives the medal in Philadelphia"},
        {"date": "2026-09-11", "event": "Signs with 24 other medalists on the misalignment statement"},
        {"date": "2026-10-06", "event": "OpenAI publishes more than 700 generated manuscripts"},
        {"date": "2026-11-30", "event": "E159 publishes"},
    ]}
    en = en_std(eid, "Zhang Xiaojun Podcast", "Zhang Xiaojun", meta, 3,
                ["Private:OpenAI", "Fields Medal", "Lean"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window ZJ E159", "youtube-zh")
    zh_meta = dict(meta)
    zh_meta.update(title="E159 邓煜：你会是最后的纯人类菲尔兹奖得主吗",
                   guest="邓煜", guest_role="2026年菲尔兹奖得主")
    zh = dict(en)
    zh.update({
        "podcast": "张小珺商业访谈录", "host": "张小珺", "metadata": zh_meta,
        "conclusion": "邓煜2026年7月23日拿到菲尔兹奖，这期在芝加哥录。1月有人说这一届可能是最后的纯人类获奖者，他不信。录的时候他说恐怕确实会是这样。转折在5月，一份很短、用了深刻数论的证明否定了单位距离猜想。五个月后，模型在做他以为几十年都打不开的问题。他仍把AI当工具，也说会尽全力阻止人把全部思考交出去的那一天。9月11日，包括他在内的25位菲尔兹奖得主作为首批签署人，发表了关于AI公司与数学共同体严重错位的声明。10月6日OpenAI放出700多篇内部模型生成的手稿，涉及300多个问题。",
        "background": "E159，11月30日，大约197分钟，芝加哥。张小珺对话邓煜。中文人工字幕。他1月接到获奖消息，7月23日在费城和王虹等人领奖。在芝加哥两年。带子里还提到他在MIT读本科，以及普林斯顿。手里的小说是科幻，微信名Sayaka来自漫画。这些是颜色。主线是奖、5月的冲击，和9月的信。",
        "important_facts": [
            "日历就是论点。2026年1月接到通知，7月23日领奖。年初说这一届可能是最后的纯人类菲尔兹奖，对他是猜测，他不买。他说数学家大概从5月才开始认真看待模型，当时一份很短、用了深刻数论想法的证明否定了单位距离猜想。他认识的很多人从那时开始关注。包括他自己，几乎没有人想到五个月后，同样的系统会去做人类觉得几十年都没法做的问题。两三年前他不相信这个速度。即便在5月，他觉得会来，但没想到这么快。到七八月，有些领域看起来还安全。他当时觉得领域之间也许差一年或半年。他低估了速度，现在说早半年也不会是另一件事实。Peter Hintz在任意大角动量假设下证明克尔黑洞稳定性，如果确认，放在过去是菲尔兹级别。他不知道四年后什么样。也许还有纯人的奖。他预计会有人机一起的奖，再过四年可能就是人机。",
            "他会用工具，不会把工作交出去。对他来说AI始终是工具。原来要手做的繁杂技术活，模型够强就可以交出去，人去追更深的问题。他拒绝的未来是人停止思考、把每个问题都交出去。他不知道那一天什么样，但会尽全力阻止。他有紧迫感。数学是编程之后跳起来的地方，原因被他说成训练事实。后训练需要明确的奖励：证明对或错，形式化成Lean或其他证明语言之后可以用机械标准核。数学也有大量难题和文献可以当训练数据。两个条件都在。他说可以把问题列成大约1000个具体问题，再问哪些才是人仍然需要在乎的，而一个好问题至少应该再引出10个。",
            "这封信针对的是发布方式，不是禁用工具。2026年9月11日，包括邓煜在内的25位菲尔兹奖得主作为最初签署人，发表声明《人工智能在数学中的严重错位》。他描述的导火索是一家AI公司声称证明了带外力项的Navier-Stokes奇点形成。其他获奖者联系他。反对的是发布方式，他们认为不够妥当，同样的反对也覆盖10月一次丢出几百篇论文的做法。声明有一部分针对某一家公司的具体行为。他明确说，信不是要求把AI赶出数学。他和认识的人希望用这个工具，也希望发布习惯改掉。10月6日OpenAI发布700多篇内部模型生成的手稿，300多个问题、300多组结果，数学界争论很大。他刚看到一种观点，还没细读，认为重大结果不该压着不发。他这一边认为，如果你把它叫做重大科学，发布的形式仍然重要。他不会说形式化能100%排除所有问题。",
        ],
        "mental_model": {
            "name": "5月的冲击 × 工具不是替代 × 一封关于发布的信",
            "components": "把信念变化标上日期。1月是他拒绝的猜测。5月是一份短而深的证明打掉了单位距离猜想，他尊重的数学家开始看。五个月后，同样的系统出现在他归档成几十年之外的问题上。一份在安静年份会是菲尔兹级别的克尔稳定性证明，现在可能被盖住。这是地位冲击，不是说那份人类证明变差了。把技术活交给模型，因为数学有机械的对错和一大批文献。不要把问题本身交出去。9月11日的信，25位获奖者，针对的是一份Navier-Stokes声明和10月6日700多篇手稿的发布方式。不是禁令。形式化证明在他嘴里也不能擦掉每一个疑问。四年后他可以想象一个混合的奖。再下一届也许不再混合。",
            "application": "Private:OpenAI是10月6日700多篇手稿上被点名的实验室。9月的信针对的是一家公司围绕Navier-Stokes声明和这次发布的做法。这期没有价格、没有轮次、没有第二家上市公司。投资上能带走的是速度：一位菲尔兹奖得主从1月的不信，到11月担心他们是最后的纯人类一届，并打算把工具用在更难的问题上，而不是退出这个学科。",
        },
        "key_insights": [
            {"view": "1月是猜测。5月才是证据。", "question": "他什么时候开始相信最后一届纯人类？", "answer": "不是1月，那时他接到获奖消息，也听到这句话。大约5月，一份数论证明打掉了单位距离猜想，他认识的人开始看。五个月后，模型在做他以为可能几十年都关闭的问题。两三年前他不信，5月也没想到这个速度。他说早半年并不会是另一件事实。"},
            {"view": "工具可以用。交出思考不行。", "question": "他要阻止的是什么？", "answer": "人放弃自己的思考、把每个问题交给模型的那一天。他不知道那一天什么样。他说会尽全力阻止。同一张嘴把AI叫做工具，用来接技术活，让人去追更深的问题。数学在编程之后跳起来，是因为证明可以核、文献又多。1000个问题有用，只是因为还得有人决定每一个再引出哪10个。"},
            {"view": "信打的是发布，不是数学本身。", "question": "9月11日25位获奖者签了什么？", "answer": "一份关于AI公司与数学家严重错位的声明。场合是带外力项的Navier-Stokes奇点声明，以及10月6日OpenAI一次放出700多篇、300多个问题的手稿。他说他们并不反对在数学里用AI。他们反对某些具体的发表方式。对他来说，形式化也不能去掉剩下的每一个疑问。"},
        ],
        "golden_quotes": quotes,
        "review_notes": "| v4.10 window 张小珺 E159",
    })
    pair(eid, en, zh)


def zj160():
    eid = "zj-ep160"
    quotes = ["第一笔钱是2000万美金", "他们投资了1500万美金", "筹集的目标是大概1亿美金左右"]
    check(eid, quotes)
    meta = {
        "episode_number": 160,
        "title": "Qi Junyuan on Today AI, a Second Company, and Personal AI",
        "guest": "Qi Junyuan",
        "guest_role": "Founder, Today AI; previously Teambition, Alibaba, ByteDance",
        "date": "2026-12-11",
        "duration_minutes": 272,
        "youtube_url": "https://www.youtube.com/watch?v=97336cNvnwQ",
        "links": {
            "youtube": "https://www.youtube.com/watch?v=97336cNvnwQ",
            "apple_podcasts": ZJ,
            "xiaoyuzhou": "https://www.xiaoyuzhoufm.com/episode/6b1ac8891cf81347ed8c0e05",
        },
    }
    concl = (
        "Qi Junyuan is on his second company, Today AI, after Teambition, Alibaba, and "
        "ByteDance. He left quietly, because ByteDance cares about press, and started Today "
        "around the Spring Festival on $20 million from IDG. "
        "A second round around March or April was Source Code at $15 million, with Sequoia and "
        "IDG at $10 million each. The model round aims at about $100 million. The product is "
        "a personal AI tied to the phone, the computer, and what a person wears. His cofounder "
        "calls it a recommender at semantic scale, not a few hundred thousand tags."
    )
    bg = (
        "E160, Dec 11, about 272 minutes. Zhang Xiaojun with Qi Junyuan, the first long "
        "interview since he left ByteDance and stayed quiet for about half a year. Manual "
        "Chinese captions, with timestamps mixed into the file. Fifteen years ago he was the "
        "young CEO. Teambition was built and sold. He then spent six years across Alibaba and "
        "ByteDance, about four of them locked at Alibaba. He also races. The sea and a missed "
        "corner are his metaphors for paying attention to the thing itself. Red on the tape "
        "is Xiao Hong, founder of Manus."
    )
    facts = [
        (
            "The money is staged on purpose. Teambition first angel check, as he remembers "
            "it, was 2.5 million yuan. He says 1 million yuan was the common number, so his "
            "was large, and the investor was not a professional fund in the later sense. IDG "
            "has been with him since he was a student. After ByteDance he talked to old "
            "investors and took IDG only, $20 million, around the Spring Festival, to prove "
            "the product architecture could run and was useful. He did not shop the round. "
            "ByteDance cares about PR, and a wide process would have spread the news. He also "
            "does not raise for a feeling of safety. He raises for the uses he can already "
            "name. The second round, around March or April, was not a new hunt. Old investors "
            "from the first conversations still wanted in, and he had no reason to refuse. "
            "Source Code led with $15 million. Sequoia and IDG each put in $10 million. A "
            "newer model round is closing. The target is about $100 million, and he says they "
            "may raise more, because the product needs a model breakthrough and models cost "
            "money. Some old investors told him the job was too big for a startup. He picked "
            "the ones who believed the problem, not only the founder."
        ),
        (
            "The product reads devices a person already has. Phone, computer, watch, ring. "
            "Together they are supposed to show what matters and what is a mess, then help. "
            "When that showed up in experiments they called it Personal AI. A founder gets a "
            "work assistant. A health worry gets an advisor. A new parent gets a childcare "
            "advisor. An investor gets an investing assistant. The cofounder, from day one, "
            "called it a recommender. The old engine used on the order of 10,000 to 100,000 "
            "tags and served fixed content. This one describes a person in semantic parameters "
            "and can generate the help. Xiao Hong told him a product shell has to catch what "
            "spills out of the next model. Qi thinks this category can, because many people "
            "are still feeling for the shape."
        ),
        (
            "Trust and interest both run out. Neither binding, he says, gets everything a "
            "person has. Trust is not unconditional. Interest has a floor. A shared aim lasts "
            "longer, which is why he wanted investors who believed the problem. He does not "
            "want to ship at 70 or 80. On a corner, 50 percent of the brake, taken on time, "
            "is faster than a full stomp. He locked about 4 years at Alibaba. 2018 and 2019 "
            "are the hard turn inside the 2012 to 2019 stretch. He started thinking about "
            "Today in 2025 and talked to ByteDance around mid-year."
        ),
    ]
    mental = {
        "name": "Staged checks × an OS portrait × a shared aim",
        "components": (
            "Raise what the next proof costs, not a pile for comfort. $20 million from one "
            "old investor was enough to show the architecture ran. $15 million plus two $10 "
            "million checks followed because those investors already believed it. About $100 "
            "million is the model round, and it may be larger, because a model breakthrough "
            "is now the missing piece. The product reads the phone, the computer, and the "
            "things a person wears, then helps in a way that is different for a founder, a "
            "patient, a parent, and an investor. Tags in the tens or hundreds of thousands "
            "were the old portrait. Semantic scale is the claim. Any kind of firm can attempt "
            "it. The filter is whether they assembled the resources. Trust and interest stop. "
            "A shared aim is the binding he thinks lasts. A product shell, in Xiao Hong "
            "line, is there to catch what the next model spills. The Teambition check he "
            "remembers, 2.5 million yuan against a common 1 million, is the same habit at "
            "a smaller size: take a large-for-the-moment check from someone who is not yet "
            "a professional fund, and spend it on a product you can already describe. IDG "
            "has been that person since he was a student, which is why the first Today "
            "check could be one firm and still be enough to start. A wide process was not "
            "available anyway. ByteDance cared about the press, and he had agreed to leave "
            "quietly. The second round existed because those same people were still in the "
            "room from the first conversations, not because he opened a new book."
        ),
        "application": (
            "Private:Today AI is the company: $20 million, then $35 million across three "
            "checks, then a model round aimed at about $100 million. Private:ByteDance is "
            "the employer he left quietly. BABA is the four-year lock earlier in the career, "
            "not a new position. The underwriting question is whether a personal AI built "
            "from the devices people already wear can catch the next model spill before a "
            "lab or an incumbent does the same job with more compute."
        ),
    }
    insights = [
        {"view": "The rounds match a job, not a feeling of safety.", "question": "How is Today AI financed?",
         "answer": "$20 million from IDG around the Spring Festival, one investor, because a wide process would have leaked a ByteDance exit. Then about March or April, Source Code led with $15 million and Sequoia and IDG put in $10 million each. The model round aims at about $100 million and may be larger. He says he raises for uses he can name. Some old investors thought the job was too big for a startup. He took the ones who believed the problem. The earlier Teambition angel, 2.5 million yuan, sat next to 1 million yuan checks he calls common. The investor then was not a fund in the later sense. The pattern is the same: one check, a job he can describe, and no pile raised for comfort. He talked to ByteDance around the middle of 2025 and kept the exit quiet for about half a year before this interview."},
        {"view": "The portrait comes from devices the person already wears.", "question": "What is the product?",
         "answer": "Agentic models joined to the phone, the computer, a watch, a ring. The picture of the person is supposed to show what matters and what is a mess. The same system becomes a work assistant, a health advisor, a childcare advisor, or an investing assistant. His cofounder calls it a new recommender: not tens or hundreds of thousands of tags, but a semantic description, and generated help rather than only retrieved content. He did not start from that analogy. The cofounder did, on day one. Experiments are what renamed the work Personal AI, after the devices produced a picture deep enough to act on. Two people are not supposed to receive the same assistant. The feature is that the system adapts, not that it has one demo. Big labs, model labs, hardware firms, and the incumbents he just left will all try once the shape is obvious. He told the team the label does not matter. A startup, a model lab, a hardware firm, or an old giant is the same test: did they raise what the job needs, did they explore, and are they actually doing it. He does not want the team to begin from the sentence that they are a startup and must therefore hunt for a startup-shaped slice of the problem. That is the whole test, full stop."},
        {"view": "The label of the firm is not the work.", "question": "Why can a startup attempt personal AI?",
         "answer": "Labs, hardware firms, and incumbents will all try once the shape is clear. He told the team not to start from we are a startup. Start from what the job needs, and whether they have it. Xiao Hong told him a product shell has to catch what spills from the next model. That spill is a window. Trust and interest both stop. A shared aim, he says, is the bond that does not. A corner in a race is the same rule at a smaller scale. Fifty percent of the brake, taken on time, is faster than stomping it. He does not want a 70 or an 80. Four years at Alibaba, inside a habit of three or four, and the hard turn he dates to 2018 and 2019, are the earlier version of staying on the thing itself. The sea in the open of the episode does not negotiate. Attention goes to the water."},
    ]
    invest = [
        {"ticker": "Private:Today AI", "company": "Today AI", "direction": "Long", "confidence": "Low",
         "thesis": "$20 million, then $35 million, then a model round near $100 million — low",
         "rationale": "IDG first, then Source Code, Sequoia, and IDG again. The product is a personal AI read off devices people already use. No revenue figure is on the tape."},
        {"ticker": "Private:ByteDance", "company": "ByteDance", "direction": "Long", "confidence": "Low",
         "thesis": "The employer he left quietly because a loud round would have been a press problem — low",
         "rationale": "Six years across Alibaba and ByteDance sit behind the second company. Not a new buy case."},
        {"ticker": "BABA", "company": "Alibaba", "direction": "Long", "confidence": "Low",
         "thesis": "About four years of a three-to-four-year lock, earlier than Today — low",
         "rationale": "Career context. The 2018 and 2019 turn is his, not a 2026 Alibaba thesis."},
    ]
    chrono = {"subject": "Qi Junyuan · Teambition · Today AI", "events": [
        {"date": "2011", "event": "Teambition angel round he remembers at 2.5 million yuan"},
        {"date": "2012", "event": "Graduates; the company is already underway"},
        {"date": "2012", "event": "Start of a seven-year stretch through 2019"},
        {"date": "2018", "event": "He marks 2018 and 2019 as the hard turn"},
        {"date": "2025", "event": "Starts thinking about the new company; talks to ByteDance mid-year"},
        {"date": "2026-02", "event": "Starts Today around the Spring Festival on $20 million from IDG"},
        {"date": "2026-04", "event": "Second round: Source Code $15 million, Sequoia and IDG $10 million each"},
        {"date": "2026-12-11", "event": "E160 publishes, first long interview since the quiet exit"},
    ]}
    en = en_std(eid, "Zhang Xiaojun Podcast", "Zhang Xiaojun", meta, 3,
                ["Private:Today AI", "Private:ByteDance", "BABA"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window ZJ E160", "youtube-zh")
    zh_meta = dict(meta)
    zh_meta.update(title="E160 齐俊元：Today AI、个人AI与第二家公司",
                   guest="齐俊元", guest_role="Today AI创始人；此前Teambition、阿里、字节")
    zh = dict(en)
    zh.update({
        "podcast": "张小珺商业访谈录", "host": "张小珺", "metadata": zh_meta,
        "conclusion": "齐俊元在做第二家公司Today AI。前面是Teambition、阿里和字节。Teambition那笔天使他记得是250万元，而他说当时常见的是100万。他离开字节时刻意安静，因为字节在意舆论，春节前后用IDG的2000万美元把Today开起来。IDG在他学生时代就投过他。大约三四月的第二轮由五源领投1500万美元，红杉和IDG各1000万。正在关的模型轮目标大约1亿美元，可能更多。产品是绑在人已经在用的操作系统上的个人AI。联合创始人把它看成推荐引擎的下一版，用语义而不是几万到几十万个标签。Manus的肖弘跟他说，产品壳要接住下一代模型溢出来的能力。",
        "background": "E160，12月11日，大约272分钟。张小珺对话齐俊元，这是他离开字节、低调大约半年后的第一次长访谈。中文字幕，文件里夹着时间轴。十五年前他是那个年轻CEO。Teambition做出来并卖掉。然后在阿里和字节一共大约六年，其中阿里锁定了大约四年。他也赛车。海和没过好的弯，是他把注意力放回事情本身的比喻。带子上的Red是Manus创始人肖弘。",
        "important_facts": [
            "钱是按阶段拿的。Teambition第一笔天使，他记得是250万元。他说100万人民币当时很常见，所以他这笔偏大，投资人也还不是后来那种职业基金。IDG从他学生时代就在。离开字节后他找老投资人，只拿了IDG的2000万美元，春节左右启动，用来证明产品架构能跑、而且有用。他没有广撒网。字节非常在意PR，接触太多投资人消息就会满天飞。他也不为安全感融资，只为已经想清楚的用途融资。第二轮大约在三四月，不是新找的。第一轮里聊过的老投资人仍然想进，他没有拒绝的理由。五源领投1500万美元，红杉和IDG各1000万。更新的模型轮正在关。目标大约1亿美元，他说可能融得更多，因为要把产品做好需要模型上的突破，而模型花钱。有的老投资人觉得这件事太大，创业公司做不了。他选的是相信问题本身的人，不只是相信他。",
            "产品把操作系统当成传感器。他要把agent模型的能力和人已经在用的系统接在一起：手机、电脑，以及戴在身上的手表、戒指这种更小的系统。合在一起，会形成对这个人很深的了解。系统应该据此看见什么重要、什么急、什么是麻烦，然后帮忙。实验里这个结果一出现，他们就把它叫做Personal AI。同一套系统服务两个人的方式完全不同。创业者得到工作助理。担心健康的人得到健康顾问。新手父母得到育儿顾问。做投资的人得到投资助理。推荐引擎的类比不是他先用的，是联合创始人从第一天就这么看。旧引擎用上万或几十万个标签，提供确定的内容。这一版在语义尺度上描述一个人，参数量很大，更接近个体而不是一个相似桶，而且能生成帮助，不只是检索。大厂、模型公司、硬件公司都会做。他说标签不重要。重要的是想做的人有没有为这件事筹到该有的方式、做了足够的探索、并且真的在干。他跟团队说，不要从我们是创业公司所以要找创业公司的切法开始。肖弘跟他说，产品壳要接住模型之后溢出来的能力，溢出来的那段是窗口。齐认为个人AI接得住，因为这个品类本来就是很多人一起在探索。",
            "信任和利益都会用完。他说用信任绑人有用，用利益绑人也有用，两者都有边界。人不会为其中任何一件倾其所有。信任到不了无条件。利益有一条不愿跨的底线。共同的目标可以让人投入更多、更久。这就是他要找相信问题的投资人的原因。同样的口味出现在他对工作的说法里。他不想停在70分或80分。赛车过弯不是一脚跺死刹车。百分之五十的刹车，踩在时候上，反而更快。他在阿里锁定了大约四年，而习惯常常是三到四年。2012到2019的七年不是一条直线，2018和2019是他标成硬转弯的年份。他2025年开始想这家新公司，年中和字节谈过，离开时刻意保持安静。节目开头的海不会跟你商量。注意力在水上，不在别人会给这次骑行打的分上。",
        ],
        "mental_model": {
            "name": "分段的钱 × 操作系统画像 × 共同目标",
            "components": "下一份证明要多少钱，就融多少，不为舒服堆一堆。一位老投资人的2000万美元，够用来证明架构能跑。接着是1500万加两笔1000万，因为那些人已经相信。大约1亿美元是模型轮，可能更大，因为缺的是模型上的突破。产品读的是手机、电脑和人戴在身上的东西，然后对创业者、病人、父母和投资人给出不同的帮助。几万到几十万个标签是旧画像。语义尺度是这次的说法。任何一种公司都可以试。过滤器是他们有没有把资源配齐。信任会停，利益会停。共同的目标是他认为能持续的那种绑定。产品壳，按肖弘的说法，是用来接住下一代模型溢出来的东西。",
            "application": "Private:Today AI是这家公司：2000万，然后三家合计3500万，然后一轮目标大约1亿美元的模型融资。Private:ByteDance是他安静离开的雇主。BABA是更早大约四年的锁定，不是一个新仓位。要判断的是，一个从人已经戴着的设备上读出来的个人AI，能不能在实验室或大厂用更多算力做同一件事之前，接住下一次模型溢出。",
        },
        "key_insights": [
            {"view": "轮次对准一件事，不是对准安全感。", "question": "Today AI的钱是怎么来的？", "answer": "春节前后IDG的2000万美元，只此一家，因为广找投资人会把字节的离职消息传开。大约三四月，五源领投1500万，红杉和IDG各1000万。模型轮目标大约1亿美元，可能更大。他说只为说得清用途的钱。有的老投资人觉得这件事对创业公司太大。他拿的是相信问题的那些人。"},
            {"view": "画像来自人已经戴着的设备。", "question": "产品是什么？", "answer": "Agent模型和手机、电脑、手表、戒指接在一起。对这个人的画像应该指出什么重要、什么是麻烦。同一套系统可以变成工作助理、健康顾问、育儿顾问或投资助理。联合创始人叫它新的推荐：不是几万或几十万个标签，而是语义描述，以及生成出来的帮助，不只是检索。"},
            {"view": "公司的标签不是那件工作。", "question": "为什么创业公司可以做个人AI？", "answer": "路径一清楚，实验室、硬件公司和大厂都会做。他让团队不要从我们是创业公司这句话出发。从这件事需要什么、我们有没有出发。肖弘说产品壳得接住下一代模型溢出来的能力。溢出来的是窗口。信任和利益都会停。他说共同的目标才是不停的那种绑定。"},
        ],
        "golden_quotes": quotes,
        "review_notes": "| v4.10 window 张小珺 E160",
    })
    pair(eid, en, zh)


if __name__ == "__main__":
    sv264()
    zj159()
    zj160()
