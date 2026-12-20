# Veille hebdomadaire RéviLeague (routine du samedi matin)

Copie, pour les routines cloud, du skill local `veille-opportunites` de l'utilisateur. But : publier le bon sujet au
bon moment, **avant les autres**. La meilleure opportunité prouvée chez nous est l'**échéance officielle qui touche
la classe de l'élève** (« Bac 2027 : les dates » ≈ ×14 la portée habituelle). Résultat attendu : `cerveau/IDEES.md`
à jour (échéances des 60 prochains jours + idées notées).

**Important** : la routine Info actu de 9h15 produit automatiquement les idées « Info actu » notées **≥ 9** dont la
fenêtre contient le jour (voir `PROCESS.md`). Une note de 9 doit donc être méritée, et la colonne « Fenêtre » doit
contenir des **dates précises** (« 14-17/12 », « 04/12 → 18/12 »), jamais « avant les vacances ».

## 1. Sources, par ordre de rendement

1. **Calendrier scolaire et examens** : education.gouv.fr (dont le BO), eduscol, service-public.gouv.fr,
   parcoursup.gouv.fr, onisep.fr, etudiant.gouv.fr, sites des académies (ac-*.fr). Échéances des 60 prochains
   jours : vacances par zone, Parcoursup, Affelnet, inscriptions aux examens, épreuves, résultats, oraux, concours,
   journées portes ouvertes.
2. **Actualité éducation des 7 derniers jours** : les mêmes sites, puis les médias (L'Étudiant, franceinfo,
   Le Monde…) seulement pour repérer ; toute info doit être confirmée par une source officielle.
3. **Nos signaux** : dernier bilan (`cerveau/bilans/`, meilleurs posts à décliner sous un autre angle),
   `cerveau/STRATEGIE.md` et `cerveau/brouillons/` (questions posées par les élèves = sujets).
4. **Google Trends France** : `https://trends.google.com/trending/rss?geo=FR` (surtout de l'actu grand public :
   ne garder que l'école, les examens et l'orientation ; les faits du monde sont choisis chaque jour par la routine Actu monde).
5. **vidIQ, s'il est connecté et s'il reste des crédits** (`vidiq_balance` d'abord, gratuit). Budget par samedi :
   - 1 × `vidiq_instagram_tiktok_outlier_search` (5 crédits), `descriptionLanguage: ["fr"]`, `resultsPerPlatform: 10`,
     `excludeCreatorHandles: ["revileague"]`, `audienceQuery: "Culture/Region: France/French; Global: false;
     Demographics: collégiens et lycéens 11-18 ans, révisions, brevet, bac;"`, sujet « révisions brevet bac » ;
   - 2 × dernières vidéos d'un concurrent de `IDEES.md` (`vidiq_tiktok_profile_videos` ou `vidiq_ig_profile_reels`,
     5 crédits chacun) ;
   - **ne jamais descendre sous 75 crédits restants** (réserve de l'utilisateur) : sinon, sauter vidIQ.
   Ne parler de tendance qu'à partir de 2 vidéos qui surperforment sur le même angle.

## 2. Score d'opportunité (sur 12)

| Critère | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| **C** cible : touche une classe précise | non | vague | une partie | directement, avec une échéance pour elle |
| **P** preuve | intuition | marche ailleurs (1 exemple) | ≥ 2 exemples ailleurs, ou sujet proche qui a marché chez nous | même type de sujet au-dessus de la médiane chez nous |
| **U** urgence | aucune | dans plus de 30 jours | dans 8 à 30 jours | dans 7 jours ou moins, ou actu de moins de 48 h |
| **A** avance | déjà traité partout | 1 ou 2 comptes l'ont traité | peu traité | personne |

Malus : −1 production difficile (nouveau format, images rares) ; −3 source officielle manquante.
≥ 9 : produite automatiquement pendant sa fenêtre (si format Info actu) · 6 à 8 : à planifier · ≤ 5 : rejetée.
Écrire le détail : `C3 P2 U2 A2 = 9`.

## 3. Procédure

1. `git pull` sur `main`, lire `cerveau/IDEES.md`, le dernier fichier de `cerveau/bilans/`, la fin de
   `cerveau/STRATEGIE.md` et les 14 derniers jours de `historique.json` (champ `sujet`).
2. **Échéances** : relire chaque ligne (date et source toujours valables ?), supprimer celles qui sont passées,
   ajouter celles des 60 prochains jours avec : date, ce qui se passe, classe, **date de publication idéale**
   (3 à 10 jours avant une échéance, le jour même pour un résultat), source officielle (URL exacte).
   Une date non confirmée par une source officielle s'écrit « à vérifier », jamais devinée.
3. **Idées existantes** : passer en ⌛ périmée celles dont la fenêtre est finie ; re-noter les autres (l'urgence
   change avec le temps) ; ne pas toucher aux ✅.
4. **Nouvelles idées** : sources 1 à 5, chaque piste notée. Une idée ≥ 6 entre dans la liste (ID suivant), avec
   l'angle (accroche envisagée), le format (Info actu ou Conseil école ; quiz, défi et Ce jour-là sont arrêtés depuis le 20/12/2026), la fenêtre en dates précises, le
   score détaillé et la source. Les idées ≤ 5 notables vont en ❌ avec la raison (pour ne pas les reproposer).
   Ne pas proposer un sujet traité dans les 14 derniers jours, sauf mise à jour réelle.
5. **Concurrents** : compléter la section si de nouveaux comptes pertinents apparaissent (date du relevé).
6. Commit + push sur `main` (**seulement `cerveau/IDEES.md`**), message « Veille AAAA-MM-JJ : N nouvelles idées ».

## 4. Règles

- On reprend un angle, **jamais un contenu** (texte, images, montage d'un concurrent).
- Pas de sujet polémique, politique, religieux ou choquant, même tendance. Public mineur.
- Ne rien publier, ne modifier ni `PROCESS.md`, ni le générateur, ni les routines.
