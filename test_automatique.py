# -*- coding: utf-8 -*-
"""
Tests automatiques des 3 scrapers
"""
import sys
import os

# Ajouter le répertoire courant au path
sys.path.append(os.getcwd())

def test_beautifulsoup():
    """Test automatique du scraper BeautifulSoup"""
    print("TEST BEAUTIFULSOUP")
    print("=" * 40)
    
    try:
        from scraper_beautifulsoup import scrape_with_beautifulsoup
        
        # Test avec paramètres fixes
        jobs = scrape_with_beautifulsoup(
            search_term="développeur",
            location="Paris", 
            pages=1,
            contrat_type="CDD"
        )
        
        if jobs:
            print(f"SUCCÈS BeautifulSoup: {len(jobs)} offres trouvées")
            return True, len(jobs)
        else:
            print("ÉCHEC BeautifulSoup: Aucune offre")
            return False, 0
            
    except Exception as e:
        print(f"ÉCHEC BeautifulSoup: ERREUR - {e}")
        return False, 0

def test_selenium():
    """Test automatique du scraper Selenium"""
    print("\nTEST SELENIUM")
    print("=" * 40)
    
    try:
        from scraper_selenium import scrape_with_selenium
        
        # Test avec paramètres fixes
        jobs = scrape_with_selenium(
            search_term="développeur",
            location="Paris",
            pages=1, 
            contrat_type="CDD"
        )
        
        if jobs:
            print(f"SUCCÈS Selenium: {len(jobs)} offres trouvées")
            return True, len(jobs)
        else:
            print("ÉCHEC Selenium: Aucune offre")
            return False, 0
            
    except Exception as e:
        print(f"ÉCHEC Selenium: ERREUR - {e}")
        return False, 0

def test_scrapy():
    """Test automatique du scraper Scrapy"""
    print("\nTEST SCRAPY")
    print("=" * 40)
    
    try:
        # Vérifier si Scrapy est installé
        import scrapy
        from scraper_scrapy import scrape_with_scrapy
        
        # Test avec paramètres fixes
        jobs = scrape_with_scrapy(
            search_term="développeur",
            location="Paris",
            pages=1,
            contrat_type="CDD"
        )
        
        if jobs:
            print(f"SUCCÈS Scrapy: {len(jobs)} offres trouvées")
            return True, len(jobs)
        else:
            print("ÉCHEC Scrapy: Aucune offre")
            return False, 0
            
    except ImportError:
        print("ÉCHEC Scrapy: Non installé")
        print("Installez avec: pip install scrapy")
        return False, 0
    except Exception as e:
        print(f"ÉCHEC Scrapy: ERREUR - {e}")
        return False, 0

def main():
    """Lancement des tests automatiques"""
    print("TESTS AUTOMATIQUES DES SCRAPERS")
    print("=" * 50)
    print("Configuration: développeur à Paris, 1 page, CDD")
    print("Colonnes: titre, lieu et description")
    print("=" * 50)
    
    results = {}
    
    # Test BeautifulSoup
    success, count = test_beautifulsoup()
    results['BeautifulSoup'] = {'success': success, 'count': count}
    
    # Test Selenium
    success, count = test_selenium()
    results['Selenium'] = {'success': success, 'count': count}
    
    # Test Scrapy
    success, count = test_scrapy()
    results['Scrapy'] = {'success': success, 'count': count}
    
    # Résumé final
    print("\n" + "=" * 50)
    print("RÉSUMÉ DES TESTS")
    print("=" * 50)
    
    for tech, result in results.items():
        status = "SUCCÈS" if result['success'] else "ÉCHEC"
        count = result['count'] if result['success'] else 0
        print(f"{tech:<15} {status:<10} {count:>3} offres")
    
    successful = [tech for tech, result in results.items() if result['success']]
    
    if successful:
        print(f"\n{len(successful)}/3 technologies fonctionnent !")
        best = max(successful, key=lambda x: results[x]['count'])
        print(f"Meilleur résultat: {best} ({results[best]['count']} offres)")
    else:
        print("\nAucune technologie ne fonctionne")

if __name__ == "__main__":
    main()
