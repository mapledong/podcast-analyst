#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TZS E215 and E216."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scripts._window_lib import dump, en_std, validate_file  # noqa: E402
from src.chinese_transcript import load_transcript_body, quote_supported_in_transcript, transcript_path  # noqa: E402

APPLE = "https://podcasts.apple.com/cn/podcast/id1718660227"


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


def ep215():
    eid = "tzs-ep215"
    quotes = ["在本周他已经去世了", "99%的钱是在65岁", "浮营1400亿美金"]
    check(eid, quotes)
    meta = {
        "episode_number": 215,
        "title": "Remembering Buffett — Yongqing and David",
        "guest": "David",
        "guest_role": "Co-host, on Buffett after December 1",
        "date": "2026-12-09",
        "duration_minutes": 100,
        "youtube_url": "",
        "links": {
            "apple_podcasts": APPLE,
            "xiaoyuzhou": "https://www.xiaoyuzhoufm.com/episode/6b1904c11cf81347ed898c0d",
        },
    }
    concl = (
        "Yongqing and David taped this on December 4, after Warren Buffett died "
        "on December 1 at 96. The fact they keep returning to is that about 99 percent of "
        "the money arrived after 65. A fortune of $100 million or $500 million would have "
        "been enough to stop, buy Treasuries, and leave. He did not. In 2008 he bought into "
        "the panic, including Goldman preferred. The late Apple purchase, started in 2016, "
        "is the one they call his most successful, with a floating profit of about $140 "
        "billion. The talent was the work, not a tool for cashing out."
    )
    bg = (
        "E215, published Dec 9, taped Dec 4, about 100 minutes. Yongqing and David. Whisper. "
        "They treat Omaha as a farm-state city, the way one of them maps it onto a "
        "third-tier Chinese town, and Graham as the teacher who retired and sent a "
        "26-year-old home. Insurance float is the machine they name beside the person. "
        "Not a product pitch. The death is the reason for the episode."
    )
    facts = [
        (
            "The money came late, which is why staying mattered. They say about 99 percent "
            "of the fortune was earned after 65. At $100 million, or at $500 million, a "
            "person can cash out and own Treasuries. Buffett did not. He was still at the "
            "desk in his 90s. In the 2008 crisis he bought into America and took Goldman "
            "preferred. The investment they call the most successful of the late career is "
            "Apple, with a floating profit of about $140 billion, a purchase that started "
            "in 2016. They read that as learning past the old circle of competence, not as "
            "a stunt. Without the love of the work he would have left, and the compounding "
            "after 65 would not exist. Talent used only to collect cash, they say, thins "
            "out. The job was to keep using the talent."
        ),
        (
            "The beginning was a small partnership of relatives, not a institution. Graham "
            "retired. Buffett, about 26, went home and told his parents he would invest from "
            "the house. They map that choice onto leaving a big city after a famous teacher, "
            "which was a hard decision then. The first money was family, neighbors, a "
            "sister, a brother-in-law, maybe a college roommate. He cites sums on the order "
            "of $100,000 to $200,000 from them, and about $100 of his own, because his own "
            "money was for the riskier ideas. Below a 4 percent return he charged no carry. "
            "Above 4 percent he took 25 percent. Graham had managed other people money and "
            "then stopped. Buffett did not want another boss. The structure that came later, "
            "a holding company with an insurer and a float, is what let the same person "
            "keep deploying. Coke in the 1980s sits in that middle chapter."
        ),
        (
            "They spend the hour on the life, not on a 2026 price. A young man from a "
            "merchant family in a farm state, a father who held a local seat and then went "
            "back to the business, a teacher compared with Graham who still came to lecture. "
            "Two years in the teacher firm, the boss retires, the student goes home. The "
            "parents think the education was wasted. The odd decision, in their telling, is "
            "the return. Everything after is the float, the crisis purchases, and Apple. "
            "They are not issuing a multiple. They are saying the 4 percent hurdle and the "
            "refusal to cash out at $100 million are the same habit as staying past 65 "
            "until the Apple gain could reach about $140 billion."
        ),
    ]
    mental = {
        "name": "Stay past 65 × 4 percent hurdle × Apple at the end",
        "components": (
            "If 99 percent of the fortune is after 65, leaving at the first $100 million "
            "deletes the result. A $500 million cash-out into Treasuries is the same error. "
            "The partnership priced that patience: no carry under 4 percent, 25 percent "
            "above, and almost none of his own money in the safe pool. The 2008 Goldman "
            "preferred and the 2016 Apple purchase are what the unused decades were for. "
            "A floating profit of about $140 billion is the late print. Float and a holding "
            "company are the machine. Love of the work is the reason the machine stayed on."
        ),
        "application": (
            "BRK.B is the machine that was still deploying at 96. AAPL is the late purchase, "
            "from 2016, with the $140 billion floating gain they cite. GS is the 2008 "
            "preferred, a crisis instrument, not a 2026 bank call. None of the three is a "
            "fresh target. The habit is not cashing out when the number first looks large."
        ),
    }
    insights = [
        {"view": "Almost all of the money is after 65.", "question": "Why did he not stop at $100 million?",
         "answer": "They say about 99 percent arrived after 65. At $100 million or $500 million a person can buy Treasuries and leave. He stayed, including through his 90s. Without that, the later purchases do not exist. The December 4 taping is three days after the December 1 death at 96. They are not repricing Berkshire. They are pointing at the years that only exist if he did not treat the first large number as a finish line, and at a float that kept giving the later buys a balance sheet."},
        {"view": "The first fund paid him only above 4 percent.", "question": "How was the partnership priced?",
         "answer": "Family money, on the order of $100,000 to $200,000, and about $100 of his own. No carry under 4 percent. Twenty-five percent above 4. His own capital was reserved for the riskier ideas."},
        {"view": "Apple is the late circle of competence.", "question": "What do they call the last great purchase?",
         "answer": "Apple, started in 2016, with a floating profit of about $140 billion. They set it next to the 2008 purchase of Goldman preferred. Both sit outside the early brand-and-float story. The hour is a remembrance, not a fresh multiple on the shares now."},
    ]
    invest = [
        {"ticker": "BRK.B", "company": "Berkshire Hathaway", "direction": "Long", "confidence": "Low",
         "thesis": "The vehicle that kept compounding after a fortune was already enough to stop — low",
         "rationale": "They are remembering a life, not pricing the shares. The 99 percent after 65 is the point."},
        {"ticker": "AAPL", "company": "Apple", "direction": "Long", "confidence": "Low",
         "thesis": "The 2016 purchase they call his most successful, about $140 billion of floating profit — low",
         "rationale": "Evidence he kept learning. Not a new Apple target on this tape."},
        {"ticker": "GS", "company": "Goldman Sachs", "direction": "Long", "confidence": "Low",
         "thesis": "The 2008 preferred taken in the panic — low",
         "rationale": "A crisis instrument inside the same refusal to leave the field. Historical."},
    ]
    chrono = {"subject": "Buffett · partnership · Apple · December 2026", "events": [
        {"date": "1956", "event": "About age 26, Graham retires and he goes home to run money"},
        {"date": "1956", "event": "Partnership: no carry under 4 percent, 25 percent above"},
        {"date": "1980s", "event": "Coke sits in the middle chapter they tell"},
        {"date": "2008", "event": "Buys into the crisis, including Goldman preferred"},
        {"date": "2016", "event": "Starts the Apple purchase"},
        {"date": "2026-12-01", "event": "Buffett dies at 96, as this episode states"},
        {"date": "2026-12-04", "event": "Yongqing and David tape the remembrance"},
        {"date": "2026-12-09", "event": "E215 publishes"},
    ]}
    en = en_std(eid, "Practical Investments", "Yongqing & David", meta, 3,
                ["BRK.B", "AAPL", "GS"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window TZS E215", "whisper-small")
    zh_meta = dict(meta)
    zh_meta.update(title="E215 缅怀巴菲特：将心注入、持续进化的人生｜永庆与David",
                   guest="David", guest_role="与永庆对谈")
    zh = dict(en)
    zh.update({
        "podcast": "投资实战派", "host": "永庆 & David", "metadata": zh_meta,
        "conclusion": "永庆和David在12月4日录这期，巴菲特于12月1日去世，享年96岁。他们反复回到的事实是，大约99%的钱是65岁以后赚到的。1亿美元或5亿美元已经够停下来、买国债、离开。他没有。2008年他在恐慌里买，包括高盛优先股。晚年最成功的一笔是2016年开始的苹果，浮盈大约1400亿美元。早期合伙在收益4%以内不收carry，超过4%收25%。才能是用来继续工作的，不是用来套现的。",
        "background": "E215，12月9日发布，12月4日录，大约100分钟。永庆和David。Whisper。他们把奥马哈说成农业州的城市，其中一个类比到中国的三线城市，格雷厄姆是那个退休后把26岁的学生送回家的老师。保险浮存是他们放在这个人旁边的机器。不是荐股。这期存在，是因为去世。",
        "important_facts": [
            "钱来得晚，所以留下来才重要。他们说大约99%的财富是65岁以后赚的。到1亿美元，或者到5亿美元，一个人可以套现去买国债。巴菲特没有。90多岁还在班上。2008年危机里他买入美国，拿了高盛优先股。他们称为晚年最成功的投资是苹果，浮盈大约1400亿美元，2016年开始买。他们把这读成持续学出原来的能力圈，不是表演。如果不是热爱这件事，他早就离开，65岁以后的复利就不会存在。才能如果只用来收钱，他们说会变薄。工作是继续把才能用出去。",
            "开头是亲戚的小合伙，不是一家机构。格雷厄姆退休了。巴菲特大约26岁回家，跟父母说他要在家里投资。他们把这个选择类比成跟完名师之后离开大城市，在当时是难的决定。第一笔钱是家人、邻居、姐姐、姐夫，也许一个大学室友。他提到的规模大约是10万到20万美元，他自己放进去大约100美元，因为自己的钱要留给更险的想法。收益4%以内不收carry。超过4%收25%。格雷厄姆管过别人的钱，然后停了。巴菲特不想再给别人打工。后来的结构，控股公司加保险公司加浮存，让同一个人可以继续配置。1980年代的可口可乐放在这个中间章节。",
            "这一小时谈的是人生，不是一个2026年的价格。农业州商人家庭的年轻人，父亲做过当地的席位然后回到生意里，一个仍来讲课、被他们比作格雷厄姆的老师。在老师的公司两年，老板退休，学生回家。父母觉得书白读了。在他们的叙述里，奇怪的决定是回去。后面才是浮存、危机里的买入，和苹果。他们没有在给倍数。他们说的是，4%的门槛，和在1亿美元时不套现，跟65岁以后留下来直到苹果浮盈大约1400亿美元，是同一个习惯。",
        ],
        "mental_model": {
            "name": "65岁以后留下 × 4%的门槛 × 最后的苹果",
            "components": "如果99%的财富在65岁以后，第一笔1亿美元离开，结果就被删掉。5亿美元套现买国债是同一个错。合伙把这种耐心定了价：4%以下不收carry，以上25%，而且安全的池子里几乎没有他自己的钱。2008年的高盛优先股和2016年的苹果，是那些没用掉的十年的用途。大约1400亿美元的浮盈是晚年的成绩单。浮存和控股公司是机器。对工作的热爱是机器没有关掉的原因。",
            "application": "BRK.B是96岁还在配置的那台机器。AAPL是2016年开始的晚年买入，他们引用的浮盈大约1400亿美元。GS是2008年的优先股，危机工具，不是2026年的银行观点。三个都不是新的目标价。习惯是数字第一次看起来很大的时候不套现。",
        },
        "key_insights": [
            {"view": "几乎所有的钱都在65岁以后。", "question": "为什么不在1亿美元停？", "answer": "他们说大约99%是65岁以后到的。1亿或5亿美元的时候，人可以买国债离开。他留下了，包括90多岁。没有这个，后面的买入不存在。"},
            {"view": "第一只基金只在4%以上付钱给他。", "question": "合伙是怎么定价的？", "answer": "家里的钱，大约10万到20万美元，他自己大约100美元。4%以下不收carry。超过4%收25%。他自己的资本留给更险的想法。"},
            {"view": "苹果是晚年的能力圈。", "question": "他们称为最后一笔伟大买入的是什么？", "answer": "苹果，2016年开始，浮盈大约1400亿美元。他们把它放在2008年高盛优先股旁边。两笔都在早期的品牌和浮存故事外面。"},
        ],
        "golden_quotes": quotes,
        "review_notes": "| v4.10 window 投资实战派 E215",
    })
    pair(eid, en, zh)


def ep216():
    eid = "tzs-ep216"
    quotes = ["好的模型能让人变得更聪明", "模型才是压缩机智能", "好像5%左右的错误的反例"]
    check(eid, quotes)
    meta = {
        "episode_number": 216,
        "title": "AI as a New Civilization — Tang Feihu",
        "guest": "Tang Feihu",
        "guest_role": "Former Google; the episode names him 小岛美奈子",
        "date": "2026-12-13",
        "duration_minutes": 58,
        "youtube_url": "",
        "links": {
            "apple_podcasts": APPLE,
            "xiaoyuzhou": "https://www.xiaoyuzhoufm.com/episode/6b1ebeb01cf81347ed905b77",
        },
    }
    concl = (
        "Tang Feihu, taped in Hangzhou on December 9, says a model is a cognitive "
        "environment. A good one makes a person smarter. People arguing past each other "
        "about a cipher, a proof, or P versus NP are often not using the same model, "
        "including internal models the public never sees. The model compresses intelligence, "
        "and shortening a proof is how a person extracts the knowledge. He credits Levent "
        "with real agency on the Riemann work, and notes a formalization pass that found "
        "about 5 percent errors, with counterexamples. MiniMax, in his telling, came back "
        "to training the base model."
    )
    bg = (
        "E216, published Dec 13, taped the evening of Dec 9 in Hangzhou, about 58 minutes. "
        "The episode title names Tang Feihu, also 小岛美奈子. Whisper hears the name as "
        "Feihuo and a chief-architect seat after Google. David and a regular, Lu Song, are "
        "in the room. Not a product pitch."
    )
    facts = [
        (
            "The confusion is a model mismatch. On December 9 the feed says AI broke cryptography, then "
            "that it proved something, then that it settled P versus NP. He says people are "
            "talking about large models while using different ones. Some are on internal "
            "models at frontier labs. Others are on a public chatbot. The scenes are not "
            "the same, so the conclusions are not the same. His rule is to use the most "
            "frontier model you can actually reach, because that is how you see the "
            "direction the world is taking. A model, in this line, is an environment for "
            "cognition. A good one makes the person smarter. A bad fit makes the argument "
            "look like noise."
        ),
        (
            "Compression is the human half of the math story. The first display is brute "
            "force: thousands of papers at once. People then start pulling out patterns, "
            "the way Go players pulled joseki out of AlphaGo. Mathematicians shortening the "
            "Riemann proof are doing the same extraction. He says the model compresses "
            "intelligence, and so does the person who compresses the proof. A problem "
            "associated with Zhang Yitang was recently solved by a model, and the proof is "
            "short enough for a graduate student. Levent, on the Riemann work, had large "
            "agency in his view. Clay still wants more verification. The work did not stop "
            "at one conjecture. He points at the ABC conjecture as the next thing already "
            "visible. A formalization release he describes, tens of thousands of historical "
            "papers, found about 5 percent errors and supplied formal counterexamples."
        ),
        (
            "A base-model company is a spend, not a slogan. Algorithm, training, and data "
            "teams have to move together. A large firm often tangles that and loses the "
            "race measured in seconds. The mission has to be training the base model, not "
            "every adjacent product. MiniMax, he says, recognized that and came back to it. "
            "Compute is the other non-negotiable. He sketches a team of strong people who "
            "drop to a 6 when piled together, against a team built so that 8s and 9s raise "
            "the people around them. Saying you are a foundation lab while the budget goes "
            "elsewhere is the failure mode. The domestic and overseas labs he is watching "
            "only count if the money is actually on the training run."
        ),
    ]
    mental = {
        "name": "Same model or no argument × compress the proof × spend on the base",
        "components": (
            "If two people are not on the same model, they are not in the same argument. "
            "Internal lab models and a public chatbot produce different worlds, which is "
            "why a cipher scare and a proof can land in the same week and not meet. Use "
            "the frontier system you can reach. Then do the human job: shorten the proof "
            "until a pattern appears. Thousands of papers are the brute display. A short "
            "proof a graduate student can read is the compression. About 5 percent errors "
            "found in a formalization pass are the audit. A lab that will not spend on the "
            "base-model run is advertising. MiniMax coming back to that run is the "
            "counterexample he likes."
        ),
        "application": (
            "Private:Anthropic is the lab behind the Riemann work he gives Levent credit "
            "for. GOOGL is his old employer and the DeepMind formalization he describes. "
            "Private:MiniMax is the lab that returned to training the base model. No round "
            "size is on the tape. The action is to match the model to the claim, and to "
            "check whether a lab is spending on the training run it advertises."
        ),
    }
    insights = [
        {"view": "A different model is a different world.", "question": "Why do the headlines not agree?",
         "answer": "A cipher break, a proof, and P versus NP can all be in the feed while people are on different models, some internal. He wants the frontier model you can actually reach, because that is the environment the next year will be argued in."},
        {"view": "Shortening the proof is the human work.", "question": "What is compression here?",
         "answer": "Thousands of papers are the brute arrival. Pulling joseki out of Go, or cutting the Riemann proof down, is the person extracting a pattern. A Zhang Yitang problem fell to a short proof. A formalization pass found about 5 percent errors."},
        {"view": "The slogan is not the training run.", "question": "What makes a base-model company?",
         "answer": "Algorithm, data, and training have to move together, the mission has to be the base model, and the compute has to be real. MiniMax came back to that. Saying it while spending elsewhere does not count."},
    ]
    invest = [
        {"ticker": "Private:Anthropic", "company": "Anthropic", "direction": "Long", "confidence": "Low",
         "thesis": "The lab whose Riemann work he says still depended on a person — low",
         "rationale": "Levent had large agency. Clay still wants more checks. Not a new price."},
        {"ticker": "GOOGL", "company": "Alphabet", "direction": "Long", "confidence": "Low",
         "thesis": "Former employer, and the formalization pass that found about 5 percent errors — low",
         "rationale": "DeepMind-style release of many formalized papers, with counterexamples. He also worked at Google."},
        {"ticker": "Private:MiniMax", "company": "MiniMax", "direction": "Long", "confidence": "Low",
         "thesis": "The lab he says returned to training the base model — low",
         "rationale": "The contrast with firms that advertise a foundation mission and spend elsewhere."},
    ]
    chrono = {"subject": "Tang Feihu · models as an environment · Hangzhou", "events": [
        {"date": "2020s", "event": "Works at Google, in the episode account"},
        {"date": "2026-11", "event": "Riemann and P versus NP claims are the confusion he is answering"},
        {"date": "2026-12-09", "event": "Taped in Hangzhou in the evening"},
        {"date": "2026-12-13", "event": "E216 publishes"},
        {"date": "2026-12-13", "event": "He names MiniMax as having returned to base-model training"},
    ]}
    en = en_std(eid, "Practical Investments", "David", meta, 3,
                ["Private:Anthropic", "GOOGL", "Private:MiniMax"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window TZS E216", "whisper-small")
    zh_meta = dict(meta)
    zh_meta.update(title="E216 AI引领人类进入文明新纪元｜对谈唐飞虎",
                   guest="唐飞虎", guest_role="前谷歌；节目中也称小岛美奈子")
    zh = dict(en)
    zh.update({
        "podcast": "投资实战派", "host": "David", "metadata": zh_meta,
        "conclusion": "唐飞虎12月9日晚在杭州说，模型是一种认知环境。好的模型能让人变得更聪明。人们为密码、证明或P对NP吵起来，常常是因为用的不是同一个模型，包括公众看不见的内部模型。模型在压缩智能，把证明变短是人把知识抽出来的方式。他认为Levent在黎曼这件事上有很大的主观能动性，也提到一轮形式化找出了大约5%的错误，并给了反例。嘴上说自己在训练基模、钱却不花在这上面的实验室，不是基模公司。MiniMax在他的说法里是回到了这件事。",
        "background": "E216，12月13日发布，12月9日晚在杭州录，大约58分钟。节目标题是唐飞虎，也称小岛美奈子。Whisper把名字听成废伙，并听到谷歌之后的一个首席架构师职位。David和常客吕松在场。不是荐股。",
        "important_facts": [
            "混乱来自模型对不上。信息流里先是AI攻破密码学，然后是证明了什么，然后是P对NP。他说大家都在聊大模型，用的却不是同一个。有人在前沿实验室的内部模型上，有人在公开的聊天机器人上。看到的场景不一样，结论就不一样。他的规则是，在够得着的范围内用最前沿的模型，因为那是你看见世界下一步方向的方式。在这个说法里，模型是认知的环境。好的能让人更聪明。用错了，争论就会像噪声。",
            "压缩是数学故事里人的那一半。第一眼是暴力：一次几千篇论文。然后人开始抽出模式，就像围棋手从AlphaGo里抽出定式。数学家把黎曼证明变短，是同一种抽取。他说模型在压缩智能，把证明压短的人也在压缩。和张益唐相关的一个问题最近被模型解决，证明短到研究生的数学就能读。他认为Levent在黎曼工作上有很大的主观能动性。克雷仍然要求更多验证。事情没有停在一个猜想上。他指向ABC猜想，说已经看得见下一件。他描述的一轮形式化，数以万计的历史论文，找出大约5%的错误，并给出了形式化的反例。",
            "基模公司是一笔开支，不是一句口号。算法、训练和数据团队得一起动。大厂里这件事常常缠在一起，在以秒计的比赛里就落后。使命必须是训练基模，而不是旁边的每一件产品。他说MiniMax认识到了这一点，又回到了这件事上。算力是另一个不能少的。他讲了一队强人堆在一起掉到6分，对照一支让8分和9分的人把周围的人带起来的队伍。嘴上说自己是基模实验室、预算花在别处，就是失败。他看的国内外实验室，只有钱真的在训练上才算数。",
        ],
        "mental_model": {
            "name": "模型不同就没有同一个论证 × 把证明压短 × 把钱花在基模上",
            "components": "两个人如果不在同一个模型上，就不在同一个论证里。实验室内部模型和公开聊天机器人制造不同的世界，所以密码恐慌和一份证明可以出现在同一周却碰不到一起。用你够得着的前沿系统。然后做人的工作：把证明压短，直到出现一个模式。几千篇论文是暴力的展示。一份研究生读得懂的短证明是压缩。形式化里找出的大约5%错误是审计。不肯把钱花在基模训练上的实验室是在做广告。MiniMax回到那次训练，是他喜欢的反例。",
            "application": "Private:Anthropic是他仍把黎曼工作的功劳分给Levent的那家实验室。GOOGL是他的老东家，也是他描述的那轮DeepMind式形式化。Private:MiniMax是他说回到基模训练的实验室。带子上没有轮次金额。要做的是让模型和说法对上，并检查一家实验室是不是真的把钱花在它宣传的训练上。",
        },
        "key_insights": [
            {"view": "模型不同，世界就不同。", "question": "为什么标题对不上？", "answer": "密码破解、一份证明、P对NP可以同时在信息流里，而人们在不同的模型上，有些是内部的。他要你用够得着的前沿模型，因为明年的论证会发生在那个环境里。"},
            {"view": "把证明变短是人的工作。", "question": "这里的压缩是什么？", "answer": "几千篇论文是暴力到达。从围棋里抽出定式，或把黎曼证明削短，是人在抽模式。一个张益唐的问题落到一份短证明上。一轮形式化找出了大约5%的错误。"},
            {"view": "口号不是训练。", "question": "什么才是基模公司？", "answer": "算法、数据和训练得一起动，使命得是基模，算力得是真的。MiniMax回到了这件事。说着，钱花在别处，就不算。"},
        ],
        "golden_quotes": quotes,
        "review_notes": "| v4.10 window 投资实战派 E216",
    })
    pair(eid, en, zh)


if __name__ == "__main__":
    ep215()
    ep216()
