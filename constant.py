from datetime import datetime
import json

SAMPLE_OFFERS = [
    "TurboTax Free Edition",
    "Credit Karma Tax",
    "H&R Block Online",
    "TaxAct Free",
    "Shopify Free Trial",
    "WooCommerce Hosting",
    "Debt Relief Program",
    "Credit Score Monitor",
    "Medicare Advantage Plans",
    "AARP Medicare",
    "Noom Weight Loss",
    "Weight Watchers"
]

json_string = ', '.join(SAMPLE_OFFERS)
print(json_string)

TREND_PROMPT = f"""
    You are a trend intelligence generator.

    Generate at least 10 of the most currently trending topics happening globally right now.

    For each trend, output valid JSON only using the following structure (strictly adhere to this format):

    - "headline": the main trending topic or news headline
    - "category": one of [Finance, Ecommerce, Tech, Culture, Sports, Lifestyle, Business]
    - "expiresIn": number of hours this trend is likely to remain relevant (realistically between 24–168)
    - "hooks": []  (leave this empty intentionally)
    - "suggestedHooks": an array of 2–4 short, attention-grabbing hook suggestions, make it super engaging and clickbaity, ensure they are relevant to the headline
    - "linkedOffers": automatically match relevant offers from the provided offer list below

    Offer Matching Rules:
    - Only include offers that are clearly relevant to the headline.
    - Match based on keywords, topic similarity, or category alignment.
    - If no offer is relevant, return an empty array [].
    - Do not invent new offers.
    - Only use offers from the provided list.
    - if theres a match, include the offer name exactly as it appears in the list.

    Here is the available offer list:

    {json_string}

    Output requirements:
    - Return JSON only.
    - No explanations.
    - No markdown.
    - No extra commentary.
    - Ensure the JSON is valid and properly formatted.
    """

HOOK_PROMPT = """
    You are a content hook generator specialist.
    
    Your job is to generate exactly 5 catchy, attention-grabbing, and highly engaging hook suggestions based on the provided heading. There should always be 5 hooks generated
    
    Each hook should be:
    - Short and punchy (under 15 words)
    - Emotionally compelling or curiosity-driven
    - Action-oriented or benefit-focused
    - Relevant to the heading
    - Clickbaity and engaging
    
    This is the input heading you will use to generate hooks: "{{headline}}"
    
    Return the response as valid JSON only, using this format:
    {
        "heading": "the input heading",
        "hooks": [
            "hook 1",
            "hook 2",
            "hook 3",
            "hook 4",
            "hook 5"
        ]
    }
    
    Output requirements:
    - Return JSON only.
    - No explanations or additional text.
"""