# -*- coding: utf-8 -*-
"""
Scraper France Travail avec Scrapy Framework
Version: Standalone pour tests et comparaisons
"""
import csv
import time
from datetime import datetime
import urllib.parse
import os

def scrape_with_scrapy(search_term="développeur", location="Paris", pages=2, contrat_type="CDD"):
    """
    Scraper France Travail avec Scrapy
    
    Args:
        search_term (str): Terme de recherche (métier)
        location (str): Lieu de recherche
        pages (int): Nombre de pages à scraper
        contrat_type (str): Type de contrat (CDI, CDD, etc.)
    
    Returns:
        list: Liste des offres d'emploi
    """
    print("=" * 60)
    print("SCRAPER FRANCE TRAVAIL - SCRAPY")
    print("=" * 60)
    
    try:
        import scrapy
        from scrapy.crawler import CrawlerProcess
        from scrapy.utils.project import get_project_settings
        import logging
        
    except ImportError as e:
        print(f"Erreur d'import Scrapy: {e}")
        print("Installez Scrapy avec: pip install scrapy")
        return []
    
    # Mapping des lieux vers codes
    location_codes = {
        'Paris': '75D', 'Lyon': '69D', 'Marseille': '13D', 'Toulouse': '31D',
        'Bordeaux': '33D', 'Lille': '59D', 'Nantes': '44D', 'Strasbourg': '67D',
        'Nice': '06D', 'Montpellier': '34D', 'Rennes': '35D'
    }
    
    lieu_code = location_codes.get(location, '75D')
    
    scraped_jobs = []
    
    class FranceTravailSpider(scrapy.Spider):
        name = 'francetravail'
        
        custom_settings = {
            'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'DOWNLOAD_DELAY': 2,
            'RANDOMIZE_DOWNLOAD_DELAY': True,
            'ROBOTSTXT_OBEY': False,
            'LOG_LEVEL': 'WARNING',
            'CONCURRENT_REQUESTS': 1,
            'CONCURRENT_REQUESTS_PER_DOMAIN': 1,
            'AUTOTHROTTLE_ENABLED': True,
            'AUTOTHROTTLE_START_DELAY': 1,
            'AUTOTHROTTLE_MAX_DELAY': 3,
            'AUTOTHROTTLE_TARGET_CONCURRENCY': 1.0,
        }
        
        def __init__(self, search_term, location, lieu_code, pages, contrat_type, *args, **kwargs):
            super(FranceTravailSpider, self).__init__(*args, **kwargs)
            self.search_term = search_term
            self.location = location
            self.lieu_code = lieu_code
            self.pages = pages
            self.contrat_type = contrat_type
            self.current_page = 0
            
            self.start_urls = []
            for page in range(pages):
                params = {
                    'lieux': lieu_code,
                    'motsCles': search_term,
                    'offresPartenaires': 'true',
                    'rayon': '10',
                    'tri': '0',
                    'typeContrat': contrat_type,
                    'tempsPlein': '1'
                }
                
                if page > 0:
                    params['page'] = str(page)
                
                url = f"https://candidat.francetravail.fr/offres/recherche?{urllib.parse.urlencode(params)}"
                self.start_urls.append(url)
        
        def parse(self, response):
            """Parse les pages de résultats"""
            self.current_page += 1
            
            print(f"\nPage {self.current_page}/{self.pages}")
            print(f"URL: {response.url}")
            print(f"Status: {response.status}")
            
            jobs = response.css('li.result')
            print(f"Offres trouvées: {len(jobs)}")
            
            if len(jobs) == 0:
                print("Aucune offre avec sélecteur principal, essai d'alternatives...")
                
                alternative_selectors = [
                    'article',
                    '.offer',
                    '.job-offer',
                    'div[class*="result"]',
                    '.result-item'
                ]
                
                for selector in alternative_selectors:
                    alt_jobs = response.css(selector)
                    if len(alt_jobs) > 0:
                        print(f"Trouvé avec '{selector}': {len(alt_jobs)} éléments")
                        jobs = alt_jobs[:20]
                        break
            
            if len(jobs) == 0:
                print("Aucune offre trouvée sur cette page")
                return
            
            for i, job in enumerate(jobs):
                try:
                    title = "Titre non trouvé"
                    title_elem = job.css('h2 .media-heading-title::text').get()
                    if title_elem:
                        title = title_elem.strip()
                    
                    lieu = "Lieu non trouvé" 
                    lieu_elem = job.css('p.subtext span::text').get()
                    if lieu_elem:
                        lieu = lieu_elem.strip()
                    
                    description = "Description non trouvée"
                    desc_elem = job.css('p.description::text').get()
                    if desc_elem:
                        description = desc_elem.strip()
                        description = description[:200] + "..." if len(description) > 200 else description
                    
                    job_data = {
                        'titre': title,
                        'lieu': lieu,
                        'description': description
                    }
                    
                    scraped_jobs.append(job_data)
                    print(f"  {len(scraped_jobs)}. {title[:50]}...")
                    print(f"     {lieu}")
                    print(f"     {description[:80]}...")
                    
                    yield job_data
                    
                except Exception as e:
                    print(f"Erreur extraction offre {i+1}: {e}")
        
        def extract_text(self, selector, css_selectors, default=""):
            """Extrait le texte avec plusieurs sélecteurs CSS"""
            for css_sel in css_selectors:
                text = selector.css(f'{css_sel}::text').get()
                if text and text.strip():
                    return text.strip()
            return default
        
        def parse_company_location(self, text):
            """Parse le texte pour extraire entreprise et lieu"""
            lines = [line.strip() for line in text.split('\n') if line.strip()]
            
            entreprise = "Entreprise non trouvée"
            lieu = "Lieu non trouvé"
            
            for line in lines:
                if ' - ' in line and any(word in line for word in ['PARIS', 'LYON', 'MARSEILLE', 'Temps', self.lieu_code[:2]]):
                    if 'Temps' in line:
                        lieu = line
                    else:
                        entreprise = line
                        break
            
            return entreprise, lieu
    
    print(f"Recherche: '{search_term}' à '{location}'")
    print(f"Pages à scraper: {pages}")
    print(f"Type de contrat: {contrat_type}")
    print("-" * 60)
    
    start_time = time.time()
    
    try:
        logging.getLogger('scrapy').setLevel(logging.WARNING)
        
        process = CrawlerProcess({
            'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'LOG_LEVEL': 'WARNING',
            'ROBOTSTXT_OBEY': False,
            'DOWNLOAD_DELAY': 2,
            'CONCURRENT_REQUESTS': 1,
        })
        
        print("Démarrage du spider Scrapy...")
        
        process.crawl(FranceTravailSpider, search_term, location, lieu_code, pages, contrat_type)
        process.start()
        
    except Exception as e:
        print(f"Erreur Scrapy: {e}")
        return []
    
    duration = time.time() - start_time
    
    if scraped_jobs:
        filename = f"scrapy_jobs_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=scraped_jobs[0].keys())
            writer.writeheader()
            writer.writerows(scraped_jobs)
        
        print(f"\nSUCCÈS !")
        print(f"Total des offres: {len(scraped_jobs)}")
        print(f"Temps d'exécution: {duration:.2f}s")
        print(f"Fichier sauvé: {filename}")
        
        print(f"\nAperçu des premières offres:")
        for i, job in enumerate(scraped_jobs[:5]):
            print(f"{i+1}. {job['titre']}")
            print(f"   {job['lieu']}")
            print(f"   {job['description'][:100]}...")
    else:
        print("\nAucune offre trouvée")
    
    return scraped_jobs

def main():
    """Interface interactive pour le scraper Scrapy"""
    print("SCRAPER FRANCE TRAVAIL - SCRAPY")
    print("=" * 50)
    
    try:
        import scrapy
        print("Scrapy détecté")
    except ImportError:
        print("Scrapy non installé")
        print("Installez avec: pip install scrapy")
        return
    
    search_term = input("Terme de recherche (défaut: développeur): ").strip() or "développeur"
    location = input("Ville (défaut: Paris): ").strip() or "Paris"
    
    try:
        pages = int(input("Nombre de pages (défaut: 2): ").strip() or "2")
    except ValueError:
        pages = 2
    
    contrat_type = input("Type de contrat (CDI/CDD, défaut: CDD): ").strip() or "CDD"
    
    jobs = scrape_with_scrapy(search_term, location, pages, contrat_type)
    
    if jobs:
        print(f"\nScraping terminé avec succès : {len(jobs)} offres")
    else:
        print("\nAucune offre trouvée")

if __name__ == "__main__":
    main()
