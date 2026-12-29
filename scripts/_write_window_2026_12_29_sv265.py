#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SV101 E265."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scripts._window_lib import dump, en_std, validate_file  # noqa: E402
from src.chinese_transcript import load_transcript_body, quote_supported_in_transcript, transcript_path  # noqa: E402

APPLE = "https://podcasts.apple.com/podcast/id1498541229"


def main():
    eid = "sv101-ep265"
    quotes = ["2027年AI的10倍加速", "他现在是快了17到26倍", "它的价格不到GPT 6.3 Astro的一半"]
    body = load_transcript_body(transcript_path(eid))
    for q in quotes:
        ok = quote_supported_in_transcript(q, body)
        print(eid, "OK" if ok else "FAIL", q)
        if not ok:
            raise SystemExit(q)
    meta = {
        "episode_number": 265,
        "title": "A 10x AI Week — Skydive, Astra 6.3, and Vertical Models",
        "guest": "Huang Dongxu and Henry",
        "guest_role": "PingCAP CTO; founding partner, MOE Capital",
        "date": "2026-12-20",
        "duration_minutes": 91,
        "youtube_url": "https://www.youtube.com/watch?v=mh9vt-T2h9I",
        "links": {
            "youtube": "https://www.youtube.com/watch?v=mh9vt-T2h9I",
            "apple_podcasts": APPLE,
        },
    }
    concl = (
        "The hour starts from an essay on a 10x AI acceleration in 2027. Capability "
        "grows exponentially, and deployment grows in a line. About 99 percent of "
        "people are a year or two behind, and about 10,000 lab researchers are already "
        "ahead. Skydive, a Mac agent, is 17 to 26 times faster than the earlier "
        "computer-use path. Huang Dongxu guesses it is not a giant flagship. One guest "
        "picks DeepSeek V4 for 2026 because it can run at home. Gemini 4 Neo is priced "
        "under half of GPT 6.3 Astra."
    )
    bg = (
        "E265, Dec 20, about 91 minutes. Hongjun with Huang Dongxu, PingCAP CTO, and "
        "Henry, founding partner of MOE Capital. Whisper hears Hongjun as Hongjun's "
        "near-homophone, Feng Ji as Feng Ji's near-homophone, and Astra as Aster. The "
        "Qianwen sponsor read is not the thesis. The essay author is named in the "
        "open and the whisper spelling is unreliable, so the summary uses the claim, "
        "not a guessed byline."
    )
    facts = [
        (
            "The frame is a speed gap, not a product launch. The essay says AI "
            "capability is growing exponentially while human understanding and "
            "deployment stay linear. Two gaps follow: a gap in what people know, and "
            "a gap in what they have deployed. It divides people into three groups. "
            "About 99 percent are still living one or two years ago. About 1 percent "
            "are in the present. About 10,000 people inside frontier labs are already "
            "living in the future. People in the same year are not in the same time. "
            ""
            "The rest of the hour tests that claim against the week: a computer-use "
            "agent, a new model, and the question of whether a general language model "
            "is eating the vertical models."
        ),
        (
            "Skydive is the speed example. It is an agent that takes a voice instruction "
            "and operates a Mac, fast enough that one guest says it should be called a "
            "product, not a model. It runs a mid-tier model, and the response is 17 to "
            "26 times faster than OpenAI's earlier computer-use path. It barely talks. "
            "It acts. Friends are already using it to play games, including Civilization. "
            "Huang is trying to copy it. His guess is that it cannot be a huge flagship "
            "model, because a huge model could not be this fast. Computer use does not "
            "need to decode natural language. A click, a move, and a drag are closer "
            "to a flexible classifier than to a sentence. He compares it with a decision "
            "model from about two months earlier that only answered yes, no, and a "
            "probability. A specialized decision model for mouse and keyboard would "
            "explain part of the speed. Astra 6.3 is the other shock. Feng Ji, the "
            "producer of Black Myth Wukong, wrote that watching the model work was "
            "itself a blow, even after he thought his reaction to AI had settled."
        ),
        (
            "The vertical-model question is whether a strong language model covers "
            "the rest. Multimodal understanding stays important. Multimodal generation, "
            "the diffusion path for video, is the path one guest is less sure about. "
            "A language model that can operate a robot starts to look like a world "
            "model. One guest has said for about three years that the language-model "
            "path is the necessary road, and that a game done well is already a film. "
            "Video generation has economic value and, in that view, is not the main "
            "line. About a month earlier, the hour says, a lab cut its multimodal "
            "generation team. For 2026, one guest picks the math results, including "
            "problems that had stood for a long time, and says mathematicians and "
            "theoretical computer scientists took a harder hit than lawyers. The other "
            "picks the DeepSeek V4 open release, from about April, because an open "
            "model got close to a frontier closed model and the open ecosystem sped "
            "up. V4, he says, can run on home hardware, slowly, while other flagships "
            "need something like 10 H100s. OpenAI raised at a $1.25 trillion "
            "valuation, $11 billion in the round."
        ),
    ]
    mental = {
        "name": "A 10x gap × 17 to 26 times faster × a model that runs at home",
        "components": (
            "Capability is exponential and deployment is linear, so 99 percent, 1 "
            "percent, and about 10,000 lab researchers are not in the same year. "
            "Skydive is the concrete speed: a Mac agent, a mid-tier model, 17 to 26 "
            "times faster than the earlier computer-use path, acting rather than "
            "talking. The guess is a smaller model and a decision head for clicks. "
            "Astra 6.3 is the demo that unsettled a game producer. A strong language "
            "model may cover robot control and, some argue, video. DeepSeek V4 is the "
            "2026 pick because it runs on home hardware. Gemini 4 Neo, priced under "
            "half of GPT 6.3 Astra, is the reminder that the week is not one lab."
        ),
        "application": (
            "Private:OpenAI is the lab behind Skydive and Astra on this tape. GOOGL "
            "is the Gemini close. Private:DeepSeek is the open model that can run at "
            "home. NVDA is the 10 H100 comparison, not a new call. The operating "
            "read is speed of computer use, and whether a general model is replacing "
            "a vertical one."
        ),
    }
    insights = [
        {"view": "The gap is deployment, not only capability.", "question": "What does the 10x essay claim?",
         "answer": "Capability grows exponentially. Understanding and deployment grow in a line. About 99 percent of people are a year or two behind, 1 percent are current, and about 10,000 lab researchers are already ahead."},
        {"view": "Skydive is fast because it acts.", "question": "How much faster is the Mac agent?",
         "answer": "17 to 26 times faster than the earlier computer-use path, on a mid-tier model. It barely talks. A click is closer to a classifier than to a sentence, which is why a huge flagship may not be required."},
        {"view": "2026 split into math and an open model.", "question": "What do the guests pick as the year's event?",
         "answer": "One picks the math results and the pressure on mathematicians. The other picks DeepSeek V4, open and able to run on home hardware, while other flagships need about 10 H100s."},
    ]
    invest = [
        {"ticker": "Private:OpenAI", "company": "OpenAI", "direction": "Long", "confidence": "Low",
         "thesis": "Skydive 17 to 26 times faster, Astra 6.3, and a $1.25 trillion valuation — low",
         "rationale": "The hour is about the products. The valuation is the host's market question, not a price target."},
        {"ticker": "GOOGL", "company": "Alphabet", "direction": "Long", "confidence": "Low",
         "thesis": "Gemini 4 Neo priced under half of GPT 6.3 Astra, still strong on coding and 3D — low",
         "rationale": "Added after the tape. The point is that the week is not one lab."},
        {"ticker": "Private:DeepSeek", "company": "DeepSeek", "direction": "Long", "confidence": "Low",
         "thesis": "V4 open release, close to a frontier closed model, able to run on home hardware — low",
         "rationale": "One guest's pick for the 2026 event. Other flagships, he says, need about 10 H100s."},
    ]
    chrono = {"subject": "Hongjun · Skydive · Astra · DeepSeek V4", "events": [
        {"date": "2026-04", "event": "DeepSeek V4 open release, in the guest's account"},
        {"date": "2026-11", "event": "OpenAI raise at a $1.25 trillion valuation, $11 billion"},
        {"date": "2026-12", "event": "Skydive and Astra 6.3 ship in the same week"},
        {"date": "2026-12-20", "event": "E265 publishes"},
        {"date": "after the tape", "event": "Host notes Gemini 4 Neo priced under half of GPT 6.3 Astra"},
    ]}
    en = en_std(eid, "Silicon Valley 101", "Hongjun", meta, 3,
                ["Private:OpenAI", "GOOGL", "Private:DeepSeek"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window SV101 E265", "whisper-small")
    zh_meta = dict(meta)
    zh_meta.update(
        title="E265｜AI十倍速的一周：Skydive、Astra 6.3和被吃掉的垂直模型",
        guest="黄东旭、Henry",
        guest_role="PingCAP CTO；MOE Capital创始合伙人",
    )
    zh = dict(en)
    zh.update({
        "podcast": "硅谷101",
        "host": "泓君",
        "metadata": zh_meta,
        "conclusion": "这一小时从一篇讲2027年AI十倍加速的长文开始。能力在指数增长，人的理解和部署是线性的，于是有两道差：认知差和部署差。文章把人分成三拨：99%还停在一两年前，1%活在当下，前沿实验室里大约1万人已经提前住进未来。那一周OpenAI的两个例子是能操作Mac的Skydive，和新模型Astra 6.3。Skydive比早先的电脑操作路径快17到26倍，用的是中档模型。黄东旭猜它不是巨大的旗舰模型，因为巨大的模型不可能这么快，鼠标动作更像分类器，不像说话。黑神话悟空制作人冯骥用很重的词形容Astra的演示。一位嘉宾把DeepSeek V4选成2026年的事件，因为它能在家用硬件上跑。收尾提到Gemini 4 Neo的价格不到GPT 6.3 Astra的一半。",
        "background": "E265，12月20日，大约91分钟。泓君对话黄东旭（PingCAP CTO）和Henry（MOE Capital创始合伙人）。Whisper把泓君、冯骥和Astra都听走了音。千问口播不是论点。长文作者在开场被点名，但转写拼写不可靠，所以摘要用判断，不用猜出来的署名。",
        "important_facts": [
            "框架是速度差，不是一次产品发布。文章说AI能力在指数增长，人的理解和部署仍是线性的。于是有两道差：知道什么，和已经部署了什么。它把人分成三组。大约99%还活在一两年前。大约1%活在当下。前沿实验室里大约1万人已经活在未来。同一年的人并不在同一个时间里。主持人说马斯克在文章下回复，大体就是这样。后面一小时用这一周来检验：一个电脑操作agent、一个新模型，以及通用语言模型是不是在吃掉垂直模型。",
            "Skydive是速度的例子。它是一个agent，听语音指令，操作Mac，快到一位嘉宾说它应该叫产品，不该叫模型。它跑中档模型，响应比OpenAI早先的电脑操作路径快17到26倍。它几乎不说话，它做事。已经有朋友用它玩游戏，包括文明。黄东旭正在复制它。他的猜想是它不可能是巨大的旗舰模型，因为巨大的模型不可能这么快。电脑操作不必解码自然语言。点击、移动、拖拽，更像一个灵活的分类器，不像一句话。他把它和大约两个月前一个只回答是、否和概率的决策模型相比。一个专门做鼠标键盘的决策模型，能解释一部分速度。Astra 6.3是另一记冲击。黑神话悟空制作人冯骥写道，看模型自己干活本身就是打击，尽管他以为自己对AI的反应已经稳定了。",
            "垂直模型的问题是，一个足够强的语言模型会不会盖住其余部分。多模态理解仍然重要。多模态生成，也就是做视频的扩散路径，有一位嘉宾没那么确定。能操作机器人的语言模型，开始像一个世界模型。有一位嘉宾大约三年前就说，语言模型这条路是必要条件，游戏做好了就是电影。视频生成有经济价值，在这个看法里不是主线。大约一个月前，这一小时说，有一家实验室砍掉了多模态生成团队。说到2026年，一位嘉宾选数学进展，包括搁了很久的问题，并说数学家和理论计算机科学家受到的冲击比律师更大。另一位选DeepSeek V4开源，大约从四月起，因为一个开源模型接近了前沿闭源模型，开源生态加快了。他说V4能在家用硬件上跑，慢一点也行，而其他旗舰大约需要10块H100。录音之后，主持人补充Gemini 4 Neo的价格不到GPT 6.3 Astra的一半，编程和3D测评仍然强。主持人说OpenAI十一月以1.25万亿美元估值融资，这一轮拿到110亿美元，市场会问哪一块收入撑得起这个估值。",
        ],
        "mental_model": {
            "name": "十倍的差 × 快17到26倍 × 能在家里跑的模型",
            "components": "能力是指数的，部署是线性的，所以99%、1%和大约1万名实验室研究员不在同一年。Skydive是具体的速度：Mac上的agent，中档模型，比早先的电脑操作路径快17到26倍，做事而不是说话。猜想是更小的模型和一个负责点击的决策头。Astra 6.3是让游戏制作人坐不住的演示。强语言模型可能覆盖机器人控制，有人认为也包括视频。DeepSeek V4被选成2026年的事件，因为它能在家用硬件上跑。Gemini 4 Neo价格不到GPT 6.3 Astra的一半，提醒这一周不是一家实验室。",
            "application": "Private:OpenAI是这盘带子上Skydive和Astra背后的实验室。GOOGL是Gemini的收尾。Private:DeepSeek是能在家里跑的开源模型。NVDA是10块H100的比较，不是新的判断。经营上要读的是电脑操作的速度，以及通用模型是不是在替换垂直模型。",
        },
        "key_insights": [
            {"view": "差在部署，不只在能力。", "question": "十倍加速的文章在说什么？", "answer": "能力指数增长。理解和部署线性增长。大约99%的人落后一两年，1%在当下，大约1万名实验室研究员已经在前面。"},
            {"view": "Skydive快，因为它做事。", "question": "这个Mac agent快了多少？", "answer": "比早先的电脑操作路径快17到26倍，用的是中档模型。它几乎不说话。点击更像分类器，不像一句话，所以未必需要巨大的旗舰模型。"},
            {"view": "2026年分成数学和一个开源模型。", "question": "嘉宾把哪件事选成年内事件？", "answer": "一位选数学进展和对数学家的压力。另一位选DeepSeek V4，开源，能在家用硬件上跑，而其他旗舰大约需要10块H100。Gemini 4 Neo的价格不到GPT 6.3 Astra的一半。"},
        ],
        "golden_quotes": quotes,
        "review_notes": "| v4.10 window 硅谷101 E265",
    })
    dump(ROOT / f"data/approved/{eid}.json", en)
    dump(ROOT / f"data/approved/zh/{eid}.json", zh)
    validate_file(ROOT / f"data/approved/{eid}.json")


if __name__ == "__main__":
    main()
