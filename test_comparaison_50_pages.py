# -*- coding: utf-8 -*-

import time
import csv
from datetime import datetime
import sys
import os

sys.path.append(os.getcwd())

def test_intensive_beautifulsoup():
    try:
        from scraper_beautifulsoup import scrape_with_beautifulsoup
        
        start_time = time.time()
        
        jobs = scrape_with_beautifulsoup(
            search_term="développeur",
            location="Paris", 
            pages=50,
            contrat_type="CDD"
        )
        
        duration = time.time() - start_time
        
        result = {
            'technology': 'BeautifulSoup',
            'success': len(jobs) > 0,
            'duration': duration,
            'jobs_count': len(jobs),
            'pages_tested': 50,
            'jobs_per_second': len(jobs) / duration if duration > 0 else 0,
            'pages_per_second': 50 / duration if duration > 0 else 0
        }
        
        return result
            
    except Exception as e:
        return {
            'technology': 'BeautifulSoup',
            'success': False,
            'duration': 0,
            'jobs_count': 0,
            'pages_tested': 50,
            'jobs_per_second': 0,
            'pages_per_second': 0,
            'error': str(e)
        }

def test_intensive_selenium():
    try:
        from scraper_selenium import scrape_with_selenium
        
        start_time = time.time()
        
        jobs = scrape_with_selenium(
            search_term="développeur",
            location="Paris",
            pages=50,
            contrat_type="CDD"
        )
        
        duration = time.time() - start_time
        
        result = {
            'technology': 'Selenium',
            'success': len(jobs) > 0,
            'duration': duration,
            'jobs_count': len(jobs),
            'pages_tested': 50,
            'jobs_per_second': len(jobs) / duration if duration > 0 else 0,
            'pages_per_second': 50 / duration if duration > 0 else 0
        }
        
        return result
            
    except Exception as e:
        return {
            'technology': 'Selenium',
            'success': False,
            'duration': 0,
            'jobs_count': 0,
            'pages_tested': 50,
            'jobs_per_second': 0,
            'pages_per_second': 0,
            'error': str(e)
        }

def test_intensive_scrapy():
    try:
        import scrapy
        from scraper_scrapy import scrape_with_scrapy
         # start time 
        start_time = time.time()
        
        jobs = scrape_with_scrapy(
            search_term="développeur",
            location="Paris",
            pages=50,
            contrat_type="CDD"
        )
        
        duration = time.time() - start_time
        
        result = {
            'technology': 'Scrapy',
            'success': len(jobs) > 0,
            'duration': duration,
            'jobs_count': len(jobs),
            'pages_tested': 50,
            'jobs_per_second': len(jobs) / duration if duration > 0 else 0,
            'pages_per_second': 50 / duration if duration > 0 else 0
        }
        
        return result
        
    except ImportError:
        return {
            'technology': 'Scrapy',
            'success': False,
            'duration': 0,
            'jobs_count': 0,
            'pages_tested': 50,
            'jobs_per_second': 0,
            'pages_per_second': 0,
            'error': 'Scrapy non installé'
        }
    except Exception as e:
        return {
            'technology': 'Scrapy',
            'success': False,
            'duration': 0,
            'jobs_count': 0,
            'pages_tested': 50,
            'jobs_per_second': 0,
            'pages_per_second': 0,
            'error': str(e)
        }

def run_intensive_comparison():
    print("COMPARAISON INTENSIVE - 50 PAGES")
    confirm = input("\nVoulez-vous vraiment lancer ce test intensif ? (oui/non): ")
    if confirm.lower() not in ['oui', 'o', 'yes', 'y']:
        print("Test annulé")
        return
    
    results = []
    total_start_time = time.time()
    
    print("Test BeautifulSoup...")
    bs_result = test_intensive_beautifulsoup()
    results.append(bs_result)
    
    time.sleep(10)
    
    print("Test Scrapy...")
    scrapy_result = test_intensive_scrapy()
    results.append(scrapy_result)
    
    time.sleep(10)
    
    selenium_confirm = input("Continuer avec Selenium ? (oui/non): ")
    
    if selenium_confirm.lower() in ['oui', 'o', 'yes', 'y']:
        selenium_result = test_intensive_selenium()
        results.append(selenium_result)
    else:
        selenium_result = {
            'technology': 'Selenium',
            'success': False,
            'duration': 0,
            'jobs_count': 0,
            'pages_tested': 50,
            'jobs_per_second': 0,
            'pages_per_second': 0,
            'error': 'Test ignoré par l\'utilisateur'
        }
        results.append(selenium_result)
    
    total_duration = time.time() - total_start_time
    
    print(f"\nRAPPORT INTENSIF - 50 PAGES")
    print(f"Temps total: {total_duration:.2f}s ({total_duration/60:.1f} minutes)")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    print(f"\n{'Technologie':<15} {'Succès':<8} {'Temps(s)':<10} {'Offres':<8} {'Off/s':<8} {'Pag/s':<8}")
    print("-" * 70)
    
    for result in results:
        success = "OUI" if result['success'] else "NON"
        print(f"{result['technology']:<15} {success:<8} {result['duration']:<10.1f} {result['jobs_count']:<8} {result['jobs_per_second']:<8.2f} {result['pages_per_second']:<8.2f}")
    
    successful_results = [r for r in results if r['success']]
    
    if successful_results:
        print(f"\nANALYSE:")
        
        fastest = min(successful_results, key=lambda x: x['duration'])
        most_jobs = max(successful_results, key=lambda x: x['jobs_count'])
        best_rate = max(successful_results, key=lambda x: x['jobs_per_second'])
        
        print(f"Plus rapide: {fastest['technology']} ({fastest['duration']:.1f}s)")
        print(f"Plus d'offres: {most_jobs['technology']} ({most_jobs['jobs_count']} offres)")
        print(f"Meilleur débit: {best_rate['technology']} ({best_rate['jobs_per_second']:.1f} offres/s)")
        
        if len(successful_results) > 1:
            baseline = min(successful_results, key=lambda x: x['duration'])
            for result in successful_results:
                if result != baseline:
                    ratio = result['duration'] / baseline['duration']
                    print(f"   {result['technology']} est {ratio:.1f}x plus lent que {baseline['technology']}")
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    csv_filename = f"comparaison_intensive_50pages_{timestamp}.csv"
    
    with open(csv_filename, 'w', newline='', encoding='utf-8') as f:
        fieldnames = ['technology', 'success', 'duration', 'jobs_count', 'pages_tested', 'jobs_per_second', 'pages_per_second']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)
    
    txt_filename = f"rapport_intensif_50pages_{timestamp}.txt"
    with open(txt_filename, 'w', encoding='utf-8') as f:
        f.write("RAPPORT DE COMPARAISON INTENSIVE - 50 PAGES\n")
        f.write("="*60 + "\n")
        f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Durée totale: {total_duration:.2f}s ({total_duration/60:.1f} minutes)\n")
        f.write(f"Pages testées: 50 par technologie\n\n")
        
        for result in results:
            f.write(f"{result['technology']}:\n")
            f.write(f"  Succès: {result['success']}\n")
            f.write(f"  Durée: {result['duration']:.2f}s\n")
            f.write(f"  Offres: {result['jobs_count']}\n")
            f.write(f"  Offres/seconde: {result['jobs_per_second']:.2f}\n")
            f.write(f"  Pages/seconde: {result['pages_per_second']:.2f}\n\n")
    
    print(f"\nRapports sauvés:")
    print(f"   CSV: {csv_filename}")
    print(f"   TXT: {txt_filename}")

if __name__ == "__main__":
    run_intensive_comparison()
