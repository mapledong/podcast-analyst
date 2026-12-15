#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TZS E213, David as guest on 自由进度条."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scripts._window_lib import dump, en_std, validate_file  # noqa: E402
from src.chinese_transcript import load_transcript_body, quote_supported_in_transcript, transcript_path  # noqa: E402

APPLE = "https://podcasts.apple.com/cn/podcast/id1718660227"
XYZ = "https://www.xiaoyuzhoufm.com/episode/6b0bf2404f8498e1dc58fa4e"


def main():
    eid = "tzs-ep213"
    quotes = ["我有个指标叫北极星指标", "官方领售价是1499", "他应该远远超过20倍"]
    body = load_transcript_body(transcript_path(eid))
    for q in quotes:
        ok = quote_supported_in_transcript(q, body)
        print(eid, "OK" if ok else "FAIL", q)
        if not ok:
            raise SystemExit(q)
    meta = {
        "episode_number": 213,
        "title": "A Good Company Can Still Be a Bad Purchase — David on Free Progress",
        "guest": "David",
        "guest_role": "Host of Practical Investments, guest on Free Progress",
        "date": "2026-11-29",
        "duration_minutes": 48,
        "youtube_url": "",
        "links": {"apple_podcasts": APPLE, "xiaoyuzhou": XYZ},
    }
    concl = (
        "David says a good company can still be a bad "
        "buy. His filter is a north-star price that many buyers and sellers set freely. "
        "For Moutai that price is the secondary wholesale quote. The official shelf is "
        "1,499 yuan. When the secondary quote was 2,500, the multiple should have sat well "
        "above the 15 to 20 times he allows a no-growth firm. When the quote falls from "
        "3,000 toward 2,000 and will not hold, he steps aside. The same price is a used "
        "phone, a GPU rental, or a toy box that breaks before the shares do."
    )
    bg = (
        "E213, Nov 29, about 48 minutes. David is the guest. The host is Free Progress. "
        "Whisper hears the host call him Teacher Zhou. He covers consumer, tech, and "
        "cycle names, including Hang Seng Tech and the Nasdaq. Hayek is on the tape as "
        "the idea that the best information sits in a dispersed price. Not a product pitch."
    )
    facts = [
        (
            "A good company, in the narrow Buffett sense he starts from, is a brand you "
            "consume. See's, Coca-Cola, and Apple after it became a brand. One step out "
            "is an internet firm whose marginal revenue exceeds marginal cost. Another is "
            "a patent, the kind an innovator can hold against big pharma. Another is scale: "
            "a mine with a low cost, or a plant that makes 5 million air conditioners a "
            "year instead of 500,000, because purchasing, brand, and unit cost all move. "
            "Knowing the cycle and the industry still does not say where to buy or sell. "
            "That is the question the host came with, after a year in which good companies "
            "became bad investments."
        ),
        (
            "The north star is a price many people set, not a management target. He credits "
            "Hayek: the highest-quality information runs inside dispersed knowledge, and a "
            "lot of that knowledge is in the price. For Moutai the star is the secondary "
            "wholesale quote. He remembers 3,000, then a trip back toward 2,000, and a "
            "recent print he puts near 1,670. The official price is 1,499. When the "
            "secondary quote is 2,500, the gap is the market prepaying future price hikes, "
            "so the earnings multiple should sit well above 20 times, not at the 15 to 20 "
            "times of a firm that does not grow. If that quote breaks hard, he would step "
            "aside no matter what the stock is doing. The same object for Nvidia, which he "
            "does not hold, is the rental price of the flagship chip. A collapse there and "
            "he would sell. For Apple it is whether a used phone holds its price. A brand "
            "that launches and is immediately half off, or a car whose next model is better "
            "and cheaper, like the next L9 versus the last, has a star that is falling."
        ),
        (
            "The secondary price leads the stock. Pop Mart is the example he would sell if "
            "the secondary price of a box collapsed while the shares had not moved. He "
            "bought the toy himself at 500 to 800 when the later market was tens of yuan, "
            "and describes a monthly gift that goes from 1,500 to 300 while the stock sits "
            "still. That price was voluntary. It was the market. It can also be the first "
            "place the premium dies. Around the 2026 tape, May still looked like a "
            "technology revolution, with next year revenue and profit far ahead and some "
            "names at only 20 times. By October the story was cuts. After capacity adds, "
            "margins might not hold 30 or 40 percent, and the year after next could see "
            "profits fall. Valuation and the story broke together, and a lot of selling "
            "clustered at the end of October. His screen asks whether next year beats this "
            "year and the year after beats next year. It avoids some cycle losses. It does "
            "not avoid all of them."
        ),
    ]
    mental = {
        "name": "North-star price × 15 to 20 times × the year after next",
        "components": (
            "A brand, an internet margin, a patent, or a scale cost can all be a good "
            "company. None of them says the purchase was good. Read a price that buyers "
            "and sellers set freely. Moutai secondary wholesale, a used phone, a GPU "
            "rental, a toy box. Official Moutai is 1,499. A 2,500 secondary quote is a "
            "claim on future hikes and deserves more than 20 times. A quote that will not "
            "hold on the way from 3,000 to 2,000 is a reason to leave before the stock "
            "admits it. A better, cheaper next car is the same signal in reverse. Then ask "
            "whether the year after next is still up. May 2026 said yes. October, with "
            "margins that might not hold 30 or 40 percent, said no."
        ),
        "application": (
            "600519.SZ is the wholesale quote, not a new price target. AAPL is the used "
            "phone that either holds or does not. 9992.HK is the box he would sell if the "
            "secondary price breaks first. NVDA rental rates are the same tool on a name "
            "he says he does not hold. LI is the falling-star example, the next L9 cheaper "
            "than the last."
        ),
    }
    insights = [
        {"view": "The multiple follows the secondary quote.", "question": "When does Moutai deserve more than 20 times?",
         "answer": "When the secondary wholesale price is 2,500 against an official 1,499, the gap is prepaid price hikes. A no-growth firm is 15 to 20 times. If the quote breaks from 3,000 toward 2,000 and will not hold, he steps aside."},
        {"view": "A used price can lead the stock.", "question": "What would make him sell?",
         "answer": "A flagship GPU rental rate that collapses, a used phone that does not hold, or a Pop Mart box whose secondary price crashes while the shares have not. He bought the toy at 500 to 800. A gift that goes from 1,500 to 300 is the signal, not the quote on the screen."},
        {"view": "Next year is not enough.", "question": "What broke in October?",
         "answer": "May still had next year far ahead and some names at 20 times. By October, after capacity adds, margins might not hold 30 or 40 percent, and the year after next could fall. People sold into that double break."},
    ]
    invest = [
        {"ticker": "600519.SZ", "company": "Kweichow Moutai", "direction": "Long", "confidence": "Low",
         "thesis": "Hold while the secondary quote prepays hikes above an official 1,499 — low",
         "rationale": "A 2,500 secondary price earns more than 20 times. A break from 3,000 toward 2,000 is his sell, regardless of the stock."},
        {"ticker": "AAPL", "company": "Apple", "direction": "Long", "confidence": "Low",
         "thesis": "The used phone that holds its price is the moat he will still underwrite — low",
         "rationale": "A launch that is immediately half off fails the same test. Buffett, in his telling, bought Apple once it was a brand."},
        {"ticker": "9992.HK", "company": "Pop Mart", "direction": "Long", "confidence": "Low",
         "thesis": "Sell if the box secondary price breaks before the shares do — low",
         "rationale": "He treats that quote as leading. His own purchase at 500 to 800, later tens of yuan, is the personal version of the same signal."},
    ]
    chrono = {"subject": "David · north-star price · October 2026", "events": [
        {"date": "2026-05", "event": "The tape still sounds like a technology revolution, next year far ahead"},
        {"date": "2026-07", "event": "He dates a change in the story to July"},
        {"date": "2026-10", "event": "Margins may not hold 30 or 40 percent; selling clusters at month-end"},
        {"date": "2026-11", "event": "Moutai secondary quote he cites near 1,670, official price 1,499"},
        {"date": "2026-11-29", "event": "E213 publishes, David as guest on Free Progress"},
    ]}
    en = en_std(eid, "Practical Investments", "David", meta, 3,
                ["600519.SZ", "AAPL", "9992.HK"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window TZS E213", "whisper-small")
    zh_meta = dict(meta)
    zh_meta.update(title="E213 买的是好公司，为什么还是赚不到钱｜David串台自由进度条",
                   guest="David", guest_role="投资实战派主理人，做客《自由进度条》")
    zh = dict(en)
    zh.update({
        "podcast": "投资实战派", "host": "David", "metadata": zh_meta,
        "conclusion": "这期是自由进度条请David。好公司仍然可以是一笔差的投资。他的过滤器是很多人自由买卖形成的北极星价格。茅台看二手批价。官方价1499。二手到2500的时候，估值应该远高于他给不增长公司的15到20倍。批价从3000往2000掉、站不住，他宁可先避开，不跟股价争。同一把尺子是保值的二手苹果、旗舰GPU的租赁价，以及股价还没动、盲盒二手价先崩的泡泡玛特。下一代车更好还更便宜，星星在往下掉，他会避开。",
        "background": "E213，11月29日，大约48分钟。David是嘉宾，主持人是自由进度条。Whisper把主持人的称呼听成周老师。他覆盖消费、科技和周期，包括恒生科技和纳斯达克。哈耶克在带子上是那个说法：最高质量的信息在分散的价格里。不是荐股。",
        "important_facts": [
            "好公司，从他起手的窄巴菲特定义，是你消费的品牌。喜诗、可口可乐，以及变成品牌之后的苹果。往外一步是边际收入大于边际成本的互联网公司。再一步是专利，创新药对大药企那种。再一步是规模：成本低的矿，或者一年生产500万台空调而不是50万台，采购、品牌和单台成本都会变。看懂周期和行业，仍然没有回答买在哪、卖在哪。这是主持人带来的问题，因为这一年里好公司变成了差的投资。",
            "北极星是很多人定出来的价格，不是管理层的目标。他引用哈耶克：最高质量的信息在分散的知识里，很多就在价格里。茅台的星是二手批价。他记得3000，然后往2000走，最近他放到大约1670。官方价1499。二手2500的时候，缺口是市场在预付未来的提价，所以市盈率应该远超20倍，而不是不增长公司的15到20倍。批价要是大幅变坏，不管股价在哪，他都会先避开。英伟达他不持有，对应的是旗舰芯片的租赁价，租赁价崩了他会卖。苹果看二手手机稳不稳。一出来就打对折的品牌，或者下一代更好还更便宜的车，比如下一代L9对上一代，星星在持续下降。",
            "二手价领先股价。泡泡玛特是例子：盲盒二手价崩了、股票还没动，他会卖。他自己在后来只值几十块的时候，用500到800买过，也讲了一个月礼从1500掉到300、股价不动的情况。那个价格是自愿的，是市场价，也可以是溢价先死的地方。放到2026这期的时间里，5月还像一场技术革命，明年收入和利润远好于今年，有的公司只有20倍，不便宜这个说法不成立。到10月故事变成下修。扩产之后利润率可能守不住30%或40%，后年利润可能下跌。估值和逻辑一起坏，很多人在10月底割肉。他的框架要明年好于今年，而且后年好于明年。这能避开一些周期亏损，避不开全部。",
        ],
        "mental_model": {
            "name": "北极星价格 × 15到20倍 × 后年",
            "components": "品牌、互联网边际、专利、规模成本，都可以是好公司。没有一个回答这笔买得好不好。去读买卖双方自由定出的价格。茅台二手批价、二手手机、GPU租赁、玩具盲盒。茅台官方价1499。二手2500是对未来提价的预付，应该超过20倍。从3000往2000掉还站不住，是在股价承认之前离开的理由。更好更便宜的下一代车是同一信号反过来。然后再问后年是不是还在涨。2026年5月说是。10月，利润率可能守不住30%或40%，说不是。",
            "application": "600519.SZ是批价，不是一个新的目标价。AAPL是二手手机还保不保值。9992.HK是二手价先破他就会卖的那个盒子。NVDA的租赁价是同一把尺子，用在他明说不持有的名字上。LI是往下掉的星，下一代L9比上一代便宜。",
        },
        "key_insights": [
            {"view": "倍数跟着二手价走。", "question": "茅台什么时候该超过20倍？", "answer": "二手批价2500、官方价1499的时候，缺口是预付的提价。不增长的公司是15到20倍。批价从3000往2000破、站不住，他就先走开。"},
            {"view": "二手价可以领先股票。", "question": "什么会让他卖？", "answer": "旗舰GPU租赁价崩掉，二手手机不保值，或者泡泡玛特的盒子二手价先崩、股票还没动。他自己500到800买过后来几十块的玩具。月礼从1500掉到300是信号，不是屏幕上的报价。"},
            {"view": "只有明年是不够的。", "question": "10月坏在哪里？", "answer": "5月还是明年远好于今年，有的名字只有20倍。到10月，扩产之后利润率可能守不住30%或40%，后年可能下跌。人在这个双杀里卖出。"},
        ],
        "golden_quotes": quotes,
        "review_notes": "| v4.10 window 投资实战派 E213",
    })
    dump(ROOT / f"data/approved/{eid}.json", en)
    dump(ROOT / f"data/approved/zh/{eid}.json", zh)
    validate_file(ROOT / f"data/approved/{eid}.json")


if __name__ == "__main__":
    main()
