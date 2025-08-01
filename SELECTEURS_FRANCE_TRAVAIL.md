# Sélecteurs pour scraper France Travail

## URL de base
```
https://candidat.francetravail.fr/offres/recherche?lieux=75D&motsCles=développeur&offresPartenaires=true&rayon=10&tri=0
```

## Paramètres URL
- `lieux=75D` : Paris (75D = code département Paris)
- `motsCles=développeur` : terme de recherche
- `offresPartenaires=true` : inclure offres partenaires
- `rayon=10` : rayon de recherche en km
- `tri=0` : tri par pertinence
- `page=1` : numéro de page (pour pagination)

## Sélecteurs CSS qui fonctionnent

### 1. Conteneurs d'offres (le plus efficace)
```css
li.result
```
- **Résultat :** 20 offres par page
- **Usage :** `soup.select('li.result')`

### 2. Sélecteurs alternatifs
```css
article[data-test-id*="offre"]
div[data-test-id*="result"]
li[data-test-id*="item"]
article
div.result
div[role="listitem"]
div[class*="offre"]
div[class*="result"]
```

### 3. Structure HTML d'une offre
Dans chaque `li.result`, on trouve :

#### Titre du poste
```css
h3
h2
h4
strong
b
```

#### Entreprise
```css
span (contenant le nom de l'entreprise)
```

#### Lieu
```css
span (contenant la ville)
```

#### Liens
```css
a (liens vers l'offre détaillée)
```

## Code Python simple
```python
import requests
from bs4 import BeautifulSoup

url = "https://candidat.francetravail.fr/offres/recherche?lieux=75D&motsCles=développeur&offresPartenaires=true&rayon=10&tri=0"
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

r = requests.get(url, headers=headers)
soup = BeautifulSoup(r.content, 'html.parser')

# Récupérer toutes les offres
offres = soup.select('li.result')
print(f"Nombre d'offres: {len(offres)}")

for i, offre in enumerate(offres):
    titre = offre.find('h3') or offre.find('h2') or offre.find('strong')
    if titre:
        print(f"{i+1}. {titre.text.strip()}")
```

## Pagination
Pour récupérer plusieurs pages :
```python
base_url = "https://candidat.francetravail.fr/offres/recherche"
params = "?lieux=75D&motsCles=développeur&offresPartenaires=true&rayon=10&tri=0"

for page in range(1, 6):  # Pages 1 à 5
    url = f"{base_url}{params}&page={page-1}"  # page=0 pour page 1
    # ... faire la requête
```

## Codes de lieux utiles
- `75D` : Paris
- `69D` : Lyon 
- `13D` : Marseille
- `31D` : Toulouse
- `59D` : Lille

## Status de réponse
- **200** : OK, pas de blocage
- Très fiable, site officiel français

## Notes importantes
1. Le site ne bloque pas les scrapers
2. Structure HTML stable
3. 20 offres maximum par page
4. Pagination fonctionne bien
5. Pas besoin de Selenium, requests + BeautifulSoup suffisent
