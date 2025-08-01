# -*- coding: utf-8 -*-
"""
Comparateur des 3 technologies de scraping
Teste BeautifulSoup, Selenium et Scrapy sur France Travail
"""
import time
import subprocess
import sys
from datetime import datetime

def run_scraper_test(script_name, tech_name):
    """Execute un script de scraping et mesure les performances"""
    print(f"\n{'='*60}")
    print(f" TEST: {tech_name}")
    print(f" Script: {script_name}")
    print(f"{'='*60}")
    
    start_time = time.time()
    
    try:
        # Exécution du script avec paramètres automatiques
        result = subprocess.run([
            sys.executable, script_name
        ], capture_output=True, text=True, timeout=120)
        
        duration = time.time() - start_time
        
        if result.returncode == 0:
            # Analyse de la sortie pour extraire les métriques
            output = result.stdout
            error_output = result.stderr
            
            # Recherche du nombre d'offres dans la sortie
            jobs_count = 0
            for line in output.split('\n'):
                if 'Total des offres:' in line:
                    try:
                        jobs_count = int(line.split(':')[1].strip())
                    except:
                        pass
                elif 'offres trouvées' in line.lower():
                    try:
                        # Chercher un nombre dans la ligne
                        words = line.split()
                        for word in words:
                            if word.isdigit():
                                jobs_count = int(word)
                                break
                    except:
                        pass
            
            return {
                'success': True,
                'duration': duration,
                'jobs_count': jobs_count,
                'output': output,
                'error': error_output
            }
        else:
            return {
                'success': False,
                'duration': duration,
                'jobs_count': 0,
                'output': result.stdout,
                'error': result.stderr
            }
            
    except subprocess.TimeoutExpired:
        return {
            'success': False,
            'duration': 120,
            'jobs_count': 0,
            'output': '',
            'error': 'Timeout après 120 secondes'
        }
    except Exception as e:
        return {
            'success': False,
            'duration': time.time() - start_time,
            'jobs_count': 0,
            'output': '',
            'error': str(e)
        }

def compare_technologies():
    """Compare les trois technologies de scraping"""
    print("COMPARATEUR DE TECHNOLOGIES DE SCRAPING")
    print("=" * 70)
    print("Objectif: Tester BeautifulSoup vs Selenium vs Scrapy")
    print("Site cible: France Travail")
    print("Métriques: Vitesse, fiabilité, nombre d'offres")
    print("=" * 70)
    
    # Configuration des tests
    tests = [
        ('scraper_beautifulsoup.py', 'BeautifulSoup + Requests'),
        ('scraper_selenium.py', 'Selenium + ChromeDriver'),
        ('scraper_scrapy.py', 'Scrapy Framework')
    ]
    
    results = {}
    
    # Exécution des tests
    for script, tech_name in tests:
        print(f"\nPréparation du test {tech_name}...")
        time.sleep(2)
        
        result = run_scraper_test(script, tech_name)
        results[tech_name] = result
        
        # Affichage du résultat immédiat
        if result['success']:
            print(f"SUCCÈS: {tech_name}")
            print(f"   Temps: {result['duration']:.2f}s")
            print(f"   Offres: {result['jobs_count']}")
        else:
            print(f"ÉCHEC: {tech_name}")
            print(f"   Temps: {result['duration']:.2f}s")
            print(f"   Erreur: {result['error'][:100]}...")
        
        time.sleep(3)  # Pause entre les tests
    
    # Rapport final
    print(f"\n{'='*70}")
    print("RAPPORT DE COMPARAISON FINAL")
    print(f"{'='*70}")
    
    # Tableau de résultats
    print(f"{'Technologie':<25} {'Status':<10} {'Temps (s)':<10} {'Offres':<8} {'Score'}")
    print("-" * 70)
    
    scores = {}
    for tech_name, result in results.items():
        if result['success']:
            status = "SUCCÈS"
            # Calcul du score (basé sur vitesse et nombre d'offres)
            speed_score = max(0, 10 - result['duration'] / 2)  # Plus rapide = meilleur score
            jobs_score = min(10, result['jobs_count'] / 2)      # Plus d'offres = meilleur score
            total_score = (speed_score + jobs_score) / 2
            scores[tech_name] = total_score
        else:
            status = "ÉCHEC"
            total_score = 0
            scores[tech_name] = 0
        
        print(f"{tech_name:<25} {status:<10} {result['duration']:<10.2f} {result['jobs_count']:<8} {total_score:.1f}/10")
    
    # Classement
    print(f"\nCLASSEMENT:")
    print("-" * 30)
    sorted_results = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    
    for i, (tech, score) in enumerate(sorted_results):
        result = results[tech]
        print(f"{i+1}. {tech}")
        print(f"     Score: {score:.1f}/10")
        if result['success']:
            print(f"     Vitesse: {result['duration']:.2f}s")
            print(f"     Offres: {result['jobs_count']}")
        else:
            print(f"     Status: ÉCHEC")
        print()
    
    # Recommandations
    print("RECOMMANDATIONS:")
    print("-" * 20)
    
    best_tech = sorted_results[0][0] if sorted_results else None
    if best_tech and results[best_tech]['success']:
        print(f"Meilleure technologie: {best_tech}")
        print(f"   Raison: Score {sorted_results[0][1]:.1f}/10")
    
    # Analyse détaillée
    successful_techs = [tech for tech, result in results.items() if result['success']]
    
    if successful_techs:
        fastest = min(successful_techs, key=lambda x: results[x]['duration'])
        most_jobs = max(successful_techs, key=lambda x: results[x]['jobs_count'])
        
        print(f"Plus rapide: {fastest} ({results[fastest]['duration']:.2f}s)")
        print(f"Plus d'offres: {most_jobs} ({results[most_jobs]['jobs_count']} offres)")
    
    print(f"\nCONCLUSION GÉNÉRALE:")
    print("- BeautifulSoup: Idéal pour sites simples, très rapide")
    print("- Selenium: Parfait pour sites JavaScript, plus lent")
    print("- Scrapy: Framework complet, courbe d'apprentissage")
    print("- Pour France Travail: BeautifulSoup généralement optimal")
    
    # Sauvegarde du rapport
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"rapport_comparaison_{timestamp}.txt"
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("RAPPORT DE COMPARAISON DES TECHNOLOGIES DE SCRAPING\n")
        f.write("="*60 + "\n")
        f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Site testé: France Travail\n\n")
        
        for tech, result in results.items():
            f.write(f"{tech}:\n")
            f.write(f"  Succès: {result['success']}\n")
            f.write(f"  Durée: {result['duration']:.2f}s\n")
            f.write(f"  Offres: {result['jobs_count']}\n")
            f.write(f"  Score: {scores[tech]:.1f}/10\n\n")
    
    print(f"Rapport sauvé: {filename}")

if __name__ == "__main__":
    compare_technologies()
