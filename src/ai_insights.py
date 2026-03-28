import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_insights(kpis):
    try:
        prompt = f"""
        Analyze this business data:

        Revenue: {kpis['revenue']}
        Profit: {kpis['profit']}
        Top Category: {kpis['top_category']}

        Give short, clear, professional insights.
        """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content

    except Exception:
        return "No AI insights Found"