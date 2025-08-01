# -*- coding: utf-8 -*-
"""
Scraper France Travail avec BeautifulSoup + Requests
Version: Standalone pour tests et comparaisons
"""
import requests
from bs4 import BeautifulSoup
import csv
import time
from datetime import datetime
import urllib.parse

def scrape_with_beautifulsoup(search_term="développeur", location="Paris", pages=2, contrat_type="CDD"):
    """
    Scraper France Travail avec BeautifulSoup
    
    Args:
        search_term (str): Terme de recherche (métier)
        location (str): Lieu de recherche
        pages (int): Nombre de pages à scraper
        contrat_type (str): Type de contrat (CDI, CDD, etc.)
    
    Returns:
        list: Liste des offres d'emploi
    """
    print("=" * 60)
    print("SCRAPER FRANCE TRAVAIL - BEAUTIFULSOUP")
    print("=" * 60)
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    location_codes = {
        'Paris': '75D', 'Lyon': '69D', 'Marseille': '13D', 'Toulouse': '31D',
        'Bordeaux': '33D', 'Lille': '59D', 'Nantes': '44D', 'Strasbourg': '67D',
        'Nice': '06D', 'Montpellier': '34D', 'Rennes': '35D'
    }
    
    lieu_code = location_codes.get(location, '75D')
    
    print(f"Test de connexion...")
    test_url = "https://candidat.francetravail.fr/offres/recherche"
    try:
        test_response = requests.get(test_url, headers=headers, timeout=10)
        print(f"Status: {test_response.status_code}")
        if test_response.status_code != 200:
            print(f"Erreur de connexion: {test_response.status_code}")
            return []
    except Exception as e:
        print(f"Erreur de connexion: {e}")
        return []
    
    all_jobs = []
    start_time = time.time()
    
    print(f"Recherche: '{search_term}' à '{location}'")
    print(f"Pages à scraper: {pages}")
    print(f"Type de contrat: {contrat_type}")
    print("-" * 60)
    
    for page in range(pages):
        print(f"Page {page + 1}/{pages}")
        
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
        print(f"URL: {url}")
        
        try:
            response = requests.get(url, headers=headers, timeout=10)
            print(f"Status: {response.status_code}")
            
            if response.status_code != 200:
                print(f"Erreur HTTP: {response.status_code}")
                continue
            
            soup = BeautifulSoup(response.content, 'html.parser')
            jobs = soup.find_all('li', class_='result')
            
            print(f"Offres trouvées: {len(jobs)}")
            
            if len(jobs) == 0:
                print("Aucune offre trouvée sur cette page")
                continue
            
            for i, job in enumerate(jobs):
                try:
                    title = "Titre non trouvé"
                    title_elem = job.select_one('h2 .media-heading-title')
                    if title_elem:
                        title = title_elem.get_text(strip=True)
                    
                    lieu = "Lieu non trouvé"
                    lieu_elem = job.select_one('p.subtext span')
                    if lieu_elem:
                        lieu = lieu_elem.get_text(strip=True)
                    
                    description = "Description non trouvée"
                    desc_elem = job.select_one('p.description')
                    if desc_elem:
                        description = desc_elem.get_text(strip=True)[:200] + "..." if len(desc_elem.get_text(strip=True)) > 200 else desc_elem.get_text(strip=True)
                    
                    job_data = {
                        'titre': title,
                        'lieu': lieu,
                        'description': description
                    }
                    
                    all_jobs.append(job_data)
                    print(f"  {len(all_jobs)}. {title[:50]}...")
                    
                except Exception as e:
                    print(f"Erreur extraction offre {i+1}: {e}")
            
            if page < pages - 1:
                time.sleep(1)
                
        except Exception as e:
            print(f"Erreur page {page + 1}: {e}")
    
    duration = time.time() - start_time
    
    if all_jobs:
        filename = f"beautifulsoup_jobs_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=all_jobs[0].keys())
            writer.writeheader()
            writer.writerows(all_jobs)
        
        print(f"\nSUCCÈS !")
        print(f"Total des offres: {len(all_jobs)}")
        print(f"Temps d'exécution: {duration:.2f}s")
        print(f"Fichier sauvé: {filename}")
        
        print(f"\nAperçu des premières offres:")
        for i, job in enumerate(all_jobs[:5]):
            print(f"{i+1}. {job['titre']}")
            print(f"   {job['lieu']}")
            print(f"   {job['description'][:100]}...")
    else:
        print("\nAucune offre trouvée")
    
    return all_jobs

def main():
    """Interface interactive pour le scraper BeautifulSoup"""
    print("SCRAPER FRANCE TRAVAIL - BEAUTIFULSOUP")
    print("=" * 50)
    
    search_term = input("Terme de recherche (défaut: développeur): ").strip() or "développeur"
    location = input("Ville (défaut: Paris): ").strip() or "Paris"
    
    try:
        pages = int(input("Nombre de pages (défaut: 2): ").strip() or "2")
    except ValueError:
        pages = 2
    
    contrat_type = input("Type de contrat (CDI/CDD, défaut: CDD): ").strip() or "CDD"
    
    jobs = scrape_with_beautifulsoup(search_term, location, pages, contrat_type)
    
    if jobs:
        print(f"\nScraping terminé avec succès : {len(jobs)} offres")
    else:
        print("\nAucune offre trouvée")

if __name__ == "__main__":
    main()
