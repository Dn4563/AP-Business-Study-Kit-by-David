"""Unit 2 FRQ practice (4 questions), in the format of the class's Unit 2 test: a scenario with data, then lettered
parts that ask you to identify (i) and then explain (ii); each i or ii is worth 1 point. Written for the kit from the
Unit 2 cards (class slides, notes and the Unit 2 practice test's style); every company is made up and no test
question is copied. The midterm has 2 FRQs on Unit 2 (VERIFY the exact format with your teacher). Each part has a
model answer and a key-word checklist ("check": every group needs one of its words), so the checker marks it;
I got it / I missed it and Gemini still work. npm test checks that every model answer passes its own checklist."""
from lib import tsrc, src

FRQ_TIPS = [
    "Like the class test: (i) asks you to identify something in one clear sentence; (ii) asks you to explain, so use \"because\" and a fact from the scenario.",
    "Show your math: the formula, the numbers you used and the answer with its unit ($, %).",
    "Use the scenario's numbers. An answer that would fit any company usually misses the point.",
    "The checker only looks for key ideas. If you said it another way, use I got it, or grade it with Gemini.",
]

SF = {
    "F1": tsrc(
        "Harbor Climbing Gym",
        "Practice scenario: customers, influence, research and value.",
        [
            "Harbor Climbing Gym opened three years ago in a college town of 50,000 people, where two universities enroll about 25,000 students. Most members are students aged 18 to 24 who describe themselves as adventurous and social; many post videos of their climbs, and the gym is busiest on weekday evenings when friends arrive in groups.",
            "Every new visitor gets a free first visit with shoe rental and a ten-minute safety talk. Members pay $70 a month. An optional Saturday beginner class teaches basic technique and introduces new members to each other, but only about one in five new members attends.",
            "Last year Harbor spent $9,000 on social media ads and a booth at the universities' welcome fairs and gained 120 new members. It also spent $6,000 replacing worn climbing holds. The average member stays 15 months. A second climbing gym will open across town next fall.",
            "Harbor asked members who cancelled why they left:",
        ],
        [["Main reason for cancelling", "Share of members"], ["Felt out of place among experienced climbers", "44%"],
         ["Too expensive", "21%"], ["Moved away", "20%"], ["Other", "15%"]],
    ),
    "F2": tsrc(
        "Glow Skincare's next $1,000",
        "Practice scenario: promotion metrics.",
        [
            "Glow Skincare sells face cream online. Last month it ran an Instagram ad campaign and an email campaign to its subscriber list. The list has 20,000 subscribers, and every one of them already receives each email.",
            "Next month Glow has $1,000 more to spend. Plan A puts it all into more emails to the same list. Plan B puts it all into Instagram ads.",
        ],
        [["Campaign", "Ad spend", "Impressions", "Clicks", "Purchases", "Revenue"],
         ["Instagram ads", "$2,000", "200,000", "4,000", "200", "$8,000"],
         ["Email to subscribers", "$500", "20,000", "1,000", "100", "$3,000"]],
    ),
    "F3": tsrc(
        "Maple & Moss candles",
        "Practice scenario: pricing.",
        [
            "Maple & Moss makes soy candles for $8 each. Several big brands sell similar candles for about $16, and shoppers say Maple & Moss's look and smell about the same. Last month the owners tested four prices in different weeks:",
        ],
        [["Price", "$14", "$16", "$20", "$24"], ["Candles sold per month", "1,100", "1,000", "550", "300"]],
    ),
    "F4": src(
        "BoardCraft skateboards",
        "Practice scenario: life cycle and channels.",
        [
            "BoardCraft makes handmade skateboards that sell for $250, only through its own website. Sales grew fast for three years, but four rivals now sell similar boards for less, and BoardCraft's sales have leveled off.",
            "A national sporting goods chain with 400 stores has offered to carry BoardCraft boards. The chain would pay BoardCraft $150 per board and decide where the boards go in each store.",
        ],
    ),
}


def part(k, prompt, model, check, labels):
    assert len(check) == len(labels), prompt
    return {"k": k, "prompt": prompt, "model": model, "check": check, "checkLabels": labels}


QF = [
    {"id": "FRQ-1", "src": "F1", "topic": "2.1-2.3 Customers, influence and research", "title": "Harbor Climbing Gym (9 points)", "stem": "Use the Harbor Climbing Gym scenario.",
     "parts": [
         part("Ai", "(A)(i) Identify one demographic characteristic and one psychographic characteristic of Harbor's target customers.",
              "Demographic: university students aged 18 to 24. Psychographic: they see themselves as adventurous and social.",
              [["18", "student", "students", "age", "aged", "college", "university"], ["adventurous", "social", "post videos", "friends"]],
              ["Gives a demographic trait", "Gives a psychographic trait"]),
         part("Aii", "(A)(ii) Explain how Harbor could use a customer profile built on these traits to design ONE marketing element (advertising, pricing or branding).",
              "Because the target is social, adventurous students who post videos, Harbor could run social media ads showing groups of friends climbing together, so the ads reach students where they are and match what they value.",
              [["ad", "ads", "advertising", "price", "pricing", "brand", "branding"], ["social media", "students", "friends", "groups", "adventurous", "videos"]],
              ["Names a marketing element", "Ties it to the profile"]),
         part("B", "(B) Identify the principle of influence that the free first visit draws on, and explain why it may lead visitors to buy a membership.",
              "Reciprocity: visitors get something of value for free (a visit and shoe rental), so they feel they should return the favor by joining.",
              [["reciprocity"], ["free", "gift", "return the favor", "owe", "give back"]],
              ["Names reciprocity", "Explains the feeling of owing"]),
         part("Ci", "(C)(i) Identify a primary research method Harbor could use to test whether new members who take the beginner class stay longer.",
              "An experiment: invite half of new members to the beginner class and compare how long they stay with the other half.",
              [["experiment", "a/b", "track", "compare", "observation"]],
              ["Names a primary method"]),
         part("Cii", "(C)(ii) Explain why the method you identified fits the kind of data Harbor needs.",
              "Harbor needs to know what members actually do, how long they stay, not just what they say, and an experiment measures real behavior and compares the two groups.",
              [["actually do", "real behavior", "behavior", "how long", "measures", "compare"]],
              ["Explains it measures real behavior"]),
         part("Di", "(D)(i) Calculate Harbor's customer acquisition cost. Show your work.",
              "CAC = marketing, advertising and sales spending ÷ new members = $9,000 ÷ 120 = $75. The $6,000 for climbing holds isn't an acquisition cost.",
              [["$75", "75 dollars", "75 per"]], ["Gets a $75 CAC"]),
         part("Dii", "(D)(ii) Using the table, explain how improving relationships with new members could affect Harbor's profits.",
              "44% of members who left felt out of place among experienced climbers. If the beginner class helps new members feel welcome, more stay longer, which raises lifetime value ($70 a month for more months) and profit before the new gym opens.",
              [["44%", "44 percent", "out of place"], ["stay longer", "lifetime value", "clv", "keep more", "retain", "fewer cancel"]],
              ["Uses the table", "Links it to lifetime value or retention"]),
         part("E", "(E) Explain one reason market research might fail to predict how Harbor's members will actually respond.",
              "People may say one thing in a survey but act differently, for example saying they'd take a class and then not showing up, so stated answers don't always predict behavior.",
              [["say", "said", "survey", "stated"], ["act differently", "not show", "don't show", "behavior", "actually"]],
              ["Mentions what people say", "Contrasts it with what they do"]),
     ]},
    {"id": "FRQ-2", "src": "F2", "topic": "2.7 Promotion", "title": "Glow Skincare (5 points)", "stem": "Use the Glow Skincare scenario.",
     "parts": [
         part("A", "(A) Calculate each campaign's conversion rate (purchases ÷ clicks). Show your work.",
              "Instagram: 200 ÷ 4,000 = 5%. Email: 100 ÷ 1,000 = 10%.",
              [["5%", "5 percent", "0.05"], ["10%", "10 percent", "0.10", "0.1"]], ["Instagram 5%", "Email 10%"]),
         part("B", "(B) Calculate the extra revenue Plan B would bring if Instagram's return on ad spend stays the same.",
              "Instagram's ROAS is $8,000 ÷ $2,000 = 4, so $1,000 more could bring about $1,000 × 4 = $4,000.",
              [["$4,000", "4,000", "4000"]], ["Gets $4,000"]),
         part("Ci", "(C)(i) Recommend Plan A or Plan B.",
              "Plan B, the Instagram ads.",
              [["plan b", "instagram"]], ["Recommends Plan B"]),
         part("Cii", "(C)(ii) Explain why the campaign with the higher ROAS may still be the worse choice for the extra money.",
              "Email has the higher ROAS (6 vs. 4), but all 20,000 subscribers already get every email, so more email spending can't reach new buyers; Instagram can reach new people.",
              [["20,000", "already", "every subscriber", "all subscribers", "whole list", "same list"], ["new buyers", "new people", "new customers", "reach"]],
              ["Notes the list is fully reached", "Explains it can't reach new buyers"]),
     ]},
    {"id": "FRQ-3", "src": "F3", "topic": "2.5 Price", "title": "Maple & Moss (4 points)", "stem": "Use the Maple & Moss scenario.",
     "parts": [
         part("A", "(A) Calculate the markup and the profit margin at $20. Show your work.",
              "Markup = ($20 − $8) ÷ $8 × 100 = 150%. Margin = ($20 − $8) ÷ $20 × 100 = 60%.",
              [["150%", "150 percent"], ["60%", "60 percent"]], ["Markup 150%", "Margin 60%"]),
         part("B", "(B) Using the data, identify whether demand is elastic or inelastic between $16 and $20, and explain what happens to monthly revenue.",
              "Elastic: raising the price from $16 to $20 cuts sales from 1,000 to 550, so revenue falls from $16,000 to $11,000.",
              [["elastic"], ["16,000", "11,000", "falls", "drops", "decreases", "lower revenue"]],
              ["Says elastic", "Shows revenue falls"]),
         part("C", "(C) Recommend one pricing strategy (cost-based, value-based, competitive or penetration) and explain why it fits Maple & Moss.",
              "Competitive pricing near $16, because shoppers see the candles as about the same as big brands' and demand is elastic, so pricing above rivals loses many buyers.",
              [["competitive"], ["same", "similar", "elastic", "rivals", "big brands", "lose"]],
              ["Recommends competitive pricing", "Justifies it with the scenario"]),
     ]},
    {"id": "FRQ-4", "src": "F4", "topic": "2.4 and 2.6 Product and place", "title": "BoardCraft (4 points)", "stem": "Use the BoardCraft scenario.",
     "parts": [
         part("A", "(A) Identify the stage of the product life cycle BoardCraft's boards are in, and give one piece of evidence.",
              "Maturity: sales have leveled off after three years of fast growth, and four rivals now sell similar boards for less.",
              [["maturity", "mature"], ["leveled", "level off", "levelled", "rivals", "competitors", "slowed", "flat"]],
              ["Names maturity", "Gives evidence"]),
         part("B", "(B) Should BoardCraft add the sporting goods chain (an indirect channel)? Give one benefit and one cost.",
              "Benefit: the boards reach far more customers in 400 stores. Cost: BoardCraft gets $150 instead of $250 per board, and the chain decides where boards go, so it loses control of display.",
              [["reach", "400", "more customers", "more stores", "wider"], ["$150", "150", "less money", "per board", "control", "display", "shelf"]],
              ["Gives a benefit (reach)", "Gives a cost (less money or control)"]),
         part("C", "(C) Describe one product change that could extend this stage.",
              "Launch new board designs or custom art options to differentiate BoardCraft from cheaper rivals and keep buyers interested.",
              [["new", "design", "designs", "custom", "feature", "features", "differentiate", "innovat", "innovation", "version"]],
              ["Describes a product change"]),
     ]},
]


def frq_questions():
    return [{"id": q["id"], "type": "frq", "topic": q["topic"], "title": q["title"], "stem": q["stem"],
             "src": q["src"], "data": [], "parts": q["parts"]} for q in QF]
