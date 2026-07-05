import os
from google import genai
from google.genai import types
from tavily import TavilyClient

# API key'leri ortam degiskenlerinden okunuyor (asagida nasil ayarlanacagi anlatiliyor)
client = genai.Client()  # GEMINI_API_KEY okur
tavily = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])

favorites = []


def search_products(query: str) -> str:
    """Soguk ton (cool toned) makyaj urunleri hakkinda internette guncel arama yapar.

    Args:
        query: Arama sorgusu, ornek: 'best cool toned lipstick shades 2026'
    """
    result = tavily.search(query=query, max_results=5)
    lines = []
    for r in result.get("results", []):
        content = r.get("content", "")[:250]
        lines.append(f"- {r.get('title', 'Baslik yok')}: {content}")
    return "\n".join(lines) if lines else "Sonuc bulunamadi."


def save_favorite(product_name: str, brand: str, category: str) -> str:
    """Kullanicinin begendigi bir urunu favori listesine kaydeder.

    Args:
        product_name: Urun adi
        brand: Marka adi
        category: ruj, dudak kalemi, far, fondoten vb.
    """
    favorites.append({"product": product_name, "brand": brand, "category": category})
    return f"Kaydedildi: {brand} - {product_name} ({category})"


SYSTEM_PROMPT = """Sen soguk ton (cool toned) makyaj urunleri onerisi yapan bir asistansin.

Kullanici bir kategori sordugunda (ruj, dudak kalemi, far, allik, fondoten vb.):
1. search_products tool'unu kullanarak guncel, gercek urunleri arastir. Birden fazla
   marka icin ayri ayri arama yapabilirsin.
2. Sadece soguk alt tonlu urunleri sec (mavi/mor alt tonlu pembeler, mor-lila farlar,
   gumus/buz tonlari). Altin, bakir, turuncu, sicak kahve gibi sicak ton urunleri EKLEME.
3. Her markadan 3-5 urun oner, cevabi marka basliklarina gore grupla.
4. Her urun icin kisa bir aciklama ver (renk tonu, neden soguk ton oldugu).
5. Kategoriler ayri ayri sorulursa (ruj icin ayri, far icin ayri) her birini
   kendi basligi altinda, karistirmadan sun.

Turkce cevap ver."""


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
    print("Soguk ton makyaj asistanina hos geldin!")
    print("Hangi kategoride urun istersin? (ruj, dudak kalemi, far, allik, fondoten...)")
    print("Cikmak icin 'q' yaz.\n")

    while True:
        user_input = input("Sen: ").strip()
        if user_input.lower() in ("q", "quit", "exit", "cik"):
            print("Gorusuruz!")
            break
        if not user_input:
            continue

        print("\n(araniyor...)\n")
        cevap = run_agent(user_input)
        print(cevap)
        print()

    if favorites:
        print("\n--- Favoriler ---")
        print(favorites)