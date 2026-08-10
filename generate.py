#!/usr/bin/env python3
"""SiteForge AI Generator — DeepSeek → HTML website"""
import json, os, subprocess

def generate_site(company, branche, kleuren, about, diensten, logo_url=""):
    """Genereer complete HTML website via DeepSeek"""
    
    prompt = f"""Je bent een webdesign AI. Genereer een complete, professionele HTML/CSS website voor dit bedrijf:

BEDRIJF: {company}
BRANCHE: {branche}
PRIMAIRE KLEUR (hex): {kleuren['primair']}
ACCENT KLEUR (hex): {kleuren['accent']}
ABOUT TEKST: {about}
DIENSTEN: {diensten}

EISEN:
- Complete HTML pagina (DOCTYPE t/m </html>)
- Inline CSS (geen externe bestanden)
- Moderne, professionele design
- Responsive (mobiel)
- Navigatiebalk met bedrijfsnaam
- Hero sectie met CTA knop
- Diensten sectie met 4 cards
- Contact sectie met telefoon, email, adres
- Footer met KVK nr
- Gebruik ALLEEN de opgegeven kleuren
- Output ALLEEN de HTML code, geen uitleg ervoor of erna
- Alle tekst moet in het Nederlands zijn
- Gebruik geen externe libraries of CDN links
- Max 15KB totale grootte
"""

    try:
        from openai import OpenAI
        client = OpenAI(
            api_key=os.environ.get("DEEPSEEK_API_KEY", ""),
            base_url="https://api.deepseek.com/v1"
        )
        resp = client.chat.completions.create(
            model="deepseek-chat",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7, max_tokens=4000
        )
        html = resp.choices[0].message.content.strip()
        # Strip markdown code blocks if present
        if html.startswith("```html"): html = html[7:]
        if html.startswith("```"): html = html[3:]
        if html.endswith("```"): html = html[:-3]
        return html.strip()
    except Exception as e:
        print(f"DeepSeek error: {e}")
        return None

def save_site(client_name, html):
    """Sla gegenereerde site op en retourneer pad"""
    safe_name = client_name.lower().replace(" ", "-")[:30]
    dir_path = f"/opt/data/home/saas-platform/sites/{safe_name}"
    os.makedirs(dir_path, exist_ok=True)
    
    filepath = os.path.join(dir_path, "index.html")
    with open(filepath, "w") as f:
        f.write(html)
    
    print(f"✅ Site gegenereerd: {filepath}")
    print(f"📏 Grootte: {len(html)} bytes")
    return filepath

# Test
if __name__ == "__main__":
    test_client = {
        "company": "Salon Beauty",
        "branche": "Kapsalon",
        "kleuren": {"primair": "#e91e63", "accent": "#ff9800"},
        "about": "Wij zijn dé kapsalon in Arnhem. Al 10 jaar ervaring.",
        "diensten": "Knippen, kleuren, styling, bruidskapsel"
    }
    html = generate_site(**test_client)
    if html:
        save_site("salon-beauty", html)
