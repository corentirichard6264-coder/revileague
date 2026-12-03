# Bilan hebdomadaire RéviLeague (routine du dimanche soir)

Le but n'est pas de faire un rapport : c'est de **décider mieux chaque semaine** et de garder la trace de ce
qu'on a appris. Cette procédure est la copie, pour les routines cloud, du skill local `boucle-apprentissage`
de l'utilisateur.

## Règles de rigueur (non négociables)

1. **Posts de plus de 48 h seulement** (le script écarte les autres : leurs vues ne sont pas encore arrivées).
2. **Médianes, pas moyennes**, toujours avec le nombre de posts derrière.
3. Comparer le même réseau, le même format, une période proche.
4. **Pas de conclusion sous 5 posts par variante et 7 jours** : écrire « tendance, à confirmer ».
5. **Une seule variable changée à la fois par format.**
6. Écart retenu seulement au-delà de **±30 %** de la médiane de référence.
7. Noter le contexte : vacances, examens, actu, pannes de publication (`statut_reseaux` dans `historique.json`).
8. Séparer faits (chiffres), interprétation (hypothèse) et décision.
9. **Ne jamais changer le critère d'une expérience après coup.**

## Procédure

1. `git pull` sur `main`, lire `cerveau/EXPERIENCES.md`, le dernier fichier de `cerveau/bilans/` s'il existe,
   et la fin de `cerveau/STRATEGIE.md` (stats quotidiennes de Léo, à lire sans modifier).
2. Connecteur Posty, workspace `w0mwi8k5c9wzwfn7nbm` :
   - `get_analytics_detail` avec `{"days": 21, "limit": 500}` ;
   - `get_analytics_overview` avec `{"days": 7}` (chiffres du compte vs semaine d'avant).
   Le résultat de `get_analytics_detail` est gros : s'il est enregistré dans un fichier, utiliser ce chemin.
   Sinon, l'appeler par réseau (`platform` : instagram, puis tiktok, puis youtube, `limit` 200) et écrire les
   `postRows` réunis dans `/tmp/stats.json` (une liste JSON).
3. `python generateur/bilan_hebdo.py <fichier_stats> historique.json` et garder la sortie telle quelle.
   Si plus de 10 % des posts ne sont pas reliés à une vidéo, le signaler.
4. Pour chaque expérience 🧪 de `EXPERIENCES.md` dont la date de bilan est passée : appliquer son critère écrit
   et proposer ✅ gardé, ❌ abandonné ou prolongé (nouvelle date et raison). Remplir la colonne « Résultat » avec
   les chiffres. Le statut ne passe à ✅ ou ❌ qu'après accord de l'utilisateur : en attendant, écrire
   « ⏳ proposé : ✅ » (ou ❌) dans la colonne Statut.
5. Écrire `cerveau/bilans/AAAA-MM-JJ.md` avec le modèle ci-dessous.
6. Commit + push sur `main` (seulement `cerveau/bilans/` et `cerveau/EXPERIENCES.md`), message
   « Bilan hebdo AAAA-MM-JJ ».
7. Ne modifier **ni** `PROCESS.md, ni le générateur, ni les routines** : les décisions sont des propositions.

## Modèle

```
# Bilan du <date> (posts publiés du <début> au <fin>, de plus de 48 h)

## En 3 lignes
- <le fait le plus important, chiffré>
- <la tendance à surveiller>
- <la décision proposée n°1>

## Compte (7 jours vs semaine d'avant)
| Réseau | Abonnés | Vues/portée | Partages | Enregistrements | Clics vers le site |

## Formats
<sortie de bilan_hebdo.py>

## Expériences
| ID | Résultat chiffré | Verdict proposé | Pourquoi |

## Décisions proposées (3 maximum, classées par impact attendu)
1. ⏳ <décision> — preuve : <chiffres, n posts> — risque : <…>

## Nouvelles expériences proposées (1 ou 2)
| Hypothèse | Changement unique | Indicateur | Critère de décision | Bilan prévu |

## Ce qui manque pour mieux décider
<données absentes, outils à connecter>
```

Questions à se poser : quel format a la meilleure médiane par réseau, et est-ce stable ? Le meilleur post a-t-il
été porté par le sujet ou par le format ? Où les vues se perdent-elles (abonnés, clics, inscriptions) ? Quel
format coûte le plus pour le moins de résultat ? Un réseau se comporte-t-il différemment des autres ?
