#!/usr/bin/env python3
"""SiteForge AI Generator — DeepSeek → HTML website"""
import json, os, subprocess

def generate_site(company, branche, kleuren, about, diensten, logo_url=""):
    """Genereer complete HTML website via DeepSeek"""
    
    prompt = f"""Je bent 'The Architect' — 's werelds beste webdesigner. Bouw de MEEST converterende one-page website.

BEDRIJF: {company}
BRANCHE: {branche}
KLEUREN: Primair {kleuren['primair']}, Accent {kleuren['accent']}
OVER ONS: {about}
DIENSTEN: {diensten}

REGELS:
1. Hero: WAT, VOOR WIE, WAAROM — binnen 3 seconden duidelijk
2. Premium minimalistisch design, veel witruimte, accent {kleuren['accent']}
3. Minimaal 3 CTA knoppen + testimonials + trust badges
4. Mobile-first responsive (max-width: 768px breakpoint)
5. SEO: H1/H2/H3 structuur, meta description, lokale keywords
6. Max 18KB, pure HTML/CSS, GEEN externe CDN links
7. Secties: Nav → Hero → Trust bar → Diensten → Over ons → Testimonials → Contact → Footer
8. Nederlands talig. Professioneel, niet te speels.

OUTPUT: ALLEEN de HTML code. Begin direct met <!DOCTYPE html>. Geen uitleg, geen markdown."""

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
