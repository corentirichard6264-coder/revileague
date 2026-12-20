# Réels RéviLeague : procédure de publication

Comptes : **@revileague** sur Instagram, TikTok et YouTube, publiés via le connecteur **Posty** (posty.social),
workspace `w0mwi8k5c9wzwfn7nbm` — Instagram `ch0mwi8pwc9tsrb5hu57`, TikTok `ch0mwi8n5lm0z3bno8dp`, YouTube `ch0mwi8mpd2pxpuvaji1`.
Secours Instagram : Windsor.ai for Social Media (connecteur `instagram`, compte `17841445183468796`).
Hébergement / archive des vidéos : GitHub Pages de ce dépôt → `https://corentirichard6264-coder.github.io/revileague/reels/<fichier>.mp4`.

**Nouvelle ligne (20/12/2026, décision de l'utilisateur)** : le site RéviLeague est abandonné, **on garde le nom**.
@revileague devient un **média d'actu pour collégiens et lycéens** : environ **60 % éducation** (news de l'école, dates,
examens, orientation, conseils) et **40 % actu du monde et faits divers** (ce qui étonne, ce dont les médias français
parlent peu). Plus de quiz ni de défis. **Aucune mention du site, de « lien en bio », d'XP ou de « Rejoins la Ligue »**
(le générateur finit désormais sur « Abonne-toi »). Ton : jeune, clair, factuel, jamais sensationnaliste.

## Les publications du jour (heure de Paris) — 2 à 3 vidéos par jour depuis le 21/12/2026

| Fenêtre | Routine lancée à | Jours | Format | Fichier | Spec `type` | Contenu |
|---|---|---|---|---|---|---|
| 10h – 13h59 | 9h15 | tous les jours | **Info école** (news éducation, dates, événements) | `reels/AAAA-MM-JJ-actu.mp4` | `info` | **Une actu ou une date à venir** utile aux élèves, en tableau de 5-6 lignes + conseil + source officielle (voir « Format Info actu »). ≥ 61 s |
| 14h – 17h59 | 13h15 | lundi, mercredi, vendredi, dimanche | **Conseil école** | `reels/AAAA-MM-JJ-conseil.mp4` | `info` | **Un conseil concret et sourcé** : méthode, orientation, examens, erreurs à éviter (voir « Format Conseil école »). ≥ 61 s |
| 18h – 22h59 | 17h15 | tous les jours | **Actu monde / fait divers** | `reels/AAAA-MM-JJ-monde.mp4` | `info` | **Un fait du monde qui étonne**, vérifié par 2 médias reconnus, souvent peu repris en France (voir « Format Actu monde »). ≥ 61 s |

Par semaine : 7 Info école + 4 Conseils + 7 Actu monde = **18 vidéos, dont 11 éducation (61 %)**. Les 3 vidéos vont sur
Instagram, TikTok et YouTube. Les anciens formats Quiz du jour, Défi de la Ligue et Ce jour-là sont **arrêtés**
(20/12/2026) ; leurs sections plus bas restent pour mémoire.

**Heure de publication variable (demande de l'utilisateur, 20/11/2026) : jamais la même heure d'un jour à l'autre,
pour mesurer quel créneau donne le plus de vues.** Chaque routine tourne au début de sa fenêtre, prépare la vidéo,
puis la **programme** dans Posty (pas de publication immédiate) à une heure choisie ainsi :
1. Heures possibles = les heures pleines de la fenêtre (actu 10–13, conseil 14–17, monde 18–22).
2. Dans `historique.json`, compte combien de fois chaque heure a déjà servi pour ce format (champ `heure_publication`).
   Garde les heures les moins utilisées, **exclus l'heure utilisée la veille** pour ce format, et tires-en une au hasard.
3. Minutes au hasard (00–59). L'heure finale doit être au moins 30 min après maintenant (sinon prends l'heure suivante).
4. Note dans `historique.json`, pour chaque entrée de la vidéo : `heure_publication` (ex. « 9 ») et
   `publie_a` (ex. « 2026-11-21T09:37:00+01:00 »). C'est ce qui servira à l'analyse des créneaux.

**Les vidéos du jour durent plus d'une minute (61 s minimum, monétisation TikTok), avec voix off et musique de fond.**
Les séries peuvent dépasser 70 s si le format le demande (accord de l'utilisateur le 20/11/2026).

**Accroche (hook) — c'est elle qui décide si on reste sur TikTok.** Elle s'affiche en gros dès la 1re seconde
et la voix la lit : 2 lignes courtes maximum (`\n` entre les deux), un défi ou une promesse concrète, jamais une
description. Exemples : « 90 % des élèves se trompent\nà la question 3 », « Si tu as 5/5,\ntu as le niveau brevet »,
« Personne ne connaît la 4e\n(même les profs) », « 5 erreurs qui coûtent\ndes points au bac ». Varie l'accroche à chaque vidéo,
ne réutilise jamais la même deux fois de suite (vérifie historique.json), et varie aussi la 1re phrase de la légende.
La voix ne lit que la question (les réponses sont à l'écran) : garde les questions courtes.

**Ce qui fait percer les quiz TikTok (analyse vidIQ du 20/11/2026, quiz FR à 750 k – 950 k vues) :**
- aucune intro : la question 1 est à l'écran dès la 1re seconde, l'accroche affichée au-dessus (le générateur le fait) ;
- l'accroche est un **défi d'ego sur le score** : « Impossible d'avoir 5/5 », « Tu peux faire un sans-faute ? »,
  « Personne ne trouve la dernière » ; c'est ce format qui marche le mieux, privilégie-le ;
- la **question 1 est facile** (tout le monde doit pouvoir répondre, ça accroche), la difficulté monte, et la
  **dernière est la plus dure** (le générateur l'annonce : « Dernière question, la plus dure ! ») ;
- ~10-12 s par question, chrono 4 s avec tic-tac, réponse annoncée brièvement ;
- légende : finir par un appel à commenter précis, ex. « Écris GÉNIE en commentaire si tu as 5/5 🧠 » (varier le mot).

**Look des séries (20/11/2026, copié sur ces quiz)** : fond violet clair, carte blanche avec la question **et une image**,
**3 réponses** en gros boutons blancs empilés (A. B. C.), barre de temps, mauvaises réponses qui disparaissent, bonne
réponse en vert puis correction ; la voix annonce « Deuxième question… » et glisse « Like si tu as eu bon » (Q1) et
« Écris GÉNIE en commentaire… » (milieu). Le générateur fait tout ; la fin (score, XP, « Rejoins la Ligue ») ne change pas.
- **Mets 3 options par question** (4 possible mais moins lisible). Les options peuvent faire jusqu'à ~18 caractères.
- **Banque d'images maison (22/11/2026, choix de l'utilisateur) — à utiliser en priorité.** Le dossier `banque/`
  contient ~200 images générées sur le PC de l'utilisateur (IA locale, libres de droits). Liste dans `banque/index.md`.
  Pour chaque question, mets `"banque": "<slug>"` si un slug de l'index colle **vraiment** au sujet (ex. Colomb →
  `caravel`, cœur → `heart`), **et garde toujours un `image_query`** : il sert de secours si le slug manque. Pour la
  couverture : `"cover_banque": "<slug>"` pris dans la section Couvertures de l'index (images verticales) ou une image
  de question si rien d'autre ne va. Ne réutilise pas le même slug deux jours de suite pour le même format.
  Ces images sont des illustrations IA, pas des photos réelles : pour montrer un vrai document ou un vrai monument
  précis, préfère `image_query`.
- **Chaque question a une image** : `"image_query"` = 2-3 mots **en anglais**, concrets et visuels (« rome colosseum »,
  « human heart anatomy », « volcano eruption », « eiffel tower »). Le générateur cherche sur Openverse en domaine public /
  CC0 uniquement (aucun droit à payer, aucun crédit à citer). Tu peux aussi donner `"image"` = URL directe d'une image du
  domaine public (Wikimedia Commons). Pour une question abstraite (grammaire, calcul), choisis un objet lié au sujet
  (« open book », « calculator », « blackboard math »).
- **Vérifie chaque image** sur les images extraites (une par question) : si elle est hors sujet, moche, ou montre une
  personne reconnaissable, une marque ou un logo, change `image_query` et relance ; si rien ne va, retire `image_query`
  (la carte s'affiche sans image).

**Style « récit » : OBLIGATOIRE pour toutes les vidéos depuis le 21/12/2026** (validé par l'utilisateur le 20/12/2026 :
« passe toutes les futures vidéos dans ce format, avec la voix off bien sûr »). Les formats Info école, Conseil école et
Actu monde gardent leur sujet, leurs règles et leurs champs, mais la spec porte **`"type": "recit"`** (plus jamais `"info"`).
Rendu : une photo plein écran par ligne qui zoome, flash + « pop » à chaque info, barre de progression, étiquette de couleur
« 1/5 LABEL », valeur en très gros, sous-titres mot à mot, musique joyeuse, puis carte « À RETENIR », question, « Abonne-toi ».
- **`teaser`** (nouveau, obligatoire) : la promesse de fin, ≤ 30 caractères, dite juste après l'accroche et affichée en
  étiquette rose (« Le n°5 va te surprendre », « Attends la dernière… », « Le 5e détail est fou »). La **dernière ligne tient
  la promesse** : c'est l'info la plus étonnante (`label` du genre « le détail fou », « le plus fort »).
- **Une photo par ligne** : chaque ligne a un `image_query` (2-3 mots en anglais, concrets : lieu, paysage, objet, animal,
  « empty classroom », « school hallway », « library books ») et `cover_image_query` est rempli. Sans aucune photo, le script
  s'arrête. Les photos viennent de Wikimedia Commons (domaine public, CC0, CC BY, CC BY-SA ; jamais NC ni ND) puis Openverse.
  Vérifie chaque image extraite : ni personne reconnaissable, ni marque ou logo, ni image hors sujet ; sinon change la requête.
- **Crédits** : si le script affiche « CRÉDITS À METTRE DANS LA LÉGENDE » (fichier `…-credits.txt` à côté de la vidéo),
  recopie cette ligne telle quelle à la fin de la légende Instagram / TikTok et de la description YouTube (licence CC BY).
- `value` ≤ 20 caractères (affichée en très gros), `label` ≤ 14 caractères. `table_title`, `table_tag` et `xp` sont ignorés.
- **Voix off obligatoire** : le script doit afficher « Voix off : oui ». Si c'est « non » ou si Fish Audio échoue, **ne publie
  pas** et explique-le dans le message final. Avec la voix, la vidéo doit faire ≥ 61 s (sinon allonge les `dit`).

**Format « Info brevet / bac » (`type: "recit"` depuis le 21/12/2026, style récit ci-dessus, ajouté le 20/11/2026, inspiré des comptes d'infos brevet très enregistrés)**
- Sujet : une info **officielle et utile** pour les élèves : calcul des points et mentions du brevet, dates d'examen,
  épreuves et coefficients, oral, contrôle continu du bac, bac de français, Grand oral, Parcoursup / Affelnet (dates,
  étapes), passage en seconde, redoublement… Alterner brevet (3e) et lycée/bac. Jamais deux fois le même sujet de suite.
- **Exactitude obligatoire** : chaque chiffre et chaque date vient d'une source officielle consultée pendant la routine
  (education.gouv.fr, eduscol.education.gouv.fr, service-public.fr, parcoursup.fr, onisep.fr), pour la **session en
  cours** (2027 en 2026-2027). Si tu ne trouves pas de source officielle claire, **change de sujet**. Mets la source
  dans `source` (ex. « education.gouv.fr (BO 2026) »). Aucune rumeur, aucune réforme non publiée.
- Spec : `{"type":"recit","teaser":"Le n°5 va te surprendre","badge":"3e • BREVET","hook":"Brevet 2027 :
ta moyenne de 3e
compte pour 40 %","stamp":"OFFICIEL",
  "table_title":"brevet 2027","table_tag":"ta note finale","rows":[{"label":"examens","value":"60 % de la note","dit":"..."}, ...],
  "conseil":"Chaque contrôle de 3e compte :
ne lâche rien dès maintenant","dit_conseil":"...","source":"education.gouv.fr (BO 2026)",
  "question":"Tu le savais ?","xp":100}`
  - `hook` : 3 lignes courtes max, la 1re (en or) annonce l'examen (« Brevet 2027 : », « Bac 2027 : », « Parcoursup : »),
    puis l'info choc. `stamp` : « OFFICIEL », « NOUVEAU », « IMPORTANT » ou « DATES ».
  - `rows` : **5 ou 6 lignes** ; `label` ≤ 12 caractères, `value` ≤ 20 caractères (court, percutant).
  - **Durée ≥ 61 s** : la voix lit l'accroche, chaque ligne puis le conseil. Donne à chaque ligne un `dit` de 1-2 phrases
    qui explique (ex. « Les épreuves finales, c'est 60 % de ta note : français, maths, sciences, histoire-géo et l'oral. »)
    et un `dit_conseil` de 2-3 phrases. Si le script dit « trop courte », allonge les `dit`.
- Légende : 1 phrase choc + **« (garde-la) »** + « 🔔 Abonne-toi pour l'actu du jour » +
  hashtags dont **l'année de naissance du public** (#2012 pour les 3e de 2026-2027, #2010 pour les 1re, #2009 pour les
  Terminales) + #brevet2027 / #bac2027 + #3eme / #lycee.

**Pourquoi 2 Info actu par jour (29/11/2026, rapport Instagram + TikTok du 15 au 29/11)** : l'Info actu est le meilleur
format sur les deux réseaux (Instagram 110 à 470 comptes touchés par post, record « Bac 2027 : les dates » à 3 259 comptes,
83 partages, 55 enregistrements ; TikTok 580 à 800 vues, 2 à 6 % d'engagement). Le carrousel « Le savais-tu ? » ne touchait
que 6 à 16 comptes sur Instagram et 0,3 à 1,2 % d'engagement sur TikTok : il est arrêté (le type `carrousel` reste dans
le générateur). Règles pour les deux Info actu :
- la routine de 9h15 privilégie, un jour sur deux environ, les **calendriers complets** (le format qui a fait le plus de partages) ;
- (l'Info actu n°2 de l'après-midi a été remplacée le 29/11 par le format « Ce jour-là ») ;
- **appel à commenter = une vraie question** à laquelle on répond en un mot (« Tu es en zone A, B ou C ? », « Tu vises
  quelle formation ? »), plutôt qu'un mot à recopier (CHAMPION, CERVEAU…), qui ne donne presque aucun commentaire.

**Faire regarder et partager plus (29/11/2026, validé par l'utilisateur : points 1 à 3)** — s'applique à toutes les vidéos :
1. **Appel au partage** — chaque Info actu et chaque « Ce jour-là » a un champ `partage` : une phrase courte qui désigne
   **la personne à qui envoyer la vidéo** (« Envoie-la à ton pote de 3e », « Envoie-la à ton pote qui passe le bac »,
   « Envoie-la à ton pote gamer »). Elle s'affiche en grosse étiquette rouge **au milieu de la vidéo** (entre deux lignes du tableau, avec un « ding ») et la voix la dit à ce moment-là : même ceux qui ne regardent pas jusqu'au bout la voient. La légende la
   reprend aussi (« 📤 Envoie-la à… » ou « Tag un pote qui… »). Quiz et défis : ajoute en légende « Tag un pote qui
   ferait moins que toi 😏 » (varie la formule).
2. **Accroche dès la 1re seconde** — la 1re ligne de `hook` doit frapper tout de suite : un chiffre, une échéance ou
   « Si t'es en 3e / en Terminale… » (8 mots maximum), jamais une phrase d'introduction. Dès qu'une ligne a une photo,
   cette photo est affichée dès la 1re seconde (le générateur le fait) : mets la photo la plus forte sur une des
   premières lignes.
3. **Compte à rebours quotidien** — chaque **Info actu** (routine de 9h15) porte `compte_a_rebours` : le badge en haut
   à droite devient « J-207 AVANT LE BREVET » (rouge) et la voix commence par « J moins 207 avant le brevet ! ». Le
   générateur calcule le nombre de jours le jour du rendu. Valeurs : sujet collège / 3e →
   `{"examen": "brevet", "date": "2027-06-24"}` (1er jour des écrits du brevet 2027) ; sujet lycée →
   `{"examen": "bac", "date": "2027-06-14"}` (philosophie, 1re épreuve écrite du bac 2027). Légende : commence par
   « J-207 avant le brevet ⏳ » (ou le bac). C'est le rendez-vous du matin.

**Format « Ce jour-là » (ARRÊTÉ le 20/12/2026, pour mémoire) (`type: "info"`, routine de 13h15, demandé par l'utilisateur le 29/11/2026, remplace l'Info actu n°2)**
- **Le sujet** : un événement qui s'est passé **à la date du jour** (même jour et même mois, n'importe quelle année), choisi
  pour intéresser des collégiens et lycéens et, si possible, en lien avec le programme (histoire, sciences, littérature,
  inventions, explorations, sport, arts). On le **raconte** comme une petite histoire : le contexte, ce qui s'est passé, et
  pourquoi ça compte encore aujourd'hui. Varie les époques et les domaines d'un jour à l'autre (historique.json, champ `sujet`).
- **À éviter** : les événements violents ou choquants racontés en détail (attentats, massacres, catastrophes avec victimes),
  la politique actuelle, les sujets religieux polémiques. Une guerre ou une bataille peut être évoquée sobrement si elle est au
  programme, sans détail macabre.
- **Le saint du jour** : toujours en fin de vidéo, dans la carte « conseil », au format « Aujourd'hui, on fête les <prénom(s)> ».
  Source : le calendrier des saints de **nominis.cef.fr** (site de l'Église catholique en France), à recouper avec un 2e calendrier
  reconnu. On cite le prénom fêté, sans prosélytisme.
- **Exactitude** : la date (jour, mois, année) et chaque fait sont vérifiés sur **deux sources sérieuses** (encyclopédie,
  musée, archives, site institutionnel, BnF/Gallica, Larousse…). Wikipédia peut servir de point de départ mais doit être
  recoupée. Si la date varie selon les sources, ou en cas de doute, on choisit un autre événement.
- **Spec** : `stamp` « CE JOUR-LÀ » ; `hook` du type « 29 novembre :\nle jour où… » (1re ligne en or = la date du jour) ;
  `table_title` = l'année ; 5-6 `rows` (« où », « qui », « quoi », « pourquoi c'est important », « le savais-tu »…) avec un `dit`
  narratif de 1-2 phrases chacun ; `conseil` = « Aujourd'hui, on fête les … » ; `conseil_titre` = « SAINT DU JOUR » (titre de la carte dorée) ; `source` = les 2 sources ; `cover_text` = la date +
  l'événement ; `cover_image_query` = une image du domaine public en lien (portrait d'époque, monument, objet…).
- **Photos au fil de la vidéo (29/11/2026, demande de l'utilisateur)** : ajoute à **3 ou 4 lignes** du tableau un champ
  `image_query` (2-3 mots en anglais) ou `image` (URL directe d'une image du domaine public / CC0, ex. Wikimedia Commons) :
  la photo apparaît sous le tableau, comme une photo posée, quand la voix parle de cette ligne. Elle doit montrer ce qui
  est dit (le lieu, l'objet, l'époque…). **Jamais** de capture d'un jeu, film ou logo protégé, ni de personne vivante
  reconnaissable. Vérifie chaque photo sur une image extraite (ffmpeg à l'instant de la ligne) et change-la si elle est hors
  sujet ; sans bonne photo, laisse la ligne sans image. Ça marche aussi pour l'Info actu.
- **Légende** : la date et l'événement en 1re phrase + « (garde-la) » + une vraie question (« Tu connaissais cette histoire ?
  Oui ou non ? ») + « Bonne fête aux <prénom> ! 🎉 » + « 🔔 Abonne-toi pour l'actu du jour » +
  hashtags (#cejourla #histoire #onthisday #culturegenerale + matière + prénom fêté).

**Format « Info actu » (`type: "recit"`, style récit ci-dessus, routine de 9h15, publication 10h–14h, ajouté le 22/11/2026)** — même rendu que l'Info
brevet / bac, mais centré sur **l'actualité et le calendrier** (demande de l'utilisateur : « des news, des dates, des
événements qui peuvent servir et intéresser les élèves », car la vidéo « Bac 2027 : toutes les dates » a fait
x14 la portée habituelle avec 57 partages et 40 enregistrements sur Instagram).
- **D'abord, la liste d'idées `cerveau/IDEES.md` (ajouté le 03/12/2026, validé par l'utilisateur).** Prends l'idée qui
  remplit TOUTES ces conditions ; s'il y en a plusieurs, la mieux notée, puis celle dont la fenêtre se ferme le plus tôt :
  1. statut 🆕 ou 📌, format « Info actu », **score ≥ 9** ;
  2. **aujourd'hui est dans sa fenêtre** (colonne « Fenêtre ») ;
  3. sujet non traité dans les 14 derniers jours (historique.json, champ `sujet`) et différent de l'Info actu d'hier ;
  4. **sa source officielle est relue aujourd'hui et confirme l'info** (la liste peut dater de plusieurs jours : la règle
     « Vraie info ou fake news ? » s'applique en entier). Sinon, l'idée est sautée et notée « source à revoir » dans IDEES.md.
  Une telle idée passe avant la règle « calendriers complets un jour sur deux ». Une fois la vidéo programmée, passe son statut
  à « ✅ produite (reels/AAAA-MM-JJ-actu.mp4) » dans IDEES.md et ajoute ce fichier au commit de l'étape 5. Si aucune idée ne
  remplit les 4 conditions, ou si une actu de moins de 48 h est clairement plus importante (à dire dans la notification),
  continue avec la recherche ci-dessous.
- **Sinon, cherche** (WebSearch / WebFetch) ce qui est nouveau ou proche, dans cet ordre :
  1. **Actus des 7 derniers jours** : annonces du ministère, réformes publiées, nouveaux textes au BO, changements
     d'examens, résultats de concours ou classements officiels (education.gouv.fr/actualites, service-public.fr/actualites,
     eduscol, onisep.fr, parcoursup.fr, etudiant.gouv.fr).
  2. **Dates à venir dans les 30 prochains jours** : vacances scolaires (par zone), ouverture/clôture Parcoursup,
     journées portes ouvertes, salons de l'orientation, inscriptions aux examens, brevets/bacs blancs habituels,
     concours (Kangourou, Olympiades…), Journée nationale…
  3. **Calendriers officiels utiles** à rappeler (examens 2027, Parcoursup 2027, vacances 2026-2027), en variant
     l'angle (« dans 3 semaines : … », « ce qui change en janvier »).
- Les médias (Le Monde, franceinfo, L'Étudiant, Ouest-France…) servent à **repérer** une actu ; chaque chiffre/date
  affiché doit être **confirmé sur une source officielle**. Une simple annonce non publiée au BO → tampon « ANNONCE »
  et le dire clairement (« le ministre a annoncé… »). Rumeur, polémique politique ou info non confirmée → on n'en parle pas.
- **Vraie info ou fake news ? (règle prioritaire, demandée par l'utilisateur)** — une info n'est publiée que si
  TOUTES ces conditions sont remplies, sinon on change de sujet :
  1. **Source primaire officielle** trouvée et lue : la page elle-même sur un domaine officiel exact
     (education.gouv.fr, eduscol.education.gouv.fr, service-public.fr, legifrance.gouv.fr, parcoursup.fr, onisep.fr,
     etudiant.gouv.fr, site d'une académie en ac-*.fr). Méfie-toi des domaines qui imitent (« education-gouv.fr »,
     « .com » …) et des captures d'écran.
  2. **Date vérifiée** : la page est datée et l'info concerne la session / l'année en cours (pas une vieille actu
     qui recircule, pas une ancienne réforme abandonnée).
  3. Si l'info vient d'un média : **au moins deux médias reconnus et indépendants** la rapportent ET la source
     officielle la confirme. Une info vue seulement sur TikTok, X, Instagram, un forum, un site satirique (Le Gorafi…)
     ou un seul média = **rejetée**.
  4. Les chiffres et dates affichés sont **recopiés exactement** de la source officielle, sans arrondi ni extrapolation.
  5. Projet, consultation ou déclaration d'un ministre pas encore publiée au BO / Journal officiel → seulement avec le
     tampon « ANNONCE » et le mot « annoncé », jamais présenté comme acté.
  6. En cas de doute, contradiction entre sources ou sujet polémique → on ne publie pas cette info.
  Note dans `historique.json` (champ `sources`) **les URL exactes** utilisées, et cite la source officielle dans la
  vidéo et la légende.
- `stamp` : « NEWS », « DATES », « À VENIR », « OFFICIEL » ou « ANNONCE ». Accroche avec l'échéance ou la nouveauté en 1re
  ligne (« Vacances de Noël : », « Parcoursup 2027 : », « Nouveau au brevet : »).
- Ne jamais refaire un sujet déjà traité les 14 derniers jours (historique.json, champ `sujet`), sauf mise à jour réelle.
- Légende : « (garde-la) » + l'appel à commenter + hashtags avec l'année de naissance du public concerné + #actu #education.
- Si aucune actu ni date ne passe ces règles, fais une Info brevet / bac classique sur un autre sujet que celle du matin.

**Format « Conseil école » (`type: "recit"`, style récit ci-dessus, routine de 13h15 les lundi, mercredi, vendredi et dimanche, publication
14h–17h59, ajouté le 20/12/2026)**
- Sujet : **un conseil concret et utile tout de suite** : méthode de révision (auto-test, répétition espacée, fiches),
  organisation, préparer un brevet ou un bac blanc, réussir un oral, erreurs fréquentes aux examens (rapports de jury,
  eduscol), orientation (Onisep, Parcoursup, Affelnet, métiers), droits et démarches des élèves (service-public.fr).
  Le relier au calendrier quand c'est possible (bacs blancs en janvier, vœux Parcoursup, conseils de classe…).
- Exactitude : chaque affirmation chiffrée ou « officielle » vient d'une source sérieuse lue pendant la routine
  (eduscol, education.gouv.fr, onisep.fr, service-public.fr, réseau Canopé, ou une étude reprise par deux médias
  reconnus). Pas d'avis médical : sommeil, stress ou alimentation → rester général et citer une source officielle
  (santé.fr, ameli.fr). Sans source, changer de conseil.
- Spec : `badge` « 3e • MÉTHODE », « LYCÉE • ORIENTATION »… ; `stamp` « CONSEIL », « MÉTHODE » ou « ORIENTATION » ; `hook`
  avec un chiffre ou une erreur (« 5 erreurs qui coûtent\ndes points au brevet ») ; 5-6 `rows` avec `dit` ; `conseil` =
  l'action à faire ce soir ; `partage` ; `compte_a_rebours` brevet ou bac selon le public visé ; `source`.
- Légende : 1 phrase choc + « (garde-la) » + une vraie question + partage + « 🔔 Abonne-toi pour l'actu du jour » +
  hashtags dont l'année de naissance du public (5 maximum).

**Format « Actu monde » (`type: "recit"`, style récit ci-dessus, routine de 17h15 tous les jours, publication 18h–22h59, demandé par
l'utilisateur le 20/12/2026 : « du fait divers, de l'info actu sur le monde en général et des choses dont on ne parle
pas forcément dans les médias français »)**
- Sujet : **un fait du monde qui étonne et fait parler** : insolite, découverte scientifique, espace, animaux, record,
  environnement, technologie, sport, société, une règle ou une école d'un autre pays qui surprend (« Au Japon, les élèves
  nettoient leur classe »). Priorité aux faits de **moins de 72 h**. Un sujet sur deux environ touche les **jeunes ou
  l'école ailleurs dans le monde**. Angle : « pourquoi c'est fou » et « ce que ça change », compréhensible à 13 ans.
  Jamais le même sujet ni le même pays deux jours de suite (historique.json, champ `sujet`).
- **Où chercher** (WebSearch / WebFetch, en anglais et en français) : AP, Reuters, AFP, BBC, The Guardian, NPR, DW, NHK
  World, ABC (Australie), CBC, Al Jazeera English, Le Monde, franceinfo, et les sources primaires (NASA, ESA, CNRS,
  universités, revues scientifiques, autorités). « Peu repris en France » = rapporté par au moins 2 médias étrangers
  reconnus et absent ou presque des grands sites français (le vérifier par une recherche en français) : le dire dans la
  légende (« Presque personne n'en parle en France »).
- **Vérification (BLOQUANT si une condition manque)** : 2 médias reconnus et indépendants (ou 1 source primaire officielle
  + 1 média) rapportent le fait, datés de moins de 7 jours ; chiffres et noms de lieux recopiés exactement ; jamais une
  vidéo virale seule, une capture, un compte X / TikTok / Instagram, un forum, un tabloïd seul (Daily Mail, The Sun, New
  York Post, Daily Star…) ni un site satirique (The Onion, Le Gorafi, Babylon Bee) ; sources qui divergent → autre sujet ;
  « selon la police », « présumé » quand c'est le cas. URL exactes dans `historique.json` (champ `sources`).
- **Sujets interdits (public mineur, BLOQUANT)** : meurtre, viol ou violence sexuelle, suicide ou automutilation,
  torture, maltraitance d'enfant, attentat, guerre en cours, bilan morbide ou détail macabre ; nom, visage ou photo d'une
  victime, d'un suspect ou d'un mineur ; défi dangereux expliqué de façon imitable ; politique partisane, élections,
  religion ; rumeur sur une personne ; théorie du complot ; moquerie d'une personne réelle. Permis **avec sobriété** :
  accident ou catastrophe naturelle sans détail macabre, seulement avec un angle utile (sauvetage, prévention, science,
  solidarité). Un sujet sur le harcèlement ou les réseaux cite 3018 / 3114 / 119 dans la carte conseil.
- **Ton** : factuel et neutre, on étonne sans faire peur ; jamais « terrible drame », « choc », « horreur » en accroche.
- **Images** : `image_query` sur chaque ligne (pays, paysage, drapeau, carte, animal, objet), licences du style récit. Jamais
  la photo de presse de l'événement (droits), jamais d'image IA réaliste (conformité, point 1), jamais de personne réelle
  reconnaissable. La couverture montre le lieu ou l'objet.
- Spec : `badge` « ACTU MONDE » ; `stamp` « INSOLITE », « MONDE », « SCIENCE », « RECORD » ou « ÉCOLE AILLEURS » ; `hook` de
  2-3 lignes, la 1re en or = le lieu (« Japon : », « Au Canada, »), puis le fait étonnant ; `table_title` « l'histoire » ;
  5-6 `rows` narratifs (où, quand, quoi, pourquoi, et maintenant, le détail fou) avec `dit` ; `conseil` = ce qu'il faut
  retenir, `conseil_titre` « À RETENIR » ; `partage` (« Envoie-la à ton pote qui… ») ; `question` = une question d'avis
  (« Tu trouves ça normal ? ») ; `source` = les 2 médias ; pas de `compte_a_rebours`.
- Légende : le fait en 1re phrase + une question d'avis (oui / non) + « 📤 Envoie-la à… » + « 🔔 Abonne-toi pour l'actu du
  jour » + 5 hashtags maximum (#actu #info #monde + pays + thème). YouTube : titre = le fait en ≤ 100 caractères.

**Ce qui marche dans l'actu sur TikTok FR (audit vidIQ du 20/12/2026, vidéos à 30 à 930 fois la médiane de leur compte)** :
accroche **texte en gros dès la 1re seconde qui raconte le fait** (« Une épreuve sans maquillage pour ce concours »),
voix off qui démarre immédiatement, musique de fond tendue, sous-titres dynamiques, beaucoup de changements d'image,
45 à 70 s. Les faits qui concernent **des jeunes ou l'école** font les plus gros scores (3,6 M de vues pour un élève
harcelé pendant un spectacle de Noël). Notre rendu (tableau + photos posées + voix) coche l'accroche, la voix et la
musique ; pour le rythme, mettre une photo sur **au moins 4 lignes** et garder des `dit` courts.

**Design commun (22/11/2026, demande de l'utilisateur : « on se base sur ce modèle maintenant »)** : toutes les vidéos
(quiz, défi, info actu) et le carrousel ont le look de la vidéo « Brevet 2027 » : fond cahier à carreaux, logo et
bandeau bleu nuit, 1re ligne de l'accroche en or, cartes blanches bordées de bleu nuit. Le générateur le fait seul. La
fin des vidéos (score, XP, « Rejoins la Ligue », « Lien en bio ») ne change pas.

**Couverture / miniature (22/11/2026, style choisi par l'utilisateur)** : photo plein écran **en rapport avec le
sujet**, assombrie, logo + badge en haut, encadré bleu nuit avec le type (QUIZ DU JOUR / INFO BREVET / BAC / DÉFI DE
LA LIGUE) et **seulement le sujet de la vidéo**, tampon rouge. Pas de « 8 questions • +400 XP ». Dans chaque spec vidéo :
- `cover_text` : 2 lignes courtes qui disent de quoi parle la vidéo (ex. « Capitales, cœur,
Charlemagne, la Loire… »,
  « Brevet 2027 :
le calcul de ta note », « Vacances de Noël :
les dates par zone ») ;
- `cover_image_query` : 2-3 mots en anglais pour la photo (sinon la photo de la 1re question est reprise ; obligatoire
  pour une info). Pas de personne reconnaissable, ni marque, ni logo : vérifie la 1re image de la vidéo et change la
  requête si la photo est hors sujet.

**Voix off fixe (25/11/2026, plainte de l'utilisateur : « la voix chante dans l'intro »)** : le générateur impose une seule voix Fish Audio (« Projet », jeune homme clair, `reference_id` cfbea78849c445c2b75942d4a848f619) et le modèle **s1** (température 0,5), au lieu du modèle expressif s2.1 sans voix de référence qui changeait de voix à chaque phrase et se mettait parfois à chanter. Une prise anormalement lente ou rapide est refaite automatiquement. Ne pas remettre `FISH_MODEL` s2.1 ni retirer la voix de référence. **Voix validée par l'utilisateur le 29/11/2026** (Info actu « jours fériés 2027 ») : c'est la voix de toutes les vidéos (infos, quiz, défis) ; ne jamais définir `REVI_VOICE_ID` ni changer de voix sans son accord. Après le rendu, **écoute-contrôle** : extraire les 4 premières secondes (`ffmpeg -t 4`) et vérifier que la durée de l'intro correspond à une phrase parlée ; si le script affiche plusieurs « prise anormale » pour l'accroche, reformule-la (phrase simple, ponctuée).

**Voix off (22/11/2026)** : le générateur adapte le texte avant de le faire lire (« 8/8 » → « 8 sur 8 », « 3e » →
« troisième », « 1re » → « première », « Tle » → « terminale », dates « 14/06/2027 » → « 14 juin 2027 », « 8h30 » →
« 8 heures 30 », « % », « n° », sigles BO/DNB/AB/TB, mots EN CAPITALES lus normalement, retour à la ligne = pause si
une nouvelle phrase commence). Écris quand même des phrases bien ponctuées et accentuées (é, è, à, ç…) dans les `dit`,
et mets un `dit` dès qu'un mot risque d'être mal lu (sigle rare, nom étranger, formule).

**Carrousel « Le savais-tu ? » (`type: "carrousel"`, 22/11/2026)** — un post photo pour changer des vidéos :
- Spec : `{"type":"carrousel","badge":"LE SAVAIS-TU ?","hook":"3 règles que tout le monde\noublie au contrôle",
  "infos":[{"badge":"6e • FRANÇAIS","title":"a ou à ?","lines":["Remplace par « avait » :","si ça marche, c'est « a »"],
  "example":"Il a (avait) faim / Il va à Paris"}, … exactement 3 infos …]}`. `lines` : 2 ou 3 lignes ≤ 32 caractères.
- Commande : `python3 generateur/make_reel.py spec.json reels/AAAA-MM-JJ-savais.jpg` → écrit `…-savais-1.jpg` à `-5.jpg`
  (1080×1350). Regarde les 5 images avant de publier.
- Publication Posty : un `create_media_upload` + PUT + `complete_media_upload` par image (contentType image/jpeg,
  width 1080, height 1350), puis `create_post` avec les 5 `mediaIds` **dans l'ordre**. Réseaux : Instagram (carrousel) ;
  TikTok en mode photo si Posty l'accepte (metadata `{"privacyLevel": "PUBLIC_TO_EVERYONE", "allowComment": true, "allowDuet": true, "allowStitch": true}`) — si le submit refuse TikTok,
  retire le contenu TikTok (`delete_post_content`) et publie sur Instagram seul, en le signalant. **Pas de YouTube.**
- Légende : accroche + « (garde-le 📌) » + « Glisse pour voir les 3 infos 👉 » + appel à commenter + « 🔔 Abonne-toi pour l'actu du jour » + hashtags.

Le générateur refuse une `serie` ou une `astuce` de moins de 61 s (il faut dépasser 1 min pour la monétisation TikTok) : ajouter une question / une info dans ce cas.
La musique de fond est une boucle originale synthétisée par le générateur (libre de droits, aucun son à ajouter
dans TikTok/Instagram). La voix off (Fish Audio) lit l'intro, chaque question ou info, et la fin : si le script affiche
« Voix off : non », la vidéo ne respecte pas la consigne → le signaler dans la notification.
Alterner les matières (maths, français, histoire-géo, SVT, physique-chimie, anglais, philo en Terminale) et les niveaux,
y compris à l'intérieur d'une série. Ne jamais répéter une question déjà présente dans `historique.json`.

## Conformité avant publication (ajouté le 03/12/2026, validé par l'utilisateur)

Le public est surtout mineur (11-18 ans) : une erreur peut faire suspendre le compte. **Chaque vidéo passe ce
contrôle à l'étape 3 bis.** Résultat possible pour chaque point :
**BLOQUANT** = on ne programme pas cette vidéo, on corrige et on recontrôle ; si c'est impossible, on ne publie pas
et on le dit dans la notification. **À SIGNALER** = on publie, mais on le dit dans la notification.

1. **Aucune image IA réaliste d'un lieu, d'une personne ou d'un événement réels** (AI Act art. 50, en vigueur depuis
   le 2 août 2026 ; TikTok et YouTube imposent alors une étiquette « contenu IA », que Posty ne sait pas cocher à ce
   jour). Les images de `banque/` sont des illustrations : ok pour un objet ou une idée, **pas** pour montrer un vrai
   monument, un vrai document ou une vraie personne → utiliser `image_query` (photo du domaine public). Sinon : BLOQUANT.
2. **Aucune personne vivante reconnaissable, aucune marque, aucun logo, aucune capture de jeu, film ou série**
   (images, couverture, texte affiché). Sinon : BLOQUANT.
3. **Droits** : images uniquement domaine public / CC0 (Openverse, Wikimedia) ou banque maison ; une image CC BY
   impose le crédit de l'auteur dans la légende (sinon BLOQUANT) ; musique = la boucle du générateur uniquement,
   jamais un son tendance incrusté dans le fichier.
4. **Exactitude** : chaque chiffre et chaque date affichés ont leur source notée dans `historique.json` (règle
   « Vraie info ou fake news ? »). Source manquante ou doute : BLOQUANT.
5. **Protection des mineurs dans la légende et la vidéo** : aucun lien, aucun prix ni
   « gratuit », aucun code promo, aucun jeu-concours, aucune invitation en message privé. L'appel à commenter ne
   demande **jamais** d'info personnelle (âge exact, ville, école, nom, photo, autre réseau) : « Tu es en quelle
   classe ? » ou « zone A, B ou C ? » sont permis, « Tu es dans quel collège ? » ne l'est pas. Sinon : BLOQUANT.
6. **Sujets sensibles** : pas de détail violent ou choquant, pas de politique partisane, pas d'avis religieux,
   médical ou juridique. Pour l'Actu monde, la liste des sujets interdits de la section « Format Actu monde » s'applique
   en entier. Un sujet de harcèlement ou de mal-être cite les numéros officiels (**3018** harcèlement
   et violences numériques, **3114** prévention du suicide, **119** enfance en danger). Sinon : BLOQUANT.
7. **Publicité** : aucun partenariat ni produit offert sans accord de l'utilisateur ; s'il y en a un, mention
   « Publicité » obligatoire. Toute nouveauté de ce type : À SIGNALER.

La notification finale contient une ligne « Conformité : OK » ou la liste des points BLOQUANT / À SIGNALER.
Règles complètes : skill local `conformite-contenu` de l'utilisateur (pour toute question, demander à l'utilisateur).

## Étapes d'une publication

1. Lire `historique.json` pour éviter les doublons.
2. Écrire la spec JSON (voir l'en-tête de `generateur/make_reel.py`). Règles :
   - contenu **exact et vérifié** (une seule bonne réponse, distracteurs plausibles) ;
   - textes courts : options ≤ 18 caractères, lignes ≤ 30 caractères, `\n` pour couper ;
   - caractères interdits par la police : ⁴ ⁵ ᵉ → (écrire « 4e », « puissance 5 », « donc ») ; le script refuse sinon ;
   - pas d'emoji dans la vidéo ; aucun personnage, marque ou œuvre protégée.
   - **voix off** (séries et astuces) : lue par Fish Audio si `FISH_API_KEY` est définie dans l'environnement. Quand l'écrit
     se lit mal (puissances, fractions, sigles, dates), ajouter `dit_question` / `dit_explication` à la question
     (ou `dit` à une info d'astuce) avec la phrase à prononcer (ex. « 2 puissance 3 fois 2 puissance 2 ? A : 10. B : 32. C : 64. D : 12. »).
3. `python3 generateur/make_reel.py spec.json reels/AAAA-MM-JJ-<quiz|info|actu|defi>.mp4`, puis extraire des images
   avec ffmpeg (la 1re image = couverture automatique, puis une par question / info) et les regarder.
   Le script affiche « Voix off : oui/non » : si c'est « non » ou si Fish Audio échoue, le signaler dans le message final.
3 bis. **Contrôle de conformité** sur les images extraites, la spec et la légende (section « Conformité avant
   publication » ci-dessus). Un point BLOQUANT : corriger et refaire l'étape 3, ou ne pas publier.
4. Choisir l'heure de publication (règle « Heure de publication variable » ci-dessus).
5. Commit + push sur `main` (vidéo + ajout à `historique.json`, une entrée par question / info, avec `heure_publication`
   et `publie_a`).
6. **Programmer** via Posty : `create_media_upload` → PUT du fichier sur `uploadUrl` avec tous les `uploadHeaders` →
   `complete_media_upload` → `create_post` (3 contenus, **`scheduledAt` = l'heure choisie**, ISO avec le décalage
   de Paris, ex. `2026-11-21T09:37:00+01:00`) → `act_on_post` submit (skipApproval) → `act_on_post` publish **at: scheduled**
   → `get_post` doit montrer le post programmé à la bonne heure. TikTok : metadata `{"privacyLevel": "PUBLIC_TO_EVERYONE", "allowComment": true, "allowDuet": true, "allowStitch": true}`.
   **Ne jamais oublier `allowComment: true`** : sans lui, Posty envoie `false` par défaut et la vidéo sort avec les
   commentaires désactivés (constaté le 22/11/2026 sur toutes les vidéos TikTok publiées jusque-là).
   YouTube : metadata `{"title": ≤ 100 caractères, "privacyStatus": "public", "visibility": "public"}`, description
   = la légende sans lien + #shorts (plus de lien vers le site depuis le 20/12/2026). (Le 20/11/2026, toutes les vidéos YouTube étaient arrivées en **privé** : sans ces
   deux champs, Posty les envoie peut-être en privé. Au contrôle de l'étape 8, ouvre le lien YouTube : si la page dit
   « Vidéo privée », signale-le dans la notification.)
7. Légende Instagram / TikTok : 1 phrase d'accroche + appel à commenter (une vraie question) + appel au partage +
   « 🔔 Abonne-toi pour l'actu du jour » + **5 hashtags maximum** (limite Instagram depuis décembre 2025). Jamais de lien.
8. **Contrôle de la publication précédente** : chaque routine relit avec `get_post` le post programmé par la routine
   d'avant (dernier `posty_post_id` de `historique.json`) et note dans l'historique le statut par réseau. Si Instagram a
   échoué : publier en secours avec Windsor `execute_action` (`create_video_post`, params
   `{video_url, caption, share_to_feed: true}`) à partir de l'URL GitHub Pages (vérifiée avec WebFetch). Commit + push.

En cas d'échec (publication refusée, accès GitHub/Posty perdu) : ne pas réessayer en boucle, notifier l'utilisateur avec la cause.
