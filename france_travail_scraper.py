import requests
from bs4 import BeautifulSoup
import csv
import time
from datetime import datetime

def scrape_france_travail_optimized(search_term="développeur", location="Paris", pages=2, contrat="", duree="", rayon=10, tri=0):
    """
    Scraper France Travail optimisé avec filtres avancés
    
    Args:
        search_term: Mot-clé de recherche
        location: Lieu de recherche  
        pages: Nombre de pages à scraper
        contrat: Type de contrat (CDI, CDD, STAGE, etc.)
        duree: Durée de travail (temps-plein, temps-partiel)
        rayon: Rayon de recherche en km (0-100)
        tri: Type de tri (0=pertinence, 1=date, 2=salaire)
    """
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    
    jobs = []
    
    print(f"Scraping France Travail pour '{search_term}' à '{location}'")
    if contrat or duree or rayon != 10 or tri != 0:
        print(f"Filtres appliqués: Contrat={contrat}, Durée={duree}, Rayon={rayon}km, Tri={tri}")
    print("=" * 60)
    
    # Codes des villes
    ville_codes = {
        'paris': '75D',
        'lyon': '69D', 
        'marseille': '13D',
        'toulouse': '31D',
        'bordeaux': '33D',
        'lille': '59D',
        'nantes': '44D',
        'strasbourg': '67D',
        'nice': '06D',
        'montpellier': '34D',
        'rennes': '35D',
        'reims': '51D',
        'saint-etienne': '42D',
        'toulon': '83D',
        'grenoble': '38D',
        'dijon': '21D'
    }
    
    lieu_code = ville_codes.get(location.lower(), location)
    
    for page in range(pages):
        try:
            # URL de recherche France Travail
            base_url = "https://candidat.francetravail.fr/offres/recherche"
            
            # Construire les paramètres d'URL avec filtres
            params = {
                'lieux': lieu_code,
                'motsCles': search_term,
                'offresPartenaires': 'true',
                'rayon': str(rayon),
                'tri': str(tri)
            }
            
            # Ajouter les filtres optionnels
            if contrat:
                params['typeContrat'] = contrat
            if duree:
                params['tempsPlein'] = '1' if duree.lower() == 'temps-plein' else '0'
            
            if page > 0:
                params['page'] = str(page)
            
            # Construire l'URL finale
            param_string = '&'.join([f"{k}={v}" for k, v in params.items()])
            url = f"{base_url}?{param_string}"
            
            print(f"\nPage {page+1}: {url}")
            
            response = requests.get(url, headers=headers)
            print(f"Status: {response.status_code}")
            
            if response.status_code != 200:
                print(f"Erreur de connexion page {page+1}")
                continue
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Utiliser le sélecteur validé : li.result
            offres = soup.select('li.result')
            
            print(f"Offres trouvées avec 'li.result': {len(offres)}")
            
            if not offres:
                print("Aucune offre trouvée avec le sélecteur principal")
                continue
            
            page_jobs = 0
            
            for i, offre in enumerate(offres):
                try:
                    # Extraire le titre (premier élément titre trouvé)
                    titre_elem = (offre.find('h3') or 
                                 offre.find('h2') or 
                                 offre.find('h4') or 
                                 offre.find('strong'))
                    
                    titre = titre_elem.text.strip() if titre_elem else "N/A"
                    
                    # Extraire entreprise et lieu de manière plus intelligente
                    # Chercher tous les spans qui contiennent du texte utile
                    spans = offre.find_all('span')
                    infos_utiles = []
                    
                    for span in spans:
                        text = span.text.strip()
                        # Filtrer les spans utiles (éviter les doublons et textes courts)
                        if (text and 
                            len(text) > 3 and 
                            text != titre and
                            not text.startswith('(') and
                            'déjà vu' not in text.lower() and
                            'offre' not in text.lower() and
                            text not in infos_utiles):
                            infos_utiles.append(text)
                    
                    # Prendre les 2 premières informations utiles comme entreprise et lieu
                    entreprise = infos_utiles[0] if len(infos_utiles) > 0 else "N/A"
                    lieu = infos_utiles[1] if len(infos_utiles) > 1 else "N/A"
                    
                    # Si pas d'infos dans les spans, chercher dans d'autres éléments
                    if entreprise == "N/A":
                        # Chercher dans les divs ou autres éléments
                        all_text = offre.get_text(separator=' | ').strip()
                        # Extraire les parties utiles du texte complet
                        parts = [part.strip() for part in all_text.split('|') if part.strip() and len(part.strip()) > 3]
                        if len(parts) >= 2:
                            entreprise = parts[0] if parts[0] != titre else (parts[1] if len(parts) > 1 else "N/A")
                            lieu = parts[1] if len(parts) > 1 and parts[1] != titre else (parts[2] if len(parts) > 2 else "N/A")
                    
                    # Extraire le lien vers l'offre
                    lien_elem = offre.find('a', href=True)
                    if lien_elem and lien_elem.get('href'):
                        lien = f"https://candidat.francetravail.fr{lien_elem['href']}"
                    else:
                        lien = "N/A"
                    
                    # Créer l'objet job
                    job = {
                        'titre': titre,
                        'entreprise': entreprise,
                        'lieu': lieu,
                        'lien': lien,
                        'page': page + 1,
                        'position': i + 1,
                        'search_term': search_term,
                        'search_location': location,
                        'scraped_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
                    
                    jobs.append(job)
                    page_jobs += 1
                    
                    print(f"  {len(jobs)}. {titre[:60]}...")
                    print(f"     {entreprise} - {lieu}")
                    
                except Exception as e:
                    print(f"Erreur traitement offre {i}: {e}")
                    continue
            
            print(f"{page_jobs} offres extraites de la page {page+1}")
            
            # Pause entre les pages
            if page < pages - 1:
                time.sleep(2)
                
        except Exception as e:
            print(f"Erreur page {page+1}: {e}")
            continue
    
    if jobs:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f'francetravail_jobs_{timestamp}.csv'
        
        fieldnames = ['titre', 'entreprise', 'lieu', 'lien', 'page', 'position', 'search_term', 'search_location', 'scraped_at']
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(jobs)
        
        print(f"\nSUCCÈS!")
        print(f"Total des offres trouvées: {len(jobs)}")
        print(f"Sauvegardé dans: {filename}")
        
        print(f"\nAperçu des résultats:")
        for i, job in enumerate(jobs[:5]):
            print(f"{i+1}. {job['titre']}")
            print(f"   {job['entreprise']} - {job['lieu']}")
            if job['lien'] != "N/A":
                print(f"   {job['lien'][:80]}...")
            print()
        
        return filename
    else:
        print("Aucune offre trouvée")
        return None

def test_connexion_france_travail():
    """Test rapide de connexion"""
    print("Test de connexion France Travail...")
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    url = "https://candidat.francetravail.fr/offres/recherche?lieux=75D&motsCles=développeur&offresPartenaires=true&rayon=10&tri=0"
    
    try:
        response = requests.get(url, headers=headers)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Test du sélecteur principal
            offres = soup.select('li.result')
            print(f"Sélecteur 'li.result': {len(offres)} offres trouvées")
            
            if offres:
                print("Connexion et sélecteur fonctionnels!")
                return True
            else:
                print("Connexion OK mais sélecteur ne trouve rien")
                return False
        else:
            print(f"Erreur de connexion: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"Erreur: {e}")
        return False

if __name__ == "__main__":
    print("France Travail Scraper Optimisé avec Filtres")
    print("=" * 50)
    
    # Test de connexion d'abord
    if test_connexion_france_travail():
        print("\n" + "="*60)
        print("Configuration de votre recherche")
        print("=" * 60)
        
        search = input("Terme de recherche (défaut: développeur): ").strip()
        if not search:
            search = "développeur"
        
        print("\nVilles disponibles: Paris, Lyon, Marseille, Toulouse, Bordeaux,")
        print("   Lille, Nantes, Strasbourg, Nice, Montpellier, Rennes...")
        location = input("Lieu (défaut: Paris): ").strip()
        if not location:
            location = "Paris"
        
        try:
            pages = input("Nombre de pages (défaut: 2): ").strip()
            pages = int(pages) if pages else 2
        except:
            pages = 2
        
        print("\nFILTRES AVANCÉS (optionnels - Entrée pour ignorer)")
        print("-" * 50)
        
        print("Types de contrat disponibles:")
        print("   CDI, CDD, INTERIM, STAGE, APPRENTISSAGE, PROFESSION_LIBERALE")
        contrat = input("   Type de contrat: ").strip().upper()
        
        print("\nDurée de travail:")
        print("   temps-plein, temps-partiel")
        duree = input("   Durée: ").strip().lower()
        
        try:
            rayon = input("\nRayon de recherche en km (défaut: 10): ").strip()
            rayon = int(rayon) if rayon else 10
            if rayon < 0 or rayon > 100:
                rayon = 10
        except:
            rayon = 10
        
        print("\nTypes de tri:")
        print("   0=Pertinence, 1=Date (plus récent), 2=Salaire")
        try:
            tri = input("   Tri (défaut: 0): ").strip()
            tri = int(tri) if tri else 0
            if tri not in [0, 1, 2]:
                tri = 0
        except:
            tri = 0
        
        print("\n" + "="*60)
        print("Lancement du scraping...")
        print("="*60)
        
        # Lancer le scraping avec tous les paramètres
        scrape_france_travail_optimized(
            search_term=search, 
            location=location, 
            pages=pages,
            contrat=contrat,
            duree=duree,
            rayon=rayon,
            tri=tri
        )
    else:
        print("Test de connexion échoué")
