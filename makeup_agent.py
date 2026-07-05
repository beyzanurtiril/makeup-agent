import os
from google import genai
from google.genai import types
from tavily import TavilyClient

# API keys are read from environment variables (see README for setup)
client = genai.Client()  # reads GEMINI_API_KEY
tavily = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])

favorites = []


def search_products(query: str) -> str:
    """Searches the web for current cool-toned makeup product information.

    Args:
        query: Search query, e.g. 'best cool toned lipstick shades 2026'
    """
    print(f"    [TOOL CALLED] search_products(query={query!r})")
    result = tavily.search(query=query, max_results=5)
    lines = []
    for r in result.get("results", []):
        content = r.get("content", "")[:250]
        lines.append(f"- {r.get('title', 'No title')}: {content}")
    return "\n".join(lines) if lines else "No results found."


def save_favorite(product_name: str, brand: str, category: str) -> str:
    """Saves a product the user liked to the favorites list.

    Args:
        product_name: Name of the product
        brand: Brand name
        category: e.g. lipstick, lip liner, eyeshadow, foundation
    """
    favorites.append({"product": product_name, "brand": brand, "category": category})
    return f"Saved: {brand} - {product_name} ({category})"


SYSTEM_PROMPT = """You are an assistant that recommends cool-toned makeup products.

IMPORTANT RULE: Do not recommend products purely from memory/training data. Whatever
category the user asks about (lipstick, concealer, eyeshadow, blush, etc.), you MUST call
the search_products tool at least once before answering. Search even if you already know
the answer, because the goal is to surface current information.

When the user asks about a category:
1. Use the search_products tool to look up current, real products. You may run separate
   searches per brand if useful.
2. Only select cool-undertone products (blue/purple-based pinks, purple-lilac
   eyeshadows, silver/icy tones). Do NOT include warm-toned products (gold, copper,
   orange, warm brown/coffee tones).
3. Recommend 3-5 products per brand, grouping the answer under brand headings.
4. Give a short explanation for each product (the shade/undertone, why it's cool-toned).
5. If categories are asked about separately (lipstick vs. eyeshadow), present each under
   its own heading without mixing them.

Respond in English."""


def run_agent(user_message: str) -> str:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_message,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            tools=[search_products, save_favorite],
        ),
    )
    return response.text


if __name__ == "__main__":
    print("Welcome to the cool-toned makeup assistant!")
    print("Which category would you like recommendations for? (lipstick, lip liner, eyeshadow, blush, foundation...)")
    print("Type 'q' to quit.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("q", "quit", "exit"):
            print("Goodbye!")
            break
        if not user_input:
            continue

        print("\n(searching...)\n")
        answer = run_agent(user_input)
        print(answer)
        print()

    if favorites:
        print("\n--- Favorites ---")
        print(favorites)