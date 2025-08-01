# Job Scraping - France Travail

## 📋 Vue d'ensemble

Ce projet propose **3 technologies différentes** pour scraper les offres d'emploi depuis France Travail (ex-Pôle Emploi) de manière fiable et efficace.

## 🚀 Démarrage rapide

### Prérequis
```bash
# BeautifulSoup (recommandé - le plus rapide)
pip install requests beautifulsoup4

# Selenium (pour JavaScript complexe)
pip install selenium

# Scrapy (pour projets à grande échelle)
pip install scrapy
```

### Test automatique des 3 technologies
```bash
python test_automatique.py
```

## 📁 Structure du projet

```
job_scrapping/
├── README.md                          # Ce fichier
├── scraper_beautifulsoup.py           # Scraper BeautifulSoup (recommandé)
├── scraper_selenium.py                # Scraper Selenium avec ChromeDriver
├── scraper_scrapy.py                  # Scraper Scrapy professionnel
├── test_automatique.py                # Tests automatiques des 3 scrapers
├── comparateur_technologies.py        # Comparaison de performance
├── SELECTEURS_FRANCE_TRAVAIL.md       # Documentation technique détaillée
└── france_travail_scraper.py          # Script original (legacy)
```

## 🎯 Fonctionnalités

- ✅ **3 technologies** : BeautifulSoup, Selenium, Scrapy
- ✅ **Extraction optimisée** : Titre et lieu des offres
- ✅ **Scraping fiable** sans blocage (statut 200)
- ✅ **Support multi-villes** et types de contrat
- ✅ **Pagination automatique**
- ✅ **Export CSV** avec filtres personnalisés
- ✅ **Tests automatiques** et comparaison de performance
- ✅ **Gestion d'erreurs robuste**

## 🏆 Comparaison des technologies

| Technologie   | Vitesse | Précision | Complexité | Usage recommandé |
|---------------|---------|-----------|------------|------------------|
| **BeautifulSoup** | ⚡⚡⚡ (0.25s) | ✅ Excellente | 🟢 Simple | Scripts rapides, prototypes |
| **Selenium** | ⚡ (6-8s) | ✅ Excellente | 🟡 Moyenne | Sites avec JavaScript |
| **Scrapy** | ⚡⚡ (0.55s) | ✅ Excellente | � Complexe | Projets industriels |

## �🔧 Utilisation

### Script BeautifulSoup (recommandé)
```bash
python scraper_beautifulsoup.py
```

### Script Selenium
```bash
python scraper_selenium.py
```

### Script Scrapy
```bash
python scraper_scrapy.py
```

### Tests et comparaisons
```bash
# Test automatique des 3 technologies
python test_automatique.py

# Comparaison complète avec métriques
python comparateur_technologies.py
```

## 📊 Exemples de résultats

### Sortie CSV générée
```csv
titre,lieu
Développeur(-euse) Senior Guidewire ClaimCenter (H/F),75 - PARIS 08
Concepteur développeur BI (H/F),75 - PARIS 08
Développeur No-code / Product Builder (Automation) (H/F),75 - PARIS 09
Programmeur Informatique - Serveurs IA et VPS (H/F),75 - PARIS 01
```

### Paramètres personnalisables
```python
# Dans chaque script, modifiez :
search_term = "développeur"        # Terme de recherche
location = "Paris"                 # Ville
pages = 2                         # Nombre de pages
contrat_type = "CDD"              # Type de contrat (CDI/CDD)
```

## 🏙️ Codes des villes

| Ville | Code |
|-------|------|
| Paris | 75D |
| Lyon | 69D |
| Marseille | 13D |
| Toulouse | 31D |
| Bordeaux | 33D |
| Lille | 59D |
| Nantes | 44D |
| Strasbourg | 67D |

## 🎯 Sélecteurs CSS mis à jour

| Élément | Sélecteur | Description |
|---------|-----------|-------------|
| Conteneur offre | `li.result` | Chaque offre d'emploi |
| Titre du poste | `h2 .media-heading-title` | Titre exact de l'offre |
| Localisation | `p.subtext span` | Ville et code postal |

## 📊 Structure de l'URL

```
https://candidat.francetravail.fr/offres/recherche?
lieux={VILLE_CODE}&
motsCles={MOT_CLE}&
offresPartenaires=true&
rayon=10&
tri=0&
typeContrat={TYPE}&
page={PAGE_NUM}
```

## 🧪 Tests et diagnostics

### Test automatique complet
```bash
python test_automatique.py
```
Résultat attendu :
```
🎉 3/3 technologies fonctionnent !
🏆 Meilleur résultat: BeautifulSoup (20 offres)
```

### Diagnostic en cas de problème
```bash
# Vérifier la structure HTML
python debug_structure.py  # Si le fichier existe
```

## 📈 Performance

| Métrique | BeautifulSoup | Selenium | Scrapy |
|----------|--------------|----------|---------|
| **Temps d'exécution** | ~0.25s | ~6-8s | ~0.55s |
| **Mémoire utilisée** | Faible | Élevée | Moyenne |
| **Fiabilité** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Setup complexity** | Simple | Moyen | Complexe |
test_autres_villes()
```

## 📈 Résultats attendus

- **Pages testées** : 2 pages (40 offres max)
- **Taux de succès** : 100% (statut 200)
- **Format de sortie** : CSV avec colonnes (Titre, Entreprise, Lieu, Lien)

## ⚠️ Points d'attention

### ✅ Ce qui fonctionne
- France Travail : Stable, pas de blocage
- Sélecteurs CSS : `li.result`, `h2 .media-heading-title`, `p.subtext span`
- Toutes les technologies : BeautifulSoup, Selenium, Scrapy
- Export CSV : Titre et lieu uniquement (optimisé)

### ❌ Ce qui était problématique (résolu)
- ~~Anciens sélecteurs CSS~~ → **Corrigé avec structure HTML actuelle**
- ~~"Titre non trouvé"~~ → **Résolu avec bons sélecteurs**
- ~~Scripts séparés~~ → **3 technologies complètes disponibles**

## 🔍 Dépannage

### Aucune offre trouvée
1. Vérifiez le code ville (ex: '75D' pour Paris)
2. Testez avec un autre mot-clé (ex: 'développeur', 'ingénieur')
3. Vérifiez la connexion internet
4. Lancez `python test_automatique.py` pour diagnostic

### Erreur de sélecteurs CSS
1. Les sélecteurs sont à jour (janvier 2025)
2. Utilisez `h2 .media-heading-title` pour les titres
3. Utilisez `p.subtext span` pour les lieux
4. Le conteneur `li.result` est stable

### Performance lente
- **BeautifulSoup** : Le plus rapide (~0.25s)
- **Scrapy** : Bon compromis (~0.55s)
- **Selenium** : Le plus lent (~6s) mais plus robuste

## 📚 Exemple de code simple

```python
import requests
from bs4 import BeautifulSoup

# URL avec les nouveaux paramètres
url = "https://candidat.francetravail.fr/offres/recherche?lieux=75D&motsCles=développeur&offresPartenaires=true&rayon=10&tri=0&typeContrat=CDD"
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.content, 'html.parser')
offres = soup.select('li.result')

print(f"Offres trouvées: {len(offres)}")

# Extraction optimisée
for offre in offres:
    # Titre avec nouveau sélecteur
    titre_elem = offre.select_one('h2 .media-heading-title')
    titre = titre_elem.get_text(strip=True) if titre_elem else "Titre non trouvé"
    
    # Lieu avec nouveau sélecteur
    lieu_elem = offre.select_one('p.subtext span')
    lieu = lieu_elem.get_text(strip=True) if lieu_elem else "Lieu non trouvé"
    
    print(f"📍 {titre} - {lieu}")
```

## 🤝 Contribution et support

### Installation complète
```bash
# Clone du projet
git clone <repo-url>
cd job_scrapping

# Installation des dépendances
pip install requests beautifulsoup4 selenium scrapy

# Test complet
python test_automatique.py
```

### Structure des données exportées
- **Format** : CSV avec encodage UTF-8
- **Colonnes** : `titre`, `lieu`
- **Filtrage** : Optimisé pour l'analyse rapide
- **Exemple** : `"Développeur Python (H/F)","75 - PARIS 08"`

### Évolution du projet
- ✅ **V1** : Script simple BeautifulSoup
- ✅ **V2** : Ajout Selenium et Scrapy  
- ✅ **V3** : Tests automatiques et comparaisons
- ✅ **V4** : Sélecteurs CSS mis à jour (janvier 2025)
- ✅ **V5** : Export optimisé (titre + lieu uniquement)

## 📞 Support technique

En cas de problème :
1. **Test rapide** : `python test_automatique.py`
2. **Diagnostic** : Vérifier que les 3 technologies fonctionnent
3. **Sélecteurs** : Consulter `SELECTEURS_FRANCE_TRAVAIL.md`
4. **Performance** : BeautifulSoup recommandé pour la vitesse

---

**📊 Dernière mise à jour** : Janvier 2025 - Sélecteurs CSS validés et optimisés
4. Adaptez les sélecteurs si nécessaire

---

**💡 Conseil** : Commencez toujours par `test_collegues.py` pour valider que tout fonctionne avant d'utiliser le scraper principal.
