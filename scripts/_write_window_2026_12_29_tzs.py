#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TZS E217–E219."""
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


def ep217():
    eid = "tzs-ep217"
    quotes = ["我叫刘小春", "信贷资产基本上是占了50%左右", "利息收入还是占有它的60%左右"]
    check(eid, quotes)
    meta = {
        "episode_number": 217,
        "title": "The Bank Business — Liu Xiaochun, former Zheshang Bank president",
        "guest": "Liu Xiaochun",
        "guest_role": "Former president, China Zheshang Bank",
        "date": "2026-12-20",
        "duration_minutes": 89,
        "youtube_url": "",
        "links": {"apple_podcasts": APPLE, "xiaoyuzhou": "https://www.xiaoyuzhoufm.com/episode/6b27bc8df59d3cbe227109b2"},
    }
    concl = (
        "Liu Xiaochun spent more than 30 years at Agricultural Bank of China, then was "
        "president of Zheshang Bank until 2018. Interest income is still about 60 percent "
        "of a bank, in China and in the United States. Credit is only about half of Chinese "
        "bank assets, so bond holdings have their own bad-asset rate. A 1 to 2 billion yuan "
        "ten-year loan can look cheap to service and still be the wrong shape, because "
        "deposits can be demanded. Household wealth has moved since 2000. The US shift into "
        "funds is a comparison, not a timetable."
    )
    bg = (
        "E217, published Dec 20, taped Dec 6, about 89 minutes, recorded in person. Yongqing "
        "with Liu Xiaochun. Whisper hears Zheshang as Zheshan and Yongqing as Youqing. The new "
        "book is on the Chinese path of financial reform. Not a stock pitch."
    )
    facts = [
        (
            "The career is the credential. Shanghai school, sent down to the countryside, "
            "Shanghai University of Finance and Economics in 1978, then Agricultural Bank of "
            "China: a county branch, the Zhejiang branch, the head office, and about nine years "
            "across two spells in Hong Kong. The last post was president of Zheshang Bank. He "
            "stepped down in 2018 and has since worked on policy research, including at the "
            "Shanghai Advanced Institute of Finance. The book is the occasion. The hour covers "
            "the bank business and its cycle, household wealth, and a China-US comparison."
        ),
        (
            "Read more than the loan book. Capital adequacy is the cushion, and a cushion that "
            "is too thick is also low leverage. The spread is still the main income, about 60 "
            "percent, in China and in the United States, even when Americans talk up fee income. "
            "Cost to income is the third number. Asset quality used to mean the non-performing "
            "loan ratio. Credit is about 50 percent of Chinese bank assets, and at some banks "
            "less, so the other half matters. The weak assets in that half sit mostly in bond "
            "investment. A president who only watches loans is watching half the sheet. A 1 to "
            "2 billion yuan loan for ten years can be run by two or three relationship managers "
            "and look cheap next to a pile of 100,000 to 200,000 yuan small-business loans. "
            "Cheap to service is not the same as safe to fund, because deposits can be demanded "
            "while the loan sits for a decade."
        ),
        (
            "Household wealth is the other cycle. Before 2000, he says, most Chinese households "
            "had little money, so the deposit base was small. Twenty years later the stock of "
            "wealth is a different object, and deposit rates have been falling. The host asks "
            "whether savings are leaving banks for equities, bonds, or a mix, the way the United "
            "States moved into funds and stocks in the 1980s and 1990s. Liu says the structure "
            "has changed. He does not treat the American path as a timetable China must follow. "
            "The bank still sits on the public deposit, and that is why a long loan and a "
            "demand deposit have to be read together."
        ),
    ]
    mental = {
        "name": "Spread × the other half of the assets × deposits that can leave",
        "components": (
            "Start with the spread, about 60 percent of income, then capital, cost, and asset "
            "quality. Do not stop at the loan NPL. Credit is about half the assets. Bond "
            "holdings are where the other bad assets hide. A ten-year loan of 1 to 2 billion "
            "yuan is cheap to watch and still has to be funded by deposits that can be "
            "withdrawn. Household wealth was small before 2000 and is not small now. Falling "
            "deposit rates are why the host asks about a move into stocks. The US move into "
            "funds is a comparison, not a schedule."
        ),
        "application": (
            "2016.HK is the bank he ran until 2018, the case rather than a new buy. The "
            "operating read is the spread, the non-loan half of the assets, and whether long "
            "loans are funded by sticky deposits. Do not underwrite a Chinese bank on the "
            "loan book alone."
        ),
    }
    insights = [
        {"view": "The spread is still the business.", "question": "What still pays a bank?",
         "answer": "Interest income, about 60 percent, in China and in the United States. Fee income can be larger in the US and the spread is still the core."},
        {"view": "Loans are about half the assets.", "question": "What does the NPL ratio miss?",
         "answer": "Credit is about 50 percent of assets, sometimes less. The other half, especially bonds, has its own bad-asset problem. A president who only watches loans is watching half the bank."},
        {"view": "A cheap loan can still be the wrong shape.", "question": "Why is a ten-year billion-yuan loan not automatically good?",
         "answer": "Two or three managers can watch it. Deposits that fund it can be demanded. Service cost is not funding risk."},
    ]
    invest = [
        {"ticker": "2016.HK", "company": "China Zheshang Bank", "direction": "Long", "confidence": "Low",
         "thesis": "The bank he ran until 2018, used as the case for reading a balance sheet — low",
         "rationale": "Not a price target. The hour is how to read spread, the non-loan assets, and deposit funding."},
    ]
    chrono = {"subject": "Liu Xiaochun · Zheshang · bank balance sheet", "events": [
        {"date": "1978", "event": "Enters Shanghai University of Finance and Economics"},
        {"date": "1980s", "event": "Joins Agricultural Bank of China"},
        {"date": "2000s", "event": "About nine years across two Hong Kong spells"},
        {"date": "2018", "event": "Steps down as president of Zheshang Bank"},
        {"date": "2026-12-06", "event": "Taping"},
        {"date": "2026-12-20", "event": "E217 publishes"},
    ]}
    en = en_std(eid, "Practical Investments", "Yongqing", meta, 3,
                ["2016.HK", "Private:Agricultural Bank of China", "Private:Zheshang Bank"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window TZS E217", "whisper-small")
    # keywords must be company tags; 2016.HK is the listing. Replace the private duplicates.
    en["keywords"] = ["2016.HK", "Private:Agricultural Bank of China", "Private:Zheshang Bank"]
    zh_meta = dict(meta)
    zh_meta.update(title="E217 银行的生意和银行股投资｜永庆对话刘晓春", guest="刘晓春", guest_role="原浙商银行行长")
    zh = dict(en)
    zh.update({
        "podcast": "投资实战派", "host": "永庆", "metadata": zh_meta,
        "conclusion": "刘晓春在农业银行做了三十多年，其中香港大约九年，后来任浙商银行行长，2018年退下。利息收入仍大约占银行的60%，中国和美国都是，哪怕美国非息收入更高。信贷大约只占中国银行资产的一半，有的还不到，另一半尤其是债券投资有自己的不良。一笔10亿到20亿、十年期的贷款，维护起来可以很便宜，但存款随时要付，形状仍可能不对。2000年以前多数人没多少钱可存。美国居民财富转向基金和股票，是他愿意拿来比较、但不肯照搬的路径。",
        "background": "E217，12月20日发布，12月6日录，大约89分钟，线下录。永庆对话刘晓春。Whisper把浙商听成浙山，把永庆听成友庆。新书谈金融改革的中国路径。不是荐股。",
        "important_facts": [
            "履历就是资格。上海读书，下乡，1978年考上上海财经大学学金融，然后进农业银行：支行、省分行、总行，香港分行两段大约九年。最后几年任浙商银行行长，2018年退下，之后做政策研究，包括上海高级金融学院。书是由头。这一小时谈银行生意和周期、居民财富，以及中美比较。",
            "不要只看贷款账。资本充足率是垫子，垫子太厚也意味着杠杆太低。利差仍是主要收入，大约60%，中国和美国都是，哪怕美国人强调非息。成本收入比是第三个数。资产质量过去主要看贷款不良率。信贷大约占中国银行资产的50%，有的行还不到，所以另一半也要看。这一半里的坏资产主要在债券投资。只盯贷款的行长，看的是半张表。一笔10亿到20亿、十年期的贷款，两三个客户经理就能管，对比十万二十万的小微贷款显得便宜。维护便宜不等于资金安全，因为贷款放十年，存款随时可能要付。",
            "居民财富是另一条周期。他说2000年以前，多数中国家庭实际上没多少钱，存款也就那么一点。二十多年后财富存量已经不是同一个东西，存款利率又在下降。主持人问储蓄会不会离开银行，去权益、固收或两者，像美国在80年代和90年代转向基金和股票。刘说结构已经变了。他不把美国的路径当成中国必须走的时间表。银行仍坐在公众存款上，所以长期贷款和活期存款要放在一起读。",
        ],
        "mental_model": {
            "name": "利差 × 资产的另一半 × 会离开的存款",
            "components": "先看利差，大约占收入60%，再看资本、成本和资产质量。不要停在贷款不良率。信贷大约是资产的一半。债券持仓是另一半坏资产藏身的地方。一笔十年期、10亿到20亿的贷款，盯着便宜，仍要靠可能被取走的存款来支撑。2000年以前居民财富很少，现在不是。存款利率下降，是主持人问钱会不会进股市的原因。美国转向基金是比较，不是时间表。",
            "application": "2016.HK是他做到2018年的那家银行，是案例，不是新的买入。经营上要读的是利差、非贷款的那一半资产，以及长期贷款是不是由黏的存款支撑。不要只凭贷款账给一家中国银行定价。",
        },
        "key_insights": [
            {"view": "利差仍是这门生意。", "question": "银行还靠什么赚钱？", "answer": "利息收入，大约60%，中国和美国都是。美国非息可以更高，利差仍是核心。"},
            {"view": "贷款大约是资产的一半。", "question": "不良贷款率漏掉了什么？", "answer": "信贷大约占资产50%，有的还不到。另一半尤其是债券，有自己的不良问题。只盯贷款的行长，看的是半家银行。"},
            {"view": "便宜的贷款仍可能形状不对。", "question": "为什么十年期的十亿贷款不自动是好事？", "answer": "两三个经理就能盯。支撑它的存款可能被取走。维护成本不是资金风险。"},
        ],
        "golden_quotes": quotes,
        "review_notes": "| v4.10 window 投资实战派 E217",
    })
    pair(eid, en, zh)


def ep218():
    eid = "tzs-ep218"
    quotes = ["官方领导价1499", "二手交易价格之前都有到3000块钱", "出厂价从696提到了1169"]
    check(eid, quotes)
    meta = {
        "episode_number": 218,
        "title": "North-Star Prices — David on the Buy Side",
        "guest": "David",
        "guest_role": "Host, answering Sensei",
        "date": "2026-12-22",
        "duration_minutes": 61,
        "youtube_url": "",
        "links": {"apple_podcasts": APPLE, "xiaoyuzhou": "https://www.xiaoyuzhoufm.com/episode/6b2a8b17ee39310e2e09c625"},
    }
    concl = (
        "David defines a north-star indicator as a price many buyers and sellers set, plus "
        "the volume behind it. Moutai official price is 1,499 yuan and barely moves. The "
        "secondary price once reached 3,000, a gap distributors kept and room to raise. In "
        "November 2023 the ex-factory price went from 969 to 1,169, about 20 percent, and "
        "the stock closed weak because the secondary quote was already falling. Meituan "
        "delivery is profit per order: at 100 million orders a day, 0.5 yuan is about 18 "
        "billion a year."
    )
    bg = (
        "E218, Dec 22, about 61 minutes. David with Sensei asking. Whisper hears north star "
        "as Beijing indicator. This is the follow-up to the Free Progress crossover. David "
        "calls the frame a personal attempt, not a finished system. Not a product pitch."
    )
    facts = [
        (
            "The definition is a traded price, not a slogan. David says the indicator is not "
            "a physics concept, so the definition is not exact. To count, the price has to be "
            "set by many buyers and many sellers, with volume behind it. It fits large "
            "companies better than small ones. The official Moutai price is a poor signal "
            "because it stays fixed, and allocation rules strip more information out of it. "
            "The secondary price of 53-degree Feitian is the operating signal: product power, "
            "and how much of the profit the company is not capturing."
        ),
        (
            "The gap is the raise the company has not taken. Official price 1,499. Secondary "
            "price once 3,000. Distributors and scalpers took the difference. If Moutai lifts "
            "the official price or the wholesale price, it can keep more of that profit, and "
            "the multiple can expand. In that window the current profit is understated. "
            "November 2023 is the counterexample. The ex-factory price rose from 969 to 1,169, "
            "about 20 percent, a direct lift to revenue and earnings per share. The stock "
            "opened high and closed low, and the longer tape was already a downtrend, because "
            "the secondary wholesale price was falling. A price hike that does not show up in "
            "the secondary quote is not the same signal as a gap that is still wide."
        ),
        (
            "Other companies need a different star. Pop Mart, when Labubu was hot, showed "
            "demand that could hold volume and price into the next stage, and even had room "
            "to raise price. A secondary price a bit above the first-hand price means the "
            "product is tight and the operating print is strong in that window. Meituan is "
            "not a bottle. Delivery is the largest piece, next to in-store and hotel. The "
            "star is profit per delivery order. At about 100 million orders a day, 0.5 yuan "
            "of profit is about 50 million a day and about 18 billion a year. One yuan a "
            "order is about 36.5 billion a year. The unit profit is the number that moves "
            "the company, not a brand premium on a bottle."
        ),
    ]
    mental = {
        "name": "Traded price × the gap × profit per order",
        "components": (
            "A north star is a price many people trade, with volume. Moutai official 1,499 "
            "does not move, so read the secondary Feitian price. A 3,000 secondary price is "
            "uncaptured profit and room to raise. The November 2023 hike from 969 to 1,169 "
            "lifted earnings and the stock still closed weak, because the secondary quote "
            "was falling. Pop Mart is the same bottle logic. Meituan is profit per order: "
            "0.5 yuan times 100 million orders a day is about 18 billion a year. One yuan is about 36.5 billion."
        ),
        "application": (
            "600519.SZ is the secondary quote, and the 2023 hike is the case where the quote "
            "disagreed with the announcement. 9992.HK is the Labubu secondary price. 3690.HK "
            "is profit per delivery order. None of the three is a new target. The action is "
            "to read the traded price before the reported profit."
        ),
    }
    insights = [
        {"view": "The official price hides the signal.", "question": "Why not use Moutai list price?",
         "answer": "It stays at 1,499 and allocation rules strip information. The secondary Feitian price is what buyers and sellers actually clear. It once reached 3,000."},
        {"view": "A hike can be bad news.", "question": "What happened in November 2023?",
         "answer": "Ex-factory price rose from 969 to 1,169, about 20 percent. Earnings went up. The stock opened high and closed low, and the secondary wholesale price was already falling."},
        {"view": "Meituan is a unit profit, not a bottle.", "question": "What is the delivery star?",
         "answer": "Profit per order. At 100 million orders a day, 0.5 yuan is about 18 billion a year and 1 yuan is about 36.5 billion."},
    ]
    invest = [
        {"ticker": "600519.SZ", "company": "Kweichow Moutai", "direction": "Long", "confidence": "Low",
         "thesis": "Secondary Feitian price versus an official 1,499, including the 2023 hike — low",
         "rationale": "A wide gap is uncaptured profit. A hike while the secondary price falls is not the same signal."},
        {"ticker": "9992.HK", "company": "Pop Mart", "direction": "Long", "confidence": "Low",
         "thesis": "Labubu secondary price above the first-hand price means the product is tight — low",
         "rationale": "Same bottle logic as Moutai, in the window when the toy was scarce."},
        {"ticker": "3690.HK", "company": "Meituan", "direction": "Long", "confidence": "Low",
         "thesis": "Profit per delivery order, about 18 billion a year at 0.5 yuan and 100 million orders a day — low",
         "rationale": "The star is unit profit, not a brand premium."},
    ]
    chrono = {"subject": "David · north-star price · Moutai Meituan Pop Mart", "events": [
        {"date": "2023-11", "event": "Moutai ex-factory price rises from 969 to 1,169"},
        {"date": "2026-11-29", "event": "David introduces the north star on Free Progress"},
        {"date": "2026-12-22", "event": "E218 publishes, the longer buy-side version"},
        {"date": "2026-12-22", "event": "Sensei asks him to define the indicator"},
        {"date": "2026-12-22", "event": "Moutai, Pop Mart, and Meituan are the worked examples"},
    ]}
    en = en_std(eid, "Practical Investments", "David", meta, 3,
                ["600519.SZ", "9992.HK", "3690.HK"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window TZS E218", "whisper-small")
    zh_meta = dict(meta)
    zh_meta.update(title="E218 买方视角：北极星指标｜David", guest="David", guest_role="主理人，Sensei提问")
    zh = dict(en)
    zh.update({
        "podcast": "投资实战派", "host": "David", "metadata": zh_meta,
        "conclusion": "David把北极星定义成很多买家和卖家共同定出来的价格，再加上背后的成交量。茅台飞天是干净的例子。官方价1499，几乎不动，所以藏住了信息。二手价曾经到过3000。这个缺口是经销商和黄牛拿走的利润，也是茅台提价的空间。2023年11月出厂价从969提到1169，大约20%，股价高开低走，因为二手批价已经在往下走。泡泡玛特的拉布布是同一道测试：二手价高于一手价，说明货紧。美团外卖是另一颗星，看每单利润。一天一亿单，每单五毛大约一年180亿，每单一块大约一年365亿。",
        "background": "E218，12月22日，大约61分钟。David，Sensei提问。Whisper把北极星听成北京指标。这是自由进度条串台之后的加长版。David称这是个人尝试，不是完成的体系。不是荐股。",
        "important_facts": [
            "定义是成交出来的价格，不是口号。David说这个指标不是物理概念，所以定义没那么精确。要算数，价格得由很多买家和很多卖家定出来，背后有成交量。它对大公司比对小公司更合适。茅台官方价是差的信号，因为它长期不动，配货规则又拿走更多信息。53度飞天的二手价才是经营信号：产品势能，以及公司没有拿到的那部分利润。",
            "缺口是公司还没拿走的提价。官方价1499。二手价曾经到3000。经销商和黄牛拿走了差额。如果茅台提高官方价或一批价，就能留下更多利润，估值也可以扩张。在那个窗口，当下的利润被低估了。2023年11月是反例。出厂价从969提到1169，大约20%，直接抬高收入和每股收益。股价高开低走，更长的走势已经在下跌，因为二手批价在往下走。二手价没有跟上的提价，和缺口仍然很宽，不是同一个信号。",
            "别的公司要换一颗星。泡泡玛特在拉布布火的时候，显示出需求能把销量和单价带到下一阶段，甚至有涨价空间。二手价略高于一手价，说明货紧，那个窗口的经营是强的。美团不是一瓶酒。外卖是最大的一块，旁边是到店和酒旅。星是每单外卖的利润。大约一天一亿单，每单五毛是一天大约五千万、一年大约180亿。每单一块大约一年365亿。推动公司的是单位利润，不是瓶子上的品牌溢价。",
        ],
        "mental_model": {
            "name": "成交价 × 缺口 × 每单利润",
            "components": "北极星是很多人成交的价格，带着量。茅台官方价1499不动，所以去读飞天二手价。二手3000是没拿到的利润和提价空间。2023年11月从969提到1169，利润上去了，股价仍收弱，因为二手批价在跌。泡泡玛特是同一套瓶子逻辑。美团是每单利润：五毛乘一天一亿单，大约一年180亿。",
            "application": "600519.SZ是二手价，2023年那次提价是报价和公告不一致的案例。9992.HK是拉布布的二手价。3690.HK是每单外卖利润。三个都不是新的目标价。要做的是在报表利润之前先读成交价。",
        },
        "key_insights": [
            {"view": "官方价把信号藏住了。", "question": "为什么不用茅台标价？", "answer": "它停在1499，配货规则又拿走信息。飞天二手价才是买卖双方真正成交的价格。它曾经到过3000。"},
            {"view": "提价可以是坏消息。", "question": "2023年11月发生了什么？", "answer": "出厂价从969提到1169，大约20%。利润上去了。股价高开低走，二手批价已经在跌。"},
            {"view": "美团是单位利润，不是一瓶酒。", "question": "外卖的星是什么？", "answer": "每单利润。一天一亿单，五毛大约一年180亿，一块大约一年365亿。"},
        ],
        "golden_quotes": quotes,
        "review_notes": "| v4.10 window 投资实战派 E218",
    })
    pair(eid, en, zh)


def ep219():
    eid = "tzs-ep219"
    quotes = ["宁德时代就收购了Bump循环", "全球四块电池有一块就是它收的", "李仪能做到96.5%的回收率"]
    check(eid, quotes)
    meta = {
        "episode_number": 219,
        "title": "Brunp and Twenty Years of Battery Recycling — Lin Xueping",
        "guest": "Lin Xueping",
        "guest_role": "Industry researcher; author, on Brunp",
        "date": "2026-12-27",
        "duration_minutes": 134,
        "youtube_url": "",
        "links": {"apple_podcasts": APPLE, "xiaoyuzhou": "https://www.xiaoyuzhoufm.com/episode/6b31173843f8cfef37871668"},
    }
    concl = (
        "Lin Xueping tells Brunp as a recycler that became a materials company, starting "
        "with bicycle collection in Foshan. CATL bought it in 2015 and owns a bit more than "
        "50 percent. Revenue is near 50 billion yuan. One in four batteries recycled "
        "worldwide is the share he describes. Nickel, cobalt, and manganese come back at "
        "99.6 percent, lithium at 96.5. Black mass is about 48 percent of recycling cost. "
        "In about eight years the batteries from more than 10 million electric cars return."
    )
    bg = (
        "E219, published Dec 27, taped Dec 19, about 134 minutes. Yongqing with Lin Xueping. "
        "Whisper hears Lin as Li Xueping and Brunp as Bangpu or Bump. The new book is on "
        "Brunp and the rise of Chinese new energy. Lin does field research on how a "
        "technology route becomes a strategy. Not a product pitch."
    )
    facts = [
        (
            "The origin is a collection route, not a mine. Lin says the Foshan company "
            "started with people riding bicycles through the streets to buy batteries. It "
            "became the hidden champion of Chinese traction-battery recycling. Yongqing "
            "cites public figures: about 50 billion yuan of revenue, a China top-500 name "
            "around rank 300, and a business that now includes cathode materials and mines "
            "as well as recycling. CATL owns a bit more than 50 percent. Most of the "
            "recycling inside CATL is Brunp. In 2015, when traction batteries were not yet "
            "a famous industry, CATL bought the recycler. Lin says no other CATL subsidiary "
            "has a shape this wide. Days before the tape, CATL added capital to a Jiangxi "
            "cathode company, which he reads as the same urge to control upstream material."
        ),
        (
            "The share and the recovery rate are the operating claims. Lin says that of "
            "every four batteries recycled in the world, one is Brunp. The route changed "
            "with the battery: lead-acid, then ternary, then the metals inside. In 2017 "
            "Brunp was already making ternary cathode, the 5-series, and in 2018 the "
            "8-series high-nickel step. Recovery is a chemical-engineering skill, closer "
            "to rare-earth separation than to scrap dealing. Nickel, cobalt, and manganese "
            "recovery is 99.6 percent, from 98. Lithium is 96.5 percent. The extra 1.6 "
            "points on nickel, cobalt, and manganese matter because those metals are the "
            "valuable part of ternary black mass. Black mass is about 48 percent of "
            "recycling cost. Half the cost is the feedstock."
        ),
        (
            "The volume is still coming. Yongqing says that in about eight years the "
            "batteries from more than 10 million electric cars arrive on the market, which "
            "is why recycling stops being a side trade. Lin treats the industry as one "
            "people had filed as backward, and the recovery rates as the correction. "
            "Whether that lowers dependence on mines is a question he leaves open for the "
            "later part of the hour. The book frame is a marginal industry that rode the "
            "battery build-out and then extended into cathode and ore. China, in the host "
            "open, accounts for about a third of global value added in the wider industrial "
            "picture Lin uses. The company story is the recycling share, the CATL stake, "
            "and the metal that comes back at 99.6 and 96.5 percent."
        ),
    ]
    mental = {
        "name": "One in four × 99.6 percent × CATL at just over half",
        "components": (
            "Start from the bicycle collection route, then the 2015 purchase, when CATL "
            "bought a recycler before traction batteries were famous. Ownership is a bit "
            "over 50 percent. Revenue near 50 billion yuan is the public scale. One battery "
            "in four recycled worldwide is the share claim. Nickel, cobalt, and manganese "
            "at 99.6 percent, and lithium at 96.5, are the process claim. Black mass at "
            "about 48 percent of cost is why 1.6 extra points of metal pay. More than 10 "
            "million cars of batteries arriving over about eight years is the volume still "
            "ahead. Cathode in 2017 and 2018 is the extension, not a different company. "
            "The Foshan start, the 2015 purchase, the 50 billion yuan revenue, and the "
            "recovery rates are one chain. A recycler that only shreds batteries does not "
            "get the 1.6 points of nickel, cobalt, and manganese, and those points sit on "
            "top of a feedstock that is already about half the cost. CATL adding capital "
            "to a Jiangxi cathode company days before the tape is the parent still buying "
            "upstream control, while Brunp is the subsidiary whose shape is recycling plus "
            "cathode plus ore. The book is the field notes on that chain, not a forecast "
            "of the lithium price."
        ),
        "application": (
            "300750.SZ is the parent, a bit over 50 percent of Brunp, and the buyer in 2015. "
            "Brunp itself is not separately listed on this tape. The operating read is "
            "recovery rate times black-mass cost, plus the wave of car batteries still to "
            "come. Do not treat the recycler as a scrap yard."
        ),
    }
    insights = [
        {"view": "CATL bought a recycler before the industry was famous.", "question": "When did Brunp become a CATL company?",
         "answer": "2015. CATL now owns a bit more than 50 percent. Public figures put revenue near 50 billion yuan, around rank 300 in the China top 500. The start was bicycle collection in Foshan. Most of the recycling inside CATL is Brunp. Days before the tape, CATL added capital to a Jiangxi cathode company, the same upstream urge, while Brunp remains the subsidiary with the wider shape."},
        {"view": "One battery in four is the share.", "question": "How large is the recycling position?",
         "answer": "Lin says of every four batteries recycled worldwide, one is Brunp. Nickel, cobalt, and manganese come back at 99.6 percent. Lithium at 96.5."},
        {"view": "Black mass is half the cost.", "question": "Why do 1.6 points of metal matter?",
         "answer": "Black mass is about 48 percent of recycling cost. Nickel, cobalt, and manganese are the valuable part of ternary black mass. Moving recovery from 98 to 99.6 keeps more of that value. Lithium at 96.5 percent is the other metal claim. Yongqing had filed the industry as backward before the book. The recovery rates are what changed that reading. More than 10 million cars of batteries over about eight years are why the volume is not a one-year scrap story."},
    ]
    invest = [
        {"ticker": "300750.SZ", "company": "CATL", "direction": "Long", "confidence": "Low",
         "thesis": "Just over 50 percent of Brunp, bought in 2015, the listed parent — low",
         "rationale": "The hour is about the recycler. CATL is the listed owner. Not a new price target."},
        {"ticker": "Private:Brunp", "company": "Brunp", "direction": "Long", "confidence": "Low",
         "thesis": "About 50 billion yuan of revenue, one in four recycled batteries, 99.6 percent metal recovery — low",
         "rationale": "Not separately listed. The operating claims are share, recovery rate, and the battery wave still coming."},
    ]
    chrono = {"subject": "Lin Xueping · Brunp · CATL recycling", "events": [
        {"date": "1990s", "event": "Collection starts in Foshan, batteries bought off bicycles"},
        {"date": "2015", "event": "CATL acquires Brunp"},
        {"date": "2017", "event": "Brunp is making ternary cathode, the 5-series"},
        {"date": "2018", "event": "High-nickel 8-series cathode step"},
        {"date": "2026-12", "event": "CATL adds capital to a Jiangxi cathode company, days before the tape"},
        {"date": "2026-12-19", "event": "Taping"},
        {"date": "2026-12-27", "event": "E219 publishes"},
    ]}
    en = en_std(eid, "Practical Investments", "Yongqing", meta, 3,
                ["300750.SZ", "Private:Brunp", "Private:CATL"],
                concl, bg, facts, mental, insights, invest, quotes, chrono,
                "| v4.10 window TZS E219", "whisper-small")
    en["keywords"] = ["300750.SZ", "Private:Brunp", "Private:Brunp Recycling"]
    zh_meta = dict(meta)
    zh_meta.update(title="E219 锂电池回收与邦普循环｜永庆对话林雪萍", guest="林雪萍", guest_role="产业研究者，《价值发现》作者")
    zh = dict(en)
    zh.update({
        "podcast": "投资实战派", "host": "永庆", "metadata": zh_meta,
        "conclusion": "林雪萍把邦普讲成一家从回收长成材料公司的企业。它从佛山骑车收电池开始。宁德时代2015年收购它，那时动力电池还不是显赫的生意，现在持股略高于50%。他引用的公开数字是邦普收入大约500亿，在中国500强里大约300名。全球回收的电池里四块有一块是他给的份额。镍钴锰回收率99.6%，从98%上来，锂是96.5%。黑粉大约占回收成本的48%，所以多回收的那几个点就是经济账。大约八年后，一千多万辆电动车的电池会回到市场上。",
        "background": "E219，12月27日发布，12月19日录，大约134分钟。永庆对话林雪萍。Whisper把林听成李雪平，把邦普听成帮普或Bump。新书讲邦普和中国新能源的崛起。林做田野，看技术路线怎么变成战略。不是荐股。",
        "important_facts": [
            "起点是收货路线，不是矿山。林说这家佛山公司从骑车走街串巷收电池开始，后来成为中国动力电池回收的隐形冠军。永庆引用公开资料：收入大约500亿，中国500强大约300名，业务已经包括正极材料和矿，不只是回收。宁德时代持股略高于50%。宁德时代内部的回收，大部分是邦普做的。2015年动力电池还不是显赫行业时，宁德时代买下了这家回收公司。林说宁德旗下没有第二家公司有这么宽的形态。录音前几天，宁德又给江西一家正极材料公司增资，他读成同一种控制上游材料的冲动。",
            "份额和回收率是经营上的说法。林说全球每回收四块电池，有一块是邦普收的。路线跟着电池变：铅酸，然后三元，然后电池里的金属。2017年邦普已经在做三元正极，5系，2018年是8系高镍。回收是化学工程能力，更接近稀土分离，不是收废品。镍钴锰回收率99.6%，从98%上来。锂是96.5%。镍钴锰多出来的1.6个百分点要紧，因为这些金属是三元黑粉里最值钱的部分。黑粉大约占回收成本的48%。一半成本是原料。",
            "量还在后面。永庆说大约八年后，一千多万辆电动车的电池会来到市场，所以回收不再是边角生意。林把这个行业说成人们曾经归档为落后的行业，回收率是纠正。这会不会降低对矿的依赖，他留到后半段。书的框架是一个边缘行业坐上电池扩张，再延伸到正极和矿。主持人开场里，林用的更大工业图景中，中国大约占全球增加值的三分之一。公司故事是回收份额、宁德的持股，以及以99.6%和96.5%回来的金属。",
        ],
        "mental_model": {
            "name": "四块里的一块 × 99.6% × 宁德持股略过半",
            "components": "从骑车收电池开始，然后是2015年的收购，那时宁德在动力电池出名之前买下一家回收公司。持股略高于50%。收入大约500亿是公开的规模。全球回收电池四块里一块是份额说法。镍钴锰99.6%、锂96.5%是工艺说法。黑粉约占成本48%，所以多出来的1.6个点的金属能赚钱。大约八年后一千多万辆车的电池，是还在前面的量。2017和2018年的正极是延伸，不是另一家公司。",
            "application": "300750.SZ是母公司，持有邦普略高于50%，也是2015年的买方。邦普本身在这期带子上没有单独上市。经营上要读的是回收率乘黑粉成本，再加上还没到来的汽车电池浪潮。不要把回收商当成废品站。",
        },
        "key_insights": [
            {"view": "宁德在行业出名之前买下了回收商。", "question": "邦普什么时候成为宁德的公司？", "answer": "2015年。宁德现在持股略高于50%。公开数字是收入大约500亿，中国500强大约300名。"},
            {"view": "四块电池里的一块是份额。", "question": "回收位置有多大？", "answer": "林说全球每回收四块电池，有一块是邦普。镍钴锰以99.6%回来。锂是96.5%。"},
            {"view": "黑粉是一半成本。", "question": "为什么1.6个点的金属要紧？", "answer": "黑粉大约占回收成本48%。镍钴锰是三元黑粉里值钱的部分。回收率从98%到99.6%，留下的是这部分价值。"},
        ],
        "golden_quotes": quotes,
        "review_notes": "| v4.10 window 投资实战派 E219",
    })
    pair(eid, en, zh)


if __name__ == "__main__":
    ep217()
    ep218()
    ep219()
