"""Unit 2 FRQ practice (4 questions). Written for the kit from the Unit 2 cards (class slides and worksheets);
every company is made up. The real AP Business midterm has 2 FRQs on Unit 2, but its format hasn't been posted,
so these follow the class tests' style: a scenario with data, then Identify / Calculate / Explain / Recommend parts
(VERIFY against a real FRQ). Each part has a model answer and a key-word checklist ("check": every group needs one
of its words), so the checker marks it; I got it / I missed it and Gemini still work. npm test checks that every
model answer passes its own checklist."""
from lib import tsrc

FRQ_TIPS = [
    "Answer each part on its own: a part that asks you to identify needs one clear sentence; explain needs a because.",
    "Show your math: write the formula, the numbers you used and the answer with its unit (%, $).",
    "Use the scenario's numbers and facts. An answer that would fit any company usually misses the point.",
    "The checker only looks for key ideas. If you said it another way, use I got it, or grade it with Gemini.",
]

SF = {
    "F1": tsrc(
        "Trailhead's new water bottle",
        "Practice scenario: pricing a new product.",
        [
            "Trailhead is launching an insulated water bottle. Each bottle costs Trailhead $12 to make and ship. "
            "Three competitors already sell similar bottles at the prices below.",
            "Trailhead's plan is to sell the bottle for $19 for its first three months to win customers from the "
            "competitors, then raise the price to $30.",
        ],
        [["Bottle", "Price", "Notes"], ["Competitor A", "$25", "Plain design"], ["Competitor B", "$28", "Many colors"],
         ["Competitor C", "$40", "Famous premium brand"], ["Trailhead (planned)", "$30 after 3 months", "Costs $12 per bottle"]],
    ),
    "F2": tsrc(
        "Glow Skincare's two campaigns",
        "Practice scenario: comparing promotion results.",
        [
            "Glow Skincare sells face cream online. Last month it ran an Instagram ad campaign and an email campaign "
            "to customers who had signed up for its list. The results are below.",
            "Next month Glow has $1,000 more to spend on promotion.",
        ],
        [["Campaign", "Ad spend", "Impressions", "Clicks", "Purchases", "Revenue"],
         ["Instagram ads", "$2,000", "200,000", "4,000", "200", "$8,000"],
         ["Email to subscribers", "$500", "20,000", "1,000", "100", "$3,000"]],
    ),
    "F3": tsrc(
        "Fresh Fold laundry pickup",
        "Practice scenario: market research and targeting.",
        [
            "Fresh Fold wants to start a laundry pickup service near a college: it collects dirty laundry and returns "
            "it washed and folded the next day. The owner surveyed 300 students in the dorms. One survey question "
            "was: \"How much would you love a laundry pickup service?\"",
            "The owner also wrote down what the survey showed about the students who said they would use it.",
        ],
        [["What the survey showed", "Students who said they would use it"], ["Age", "Mostly 18 to 22"],
         ["Where they live", "Campus dorms"], ["What matters most to them", "Convenience and saving time"],
         ["Their week", "Busy with classes, sports and part-time jobs"]],
    ),
    "F4": tsrc(
        "Peak Crunch granola bars",
        "Practice scenario: product life cycle and channels.",
        [
            "Peak Crunch has sold granola bars only through its own website for five years. Its yearly sales are "
            "below. A national grocery chain with 2,000 stores has offered to carry the bars.",
        ],
        [["", "Year 1", "Year 2", "Year 3", "Year 4", "Year 5"],
         ["Bars sold", "20,000", "60,000", "140,000", "150,000", "152,000"],
         ["", "Own website", "Grocery chain", "", "", ""],
         ["Peak Crunch receives per bar", "$3.00", "$1.70", "", "", ""],
         ["Stores or sites", "1 website", "2,000 stores", "", "", ""]],
    ),
}


def part(k, prompt, model, check, labels):
    assert len(check) == len(labels), prompt
    return {"k": k, "prompt": prompt, "model": model, "check": check, "checkLabels": labels}


QF = [
    {"id": "FRQ-1", "src": "F1", "topic": "2.5 Price", "title": "Pricing a new bottle", "stem": "Use the Trailhead scenario.",
     "parts": [
         part("a", "Calculate Trailhead's markup at the $30 price. Show your work.",
              "Markup = (price − cost) ÷ cost × 100 = ($30 − $12) ÷ $12 × 100 = 150%.",
              [["150%", "150 %", "150 percent"]], ["Gets a 150% markup"]),
         part("b", "Calculate Trailhead's profit margin at the $30 price. Show your work.",
              "Profit margin = (price − cost) ÷ price × 100 = ($30 − $12) ÷ $30 × 100 = 60%.",
              [["60%", "60 %", "60 percent"]], ["Gets a 60% margin"]),
         part("c", "Identify the pricing strategy Trailhead plans for its first three months.",
              "Penetration pricing: starting at a low price ($19) to win market share, then raising it later.",
              [["penetration"]], ["Names penetration pricing"]),
         part("d", "Explain one risk of this strategy for Trailhead.",
              "When Trailhead raises the price from $19 to $30, customers who came for the low price may switch back "
              "to a competitor, since similar bottles sell for $25 and $28, so Trailhead could lose the share it won.",
              [["customer", "customers", "buyer", "buyers", "shopper", "shoppers"], ["raise", "raises", "raising", "raised", "increase", "increases", "goes up", "higher price"],
               ["switch", "leave", "competitor", "competitors", "rival", "rivals", "substitute", "substitutes"]],
              ["Talks about customers", "Mentions the price going up", "Says they may leave for competitors"]),
     ]},
    {"id": "FRQ-2", "src": "F2", "topic": "2.7 Promotion", "title": "Two campaigns", "stem": "Use the Glow Skincare scenario.",
     "parts": [
         part("a", "Calculate the click-through rate (CTR) of the Instagram campaign. Show your work.",
              "CTR = clicks ÷ impressions × 100 = 4,000 ÷ 200,000 × 100 = 2%.",
              [["2%", "2 %", "2 percent", "0.02"]], ["Gets a 2% CTR"]),
         part("b", "Calculate the return on ad spend (ROAS) of the email campaign, and state which campaign earned more revenue per dollar spent.",
              "Email ROAS = revenue ÷ ad spend = $3,000 ÷ $500 = 6, so $6 of revenue per $1. Instagram's is $8,000 ÷ $2,000 = 4. "
              "The email campaign earned more per dollar.",
              [["= 6", "6 to 1", "6:1", "$6", "roas of 6", "6 dollars", "is 6"], ["email"]],
              ["Gets a ROAS of 6", "Says email earned more per dollar"]),
         part("c", "Identify which promotional tool the email campaign is, and explain one advantage of that tool.",
              "Direct marketing. Its messages go to targeted customers who signed up, and the responses can be tracked, "
              "so Glow knows exactly how many purchases each email produced.",
              [["direct marketing"], ["track", "tracked", "tracking", "measure", "measured", "measurable", "target", "targeted", "tailored", "personal"]],
              ["Names direct marketing", "Gives an advantage (targeted or trackable)"]),
         part("d", "Recommend where Glow should spend the extra $1,000, and justify your answer with data from the table.",
              "Spend it on email: its ROAS is 6 compared with 4 for Instagram, and 10% of its clicks became purchases "
              "(100 of 1,000) compared with 5% for Instagram (200 of 4,000). One limit is that email only reaches people "
              "already on the list, so Glow should also keep growing the list.",
              [["email"], ["roas", "return", "per dollar", "conversion", "10%", "6 vs", "6 compared", "of 6"]],
              ["Recommends a campaign", "Backs it with ROAS or conversion data"]),
     ]},
    {"id": "FRQ-3", "src": "F3", "topic": "2.1 and 2.3 Customers and research", "title": "Research and target customers",
     "stem": "Use the Fresh Fold scenario.",
     "parts": [
         part("a", "Identify whether the owner's survey is primary or secondary research, and explain why.",
              "Primary research, because the owner collected new data himself by surveying 300 students.",
              [["primary"], ["collect", "collected", "collects", "own", "himself", "herself", "new data", "gathered", "first-hand", "themselves"]],
              ["Says primary research", "Explains that the owner collected it"]),
         part("b", "Identify the problem with the question \"How much would you love a laundry pickup service?\" and explain how it could affect the results.",
              "It is a leading question: \"love\" pushes students toward a positive answer, so the survey could overestimate "
              "how many students would really pay for the service.",
              [["leading"], ["push", "pushes", "positive", "overestimate", "overestimates", "bias", "biased", "favorable", "too high", "inflate", "inflates", "inflated"]],
              ["Names a leading question", "Explains the bias it causes"]),
         part("c", "Describe Fresh Fold's target customer using one demographic trait and one psychographic trait from the table.",
              "Demographic: college students aged 18 to 22 who live in the campus dorms. Psychographic: they value "
              "convenience and saving time because their weeks are busy with classes, sports and jobs.",
              [["18", "student", "students", "dorm", "dorms", "age", "aged"], ["convenience", "convenient", "saving time", "save time", "busy", "value", "values"]],
              ["Uses a demographic trait", "Uses a psychographic trait"]),
         part("d", "Explain one reason Fresh Fold should also use secondary research.",
              "Secondary research, such as the college's published enrollment and dorm numbers, already exists, so it is "
              "cheaper and faster, and it shows how many possible customers there are beyond the 300 surveyed.",
              [["cheap", "cheaper", "fast", "faster", "quick", "quicker", "less expensive", "already", "exists", "existing", "low cost"]],
              ["Gives a reason (cheaper, faster or already collected)"]),
     ]},
    {"id": "FRQ-4", "src": "F4", "topic": "2.4 and 2.6 Product and place", "title": "Life cycle and a new channel",
     "stem": "Use the Peak Crunch scenario.",
     "parts": [
         part("a", "Using the sales data, identify the stage of the product life cycle the bars are in during Year 5, and explain your answer.",
              "Maturity: sales grew fast from Year 1 to Year 3, then leveled off (150,000 to 152,000 in Years 4 and 5).",
              [["maturity", "mature"], ["leveled", "levelled", "level off", "levels off", "flat", "slow", "slowed", "barely", "stopped growing", "steady"]],
              ["Names the maturity stage", "Uses the leveling sales as evidence"]),
         part("b", "Explain one strategy Peak Crunch could use at this stage of the product life cycle.",
              "Keep its share by building brand loyalty or differentiating, for example by launching new flavors, so customers "
              "keep choosing Peak Crunch over rival bars.",
              [["loyal", "loyalty", "differentiate", "differentiating", "differentiation", "new flavor", "new flavors", "innovate", "innovation", "lower price", "lower prices", "price cut", "discount", "discounts", "new version"]],
              ["Gives a maturity strategy"]),
         part("c", "Identify the type of marketing channel Peak Crunch would add by selling through the grocery chain.",
              "An indirect channel: the grocery chain is an intermediary (a retailer) between Peak Crunch and its customers.",
              [["indirect"]], ["Names an indirect channel"]),
         part("d", "Explain one advantage and one drawback of adding the grocery chain, using the data.",
              "Advantage: the bars would reach far more customers in 2,000 stores instead of one website. Drawback: Peak Crunch "
              "receives only $1.70 per bar instead of $3.00, and it has less control over price and shelf placement.",
              [["reach", "more customers", "2,000", "wider", "more people", "more stores"],
               ["1.70", "less money", "per bar", "less profit", "lower profit", "control", "shelf"]],
              ["Gives an advantage (reach)", "Gives a drawback (less per bar or less control)"]),
     ]},
]


def frq_questions():
    qs = []
    for q in QF:
        qs.append({"id": q["id"], "type": "frq", "topic": q["topic"], "title": q["title"], "stem": q["stem"],
                   "src": q["src"], "data": [], "parts": q["parts"]})
    return qs
