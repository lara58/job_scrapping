# -*- coding: utf-8 -*-
"""
Scraper France Travail avec Selenium + ChromeDriver
Version: Standalone pour tests et comparaisons
"""
import time
import csv
from datetime import datetime
import urllib.parse

def scrape_with_selenium(search_term="développeur", location="Paris", pages=2, contrat_type="CDD"):
    """
    Scraper France Travail avec Selenium
    
    Args:
        search_term (str): Terme de recherche (métier)
        location (str): Lieu de recherche
        pages (int): Nombre de pages à scraper
        contrat_type (str): Type de contrat (CDI, CDD, etc.)
    
    Returns:
        list: Liste des offres d'emploi
    """
    print("=" * 60)
    print("SCRAPER FRANCE TRAVAIL - SELENIUM")
    print("=" * 60)
    
    try:
        # Imports Selenium
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.common.exceptions import TimeoutException, NoSuchElementException
        
    except ImportError as e:
        print(f"Erreur d'import Selenium: {e}")
        print("Installez Selenium avec: pip install selenium")
        return []
    
    print("Configuration ChromeDriver...")
    chrome_options = Options()
    chrome_options.add_argument('--headless')  # Mode invisible
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--window-size=1920,1080')
    chrome_options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36')
    chrome_options.add_argument('--disable-blink-features=AutomationControlled')
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    # Mapping des lieux vers codes
    location_codes = {
        'Paris': '75D', 'Lyon': '69D', 'Marseille': '13D', 'Toulouse': '31D',
        'Bordeaux': '33D', 'Lille': '59D', 'Nantes': '44D', 'Strasbourg': '67D',
        'Nice': '06D', 'Montpellier': '34D', 'Rennes': '35D'
    }
    
    lieu_code = location_codes.get(location, '75D')
    
    try:
        print("Démarrage ChromeDriver...")
        driver = webdriver.Chrome(options=chrome_options)
        
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
    except Exception as e:
        print(f"Erreur ChromeDriver: {e}")
        print("Assurez-vous que ChromeDriver est installé")
        print("Ou installez avec: pip install webdriver-manager")
        return []
    
    all_jobs = []
    start_time = time.time()
    
    print(f"Recherche: '{search_term}' à '{location}'")
    print(f"Pages à scraper: {pages}")
    print(f"Type de contrat: {contrat_type}")
    print("-" * 60)
    
    try:
        for page in range(pages):
            print(f"\nPage {page + 1}/{pages}")
            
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
            print(f"Navigation: {url}")
            
            driver.get(url)
            
            print("Attente du chargement...")
            try:
                WebDriverWait(driver, 15).until(
                    lambda driver: len(driver.page_source) > 10000
                )
                time.sleep(3)
            except TimeoutException:
                print("Timeout lors du chargement")
            
            page_title = driver.title
            current_url = driver.current_url
            print(f"Titre: {page_title}")
            print(f"URL finale: {current_url}")
            
            jobs = driver.find_elements(By.CSS_SELECTOR, "li.result")
            print(f"Offres trouvées: {len(jobs)}")
            
            if len(jobs) == 0:
                print("Aucune offre trouvée, essai d'autres sélecteurs...")
                
                alternative_selectors = [
                    "article",
                    ".offer",
                    ".job-offer",
                    "div[class*='result']",
                    ".result-item"
                ]
                
                for selector in alternative_selectors:
                    elements = driver.find_elements(By.CSS_SELECTOR, selector)
                    if len(elements) > 0:
                        print(f"Trouvé avec '{selector}': {len(elements)} éléments")
                        jobs = elements[:20]
                        break
            
            if len(jobs) == 0:
                print("Aucune offre trouvée sur cette page")
                continue
            
            for i, job in enumerate(jobs):
                try:
                    title = "Titre non trouvé"
                    try:
                        title_elem = job.find_element(By.CSS_SELECTOR, "h2 .media-heading-title")
                        title = title_elem.text.strip()
                    except NoSuchElementException:
                        try:
                            title_elem = job.find_element(By.CSS_SELECTOR, "h3")
                            title = title_elem.text.strip()
                        except NoSuchElementException:
                            pass
                    
                    lieu = "Lieu non trouvé"
                    try:
                        lieu_elem = job.find_element(By.CSS_SELECTOR, "p.subtext span")
                        lieu = lieu_elem.text.strip()
                    except NoSuchElementException:
                        pass
                    
                    description = "Description non trouvée"
                    try:
                        desc_elem = job.find_element(By.CSS_SELECTOR, "p.description")
                        desc_text = desc_elem.text.strip()
                        description = desc_text[:200] + "..." if len(desc_text) > 200 else desc_text
                    except NoSuchElementException:
                        pass
                    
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
                time.sleep(2)
    
    except Exception as e:
        print(f"Erreur générale: {e}")
    
    finally:
        try:
            driver.quit()
            print("ChromeDriver fermé")
        except:
            pass
    
    duration = time.time() - start_time
    
    if all_jobs:
        filename = f"selenium_jobs_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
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
    """Interface interactive pour le scraper Selenium"""
    print("SCRAPER FRANCE TRAVAIL - SELENIUM")
    print("=" * 50)
    
    search_term = input("Terme de recherche (défaut: développeur): ").strip() or "développeur"
    location = input("Ville (défaut: Paris): ").strip() or "Paris"
    
    try:
        pages = int(input("Nombre de pages (défaut: 2): ").strip() or "2")
    except ValueError:
        pages = 2
    
    contrat_type = input("Type de contrat (CDI/CDD, défaut: CDD): ").strip() or "CDD"
    
    jobs = scrape_with_selenium(search_term, location, pages, contrat_type)
    
    if jobs:
        print(f"\nScraping terminé avec succès : {len(jobs)} offres")
    else:
        print("\nAucune offre trouvée")

if __name__ == "__main__":
    main()
