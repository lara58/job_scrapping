# -*- coding: utf-8 -*-
"""
Script de diagnostic pour analyser la structure HTML de France Travail
"""
import requests
from bs4 import BeautifulSoup
import urllib.parse

def debug_html_structure():
    """Analyse la structure HTML de la page"""
    print("🔍 DIAGNOSTIC STRUCTURE HTML")
    print("=" * 50)
    
    # URL de test
    params = {
        'lieux': '75D',  # Paris
        'motsCles': 'développeur',
        'offresPartenaires': 'true',
        'rayon': '10',
        'tri': '0',
        'typeContrat': 'CDD',
        'tempsPlein': '1'
    }
    
    url = f"https://candidat.francetravail.fr/offres/recherche?{urllib.parse.urlencode(params)}"
    print(f"🔗 URL: {url}")
    
    try:
        response = requests.get(url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
        if response.status_code == 200:
            print(f"✅ Status: {response.status_code}")
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Recherche de différents sélecteurs possibles
            selectors_to_test = [
                'li.result',
                'article',
                '.offer',
                '.job-offer',
                'div[class*="result"]',
                '.result-item',
                '[data-testid*="offer"]',
                '[data-testid*="job"]',
                '.media',
                '.media-body',
                'li[class*="offer"]',
                'div[class*="offer"]'
            ]
            
            print(f"\n📊 TEST DES SÉLECTEURS:")
            for selector in selectors_to_test:
                elements = soup.select(selector)
                print(f"  {selector:<25} → {len(elements)} éléments")
                
                if len(elements) > 0:
                    print(f"    Premier élément:")
                    first_elem = elements[0]
                    
                    # Structure de l'élément
                    if first_elem.name:
                        classes = first_elem.get('class', [])
                        print(f"      Tag: {first_elem.name}")
                        print(f"      Classes: {classes}")
                        
                        # Chercher des liens
                        links = first_elem.find_all('a')
                        print(f"      Liens trouvés: {len(links)}")
                        
                        if links:
                            for i, link in enumerate(links[:2]):
                                href = link.get('href', 'Pas de href')
                                text = link.get_text(strip=True)[:100]
                                print(f"        Lien {i+1}: {text} → {href}")
                        
                        # Chercher des titres potentiels
                        titles = first_elem.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
                        print(f"      Titres trouvés: {len(titles)}")
                        
                        if titles:
                            for i, title in enumerate(titles[:2]):
                                text = title.get_text(strip=True)[:100]
                                print(f"        Titre {i+1}: {text}")
                        
                        print()
            
            # Sauvegarder un échantillon HTML pour analyse
            with open('debug_sample.html', 'w', encoding='utf-8') as f:
                f.write(str(soup.prettify()))
            print(f"💾 HTML sauvé dans debug_sample.html")
            
        else:
            print(f"❌ Erreur HTTP: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Erreur: {e}")

if __name__ == "__main__":
    debug_html_structure()
