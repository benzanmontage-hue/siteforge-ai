#!/usr/bin/env python3
"""SiteForge AI — Premium Prompt Template voor 10K-waardige pagina's"""
import json, os, subprocess

def build_prompt(company, branche, kleuren, about, diensten, extra=""):
    """Bouw de BESTE prompt voor een converterende MKB website"""
    
    return f"""Je bent een senior webdesigner met 20 jaar ervaring. Bouw een premium, converterende ONE-PAGE website.

BEDRIJF: {company}
BRANCHE: {branche}
KLEUREN: Primair {kleuren['primair']}, Accent {kleuren['accent']}
OVER ONS: {about}
DIENSTEN: {diensten}
EXTRA WENSEN: {extra if extra else 'Geen'}

DESIGN EISEN:
- Modern 2026 design — geen generieke template
- Hero sectie met pakkende headline + CTA knop
- Visuele hiërarchie: meest belangrijke info eerst
- Veel witruimte — laat de content ademen
- Subtiele schaduwen en afgeronde hoeken
- Inter font family (system-ui fallback)
- Subtiele gradient of geometrische accenten in de achtergrond

CONVERSIE ELEMENTEN:
- 3 duidelijke CTA knoppen op verschillende plekken
- Trust badges (jaren ervaring, aantal klanten, garantie)
- Social proof sectie (testimonials — gebruik realistische data)
- Urgentie element: "Vóór [datum] = korting" optioneel

SEO:
- H1, H2, H3 hiërarchie
- Meta description inline
- Keywords verwerkt in headings
- Alt teksten voor iconen
- Lokale SEO: verwerk de locatie in titels en teksten

TECHNISCH:
- Complete HTML met inline CSS
- Max 18KB totale grootte
- Responsive (mobile-first media queries)
- Geen externe CDN links
- Geen JavaScript frameworks
- Wel: simpel mobile menu (pure CSS hamburger)
- Scroll-behavior: smooth

SECTIES (in deze volgorde):
1. Navigatiebalk (sticky, met logo + CTA knop)
2. Hero (headline, subtitle, 2 CTA knoppen)
3. Trust bar (3 statistieken)
4. Diensten (3-4 cards met iconen)
5. Over ons (kort, pakkend)
6. Testimonials (3 reviews met sterren)
7. Contact (telefoon, email, adres)
8. Footer (KVK, BTW, links)

OUTPUT: ALLEEN de HTML code. Geen uitleg. Begin direct met <!DOCTYPE html>"""

# De EPIC prompt — voor één specifieke klantbehoefte
EPIC_PROMPT = """Je bent 'The Architect' — 's werelds beste webdesigner.

Jouw missie: bouw de MEEST converterende, MOOISTE one-page website die je ooit gemaakt hebt voor dit MKB bedrijf: {company} ({branche}).

REGELS:
1. 🌟 HERO moet binnen 3 seconden antwoord geven op: WAT doe je, VOOR WIE, WAAROM jij?
2. 💎 DESIGN: premium, minimalistisch, veel witruimte, subtiele accentkleur {accent}
3. 🔥 CONVERSIE: minimaal 3 CTA's, sociaal bewijs, vertrouwenselementen
4. 📱 MOBILE-FIRST: ontwerp eerst voor telefoon, dan voor desktop
5. 🎯 SEO: H1/H2/H3, meta description, lokale keywords, alt teksten
6. 🚀 PERFORMANCE: max 18KB, geen externe CDN, pure HTML/CSS
7. 🧠 PSYCHOLOGIE: gebruik schaarste, autoriteit, sociale bewijskracht

KLEUREN: primair {primair}, accent {accent}
OVER ONS: {about}
DIENSTEN: {diensten}

Begin direct met <!DOCTYPE html>. Geen uitleg. Geen markdown. ALLEEN code."""

    return EPIC_PROMPT.format(
        company=company,
        branche=branche,
        primair=kleuren['primair'],
        accent=kleuren['accent'],
        about=about,
        diensten=diensten
    )

# Test
if __name__ == "__main__":
    test = {
        "company": "Salon Beauty Arnhem",
        "branche": "Kapsalon",
        "kleuren": {"primair": "#e91e63", "accent": "#ff9800"},
        "about": "Premium kapsalon in hartje Arnhem. 12 jaar ervaring, 5000+ tevreden klanten.",
        "diensten": "Knippen, Kleuren, Styling, Bruidskapsel, Baardverzorging",
        "extra": "Toon prijzen: knippen vanaf €25, kleuren vanaf €45"
    }
    
    prompt = build_prompt(**test)
    print("🎯 PROMPT (", len(prompt), "chars ):")
    print(prompt[:500] + "...")
