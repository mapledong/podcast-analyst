#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TZS E214, Yongqing with Haige on the AI drawdown."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scripts._window_lib import dump, en_std, validate_file  # noqa: E402
from src.chinese_transcript import load_transcript_body, quote_supported_in_transcript, transcript_path  # noqa: E402

APPLE = "https://podcasts.apple.com/cn/podcast/id1718660227"
XYZ = "https://www.xiaoyuzhoufm.com/episode/6b1598208b841ef58e578442"


def main():
    eid = "tzs-ep214"
    quotes = ["给出了明年75%就上调了指引", "占到国产的算力芯片的七成", "发债成本已经到13.5"]
    body = load_transcript_body(transcript_path(eid))
    for q in quotes:
        ok = quote_supported_in_transcript(q, body)
        print(eid, "OK" if ok else "FAIL", q)
        if not ok:
            raise SystemExit(q)
    meta = {
        "episode_number": 214,
        "title": "AI Drawdown: Gear Change or Bubble Exit — Yongqing with Haige",
        "guest": "Haige",
        "guest_role": "Amateur investor, 20-plus years in chips and communications",
        "date": "2026-12-06",
        "duration_minutes": 94,
        "youtube_url": "",
        "links": {"apple_podcasts": APPLE, "xiaoyuzhou": XYZ},
    }
    concl = (
        "Haige, back after the June warning, says the industry is still hot and 2027 still "
        "looks fine. What broke is the 2028 story, starting with memory, where the profit "
        "surge was price and the volume cannot be built for two years. Nvidia last quarter "
        "was a good print that still fell, with next-year guidance near 75 percent and "
        "raised. The names he will not defend are Oracle and CoreWeave. "
        "CoreWeave is issuing debt at 13.5 percent. A one- or two-year delay is what breaks "
        "that link. Nvidia and the big clouds, he still thinks, can pay."
    )
    bg = (
        "E214, published Dec 6, taped Nov 27, about 94 minutes, on a reversal day. Yongqing "
        "with Haige, the guest from E189, which was taped June 24 and aired June 29 under a "
        "title about a 20-year chip carnival entering its second half. Stocks fell after "
        "that tape. From late June to this recording, a pile of A-share AI names is down "
        "60 to 70 percent, many 50 percent, and the hottest memory names fell hard. Whisper. "
        "Haige is an amateur who spent more than 20 years in chips and communications."
    )
    facts = [
        (
            "The current quarter is not the problem. Shortages, including optical chips, have "
            "not changed. Hardware reports did not miss. They beat, some by a little and some "
            "by a lot. Nvidia last quarter was a very good print and the stock still crashed, "
            "which he ties to Jensen rather than the numbers. He heard next-year guidance "
            "around 75 percent, and it was raised. Hynix increased the shareholder-return "
            "plan. Micron was in the same stack. Amazon and Google, on the AI-cloud slice, "
            "are still growing hard. He thinks the industry is fine at least through this "
            "year and one more quarter. The change is what the market stares at. First it was "
            "whether capex would be large. Then whether it would be small. Now it is where "
            "the money comes from, because free cash flow is not enough and bond issuance is "
            "the question. 2027 he still calls fine. 2028 is where doubt started."
        ),
        (
            "Memory is the first 2028 crack, and listed China silicon was already a bubble "
            "on his June math. TrendForce and others have turned bearish on 2028 memory "
            "supply, demand, and especially price. He thinks volume holds, because the "
            "capacity cannot be built in these two years, so the profit jump was price. A "
            "clear price drop in 2028 would hit profit hard and then the rest of the chain. "
            "On domestic compute chips, Huawei is unlisted, so HiSilicon, "
            "T-Head, and Kunlun are missing from the screen. Those three are about 70 percent "
            "of domestic compute silicon. The listed names are the other 30 percent, and he "
            "says their market caps were already several times the profit you get from the "
            "most optimistic share, the most optimistic margin, and a bold total market."
        ),
        (
            "The safe link and the fragile link are different balance sheets. A data center "
            "he walks through has about a 50 percent net margin. If the hall is Nvidia, about "
            "35 percent of the project is Nvidia revenue. Gross margin is 75 percent, and the "
            "next print is what people fear might slip to 72 or 74. At a 50 percent net "
            "margin he gets about 18 of profit on that 35, so a 5 rebate if the customer "
            "breaks is still his cash, and the customer paid first. Nvidia plus Google, "
            "Microsoft, and Amazon he calls fine. They earn money and the balance sheets are "
            "healthy. Hyperscaler free cash flow is not fine, because it has been spent. He "
            "puts on-balance-sheet debt of four names, Microsoft, Google, Amazon, and the "
            "fourth the caption muddles, at $270 billion, with about $2 trillion off the "
            "balance sheet and about $2 trillion of purchase commitments. Oracle and "
            "CoreWeave are the dangerous ones. "
            "They lean on a single customer, OpenAI or Anthropic, and the rate is high. "
            "CoreWeave bond cost is already 13.5 percent. If the build is one or two years "
            "later than hoped, that link may not hold. Token prices deflated about 200 "
            "times in the last year, so usage growth is not revenue growth."
        ),
    ]
    mental = {
        "name": "2027 holds × 2028 price × who can wait two years",
        "components": (
            "Do not confuse a hot quarter with a 2028 price. Beats are still beats. Nvidia "
            "guidance near 75 percent was raised, and the stock fell anyway. Memory volume "
            "he thinks survives. Memory price is the profit, and the capacity is not here "
            "for two years. A channel wobble in consumer DRAM is a hint, not a factory cut. "
            "Listed China compute is 30 percent of the domestic pile. The other 70 percent "
            "is unlisted, and the listed caps already overshot his wildest profit by several "
            "times. Then separate who can be two years late. A cloud that earns, and Nvidia "
            "with a 75 percent gross margin and cash collected first, can rebate. A borrower "
            "at 13.5 percent, tied to one customer, cannot. $270 billion on the balance "
            "sheet and about $2 trillion off it is the pile already built. Token prices down "
            "about 200 times mean more use is not more revenue."
        ),
        "application": (
            "NVDA is the link he still defends, including a possible rebate. MU is the "
            "memory price that makes or breaks 2028, not the current beat. CRWV is the 13.5 "
            "percent debt and the single-customer risk. ORCL sits in the same dangerous "
            "group on this tape. GOOGL, MSFT, and AMZN are the clouds he says can pay."
        ),
    }
    insights = [
        {"view": "The quarter is hot. The year after next is the argument.", "question": "What changed after June?",
         "answer": "Reports still beat. He heard Nvidia next-year guidance near 75 percent, raised. 2027 he still calls fine. 2028 memory price is where analysts, including TrendForce, have turned bearish. The profit was price, and the fabs are not ready."},
        {"view": "Thirty percent of the chips are carrying the listed caps.", "question": "Why did domestic compute look absurd in June?",
         "answer": "HiSilicon, T-Head, and Kunlun are about 70 percent and unlisted. The listed 30 percent already exceeded his most optimistic profit by several times. After the break, 70 times next year is the number people want to show him."},
        {"view": "A two-year delay is fatal only for the expensive link.", "question": "Who cannot wait?",
         "answer": "Nvidia, Google, Microsoft, and Amazon, in his view, can. Oracle and CoreWeave lean on one customer and a high rate. CoreWeave debt is at 13.5 percent. One or two late years, and that link may not produce the cash the valuation discounts."},
    ]
    invest = [
        {"ticker": "NVDA", "company": "Nvidia", "direction": "Long", "confidence": "Medium",
         "thesis": "Good print, raised guidance, and enough margin to rebate a late customer — medium",
         "rationale": "Gross margin 75 percent, maybe 72 to 74 next. He still groups it with the clouds that earn, not with the borrowers."},
        {"ticker": "MU", "company": "Micron", "direction": "Long", "confidence": "Low",
         "thesis": "Current beats are real, and 2028 price is the risk he is newly unsure about — low",
         "rationale": "Hynix and Micron prints are strong. The profit jump was price. A 2028 decline would hit earnings hard. He does not know if the new bearish notes are right."},
        {"ticker": "CRWV", "company": "CoreWeave", "direction": "Short", "confidence": "Low",
         "thesis": "13.5 percent debt and a single customer, if the build slips one or two years — low",
         "rationale": "He names CoreWeave with Oracle as the dangerous link. A delay raises the discount and the coupon at the same time."},
    ]
    chrono = {"subject": "Haige · June warning · November reversal", "events": [
        {"date": "2026-06-24", "event": "E189 taped; Haige warns the chip carnival is entering the second half"},
        {"date": "2026-06-29", "event": "E189 airs; the AI chain then falls"},
        {"date": "2026-06", "event": "From late June, many A-share AI names fall 50 to 70 percent"},
        {"date": "2026-11-27", "event": "This episode is taped, on a reversal day"},
        {"date": "2026-12-06", "event": "E214 publishes"},
    ]}
    en = en_std(eid, "Practical Investments", "Yongqing", meta, 3,
                ["NVDA", "MU", "CRWV"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window TZS E214", "whisper-small")
    zh_meta = dict(meta)
    zh_meta.update(title="E214 AI大跌：革命换挡还是泡沫逃生｜永庆对话海哥",
                   guest="海哥", guest_role="业余投资者，芯片与通信行业二十余年")
    zh = dict(en)
    zh.update({
        "podcast": "投资实战派", "host": "永庆", "metadata": zh_meta,
        "conclusion": "海哥在6月提示之后回来说，产业还热，2027年他仍然觉得没问题。破的是2028，从存储开始。这轮利润主要是价格，产能两年内扩不出来。英伟达上一季财报很好，股价还是跌了。他听到明年指引大约75%，而且上调了。上市的国产算力芯片，是华为、平头哥、昆仑以外的那三成，市值在6月已经超出他最狂野利润的好几倍。他不替甲骨文和CoreWeave辩护。CoreWeave发债成本已经到13.5%。晚一到两年，会断的是这一环。英伟达和大云，他仍然觉得付得起。",
        "background": "E214，12月6日发布，11月27日录，大约94分钟，当天是一个反转日。永庆对话海哥，也就是E189的嘉宾。E189在6月24日录、6月29日播，标题是芯片二十年狂欢进入下半场。那期之后股票就跌。6月底到这期，一批A股AI名字跌了60%到70%，很多50%，最猛的存储跌得更狠。Whisper。海哥是业余投资者，在芯片和通信行业待了二十多年。",
        "important_facts": [
            "当季不是问题。缺货，包括光芯片，没有大变化。硬件财报没有miss，都超预期，有的超得少，有的大超。英伟达上一季财报非常好，股价还是暴跌，他归到黄仁勋，不归到数字。他听到明年指引大约75%，而且上调了。海力士加大了股东回报。美光在同一叠里。亚马逊和谷歌在AI云这一段仍然增长很猛。他认为至少今年再加一个季度，产业没有问题。变的是市场盯什么。先是资本开支会不会投很多，然后是会不会投得少，现在是钱从哪来，因为自由现金流不够，发债行不行。普通的超预期已经喂不饱，每个角度都得超。2027他仍然说没问题。怀疑从2028开始。",
            "存储是2028第一条裂缝。国产算力在6月的账上已经是泡沫。TrendForce等人开始看空2028年存储的供需，尤其是价格。他相信量还在，因为这两年产能扩不出来，所以业绩跃升主要来自价格。2028价格如果明显下跌，利润会伤得很重，然后传到链上其他环节。他看到消费电子DRAM、不是服务器DRAM，在渠道松动。出厂价没有变。国产算力这边，华为没上市，海思、平头哥、昆仑不在屏幕上。这三家大约占国产算力芯片的七成。上市的是另外三成。他说这些市值已经是最乐观份额、最乐观利润率、再乘一个很大的总市场之后的好几倍。跌破以后，有人跟他算明年只有70多倍。他要的是上涨时就算这本账，而不是涨的时候说算账就是老了。",
            "撑得住和撑不住的是两张资产负债表。他算一个数据中心净利率大约50%。如果机房用的是英伟达，大约35%是英伟达的收入。毛利率75%，下一份财报人们担心会到72%或74%。按50%净利率，这35里面他能赚大约18，客户崩了补贴5块仍然是他的现金，而且客户先付钱。英伟达加上谷歌、微软、亚马逊，他觉得没问题，自己赚钱，资产负债表健康。超大规模云的自由现金流不健康，因为已经花掉了。四家的表内负债他放到2700亿美元，字幕里第四家听不清；表外大约2万亿，采购承诺又大约2万亿。私人信贷、债券、增发，以及因为只占20%权益就不并表的租赁，都已经在用。危险的是甲骨文和CoreWeave。它们高度依赖单一客户，OpenAI或Anthropic，融资利率很高。CoreWeave发债成本已经到13.5%。如果比预想晚一到两年，这一环可能撑不住，而且断裂会传开，因为博通、AMD、云厂和新云借款人彼此又是投资人、借款人和供应商。他还说，Token价格过去一年通缩了大约200倍，用得更多不等于收入更多。",
        ],
        "mental_model": {
            "name": "2027还在 × 2028的价格 × 谁等得起两年",
            "components": "不要把一个热的季度当成2028年的价格。超预期还是超预期。英伟达指引接近75%还上调了，股价照样跌。存储的量他觉得还在。存储的利润是价格，产能两年内不在。消费DRAM的渠道松动是提示，不是出厂价下修。上市的国产算力是国内的三成。另外七成没上市，上市的市值已经超出他最狂野利润的好几倍。然后分开谁可以晚两年。自己赚钱的云，以及毛利率75%、先收现金的英伟达，可以补贴。13.5%借债、绑在一个客户上的人等不起。表内2700亿美元、表外大约2万亿，是已经堆起来的那一堆。Token价格跌了大约200倍，用得更多不是收入更多。",
            "application": "NVDA是他仍然辩护的一环，包括可能的补贴。MU是决定2028的存储价格，不是当前的超预期。CRWV是13.5%的债和单一客户。ORCL在这期被放进同一组危险名字。GOOGL、MSFT、AMZN是他说付得起的云。",
        },
        "key_insights": [
            {"view": "当季是热的。后年才是争论。", "question": "6月之后变了什么？", "answer": "财报仍在超预期。他听到英伟达明年指引接近75%，而且上调。2027他仍然说没问题。2028的存储价格，是包括TrendForce在内的分析师开始看空的地方。利润来自价格，晶圆厂还没准备好。"},
            {"view": "三成芯片扛着上市的市值。", "question": "为什么6月的国产算力看起来荒唐？", "answer": "海思、平头哥、昆仑大约七成，而且没上市。上市的三成已经超出他最乐观利润的好几倍。跌破之后，人们想给他看的数字是明年70倍。"},
            {"view": "晚两年只会压死贵的那一环。", "question": "谁等不起？", "answer": "在他看来，英伟达、谷歌、微软、亚马逊等得起。甲骨文和CoreWeave靠一个客户和高利率。CoreWeave的债是13.5%。晚一两年，这一环可能产生不了估值所折现的现金。"},
        ],
        "golden_quotes": quotes,
        "review_notes": "| v4.10 window 投资实战派 E214",
    })
    dump(ROOT / f"data/approved/{eid}.json", en)
    dump(ROOT / f"data/approved/zh/{eid}.json", zh)
    validate_file(ROOT / f"data/approved/{eid}.json")


if __name__ == "__main__":
    main()
