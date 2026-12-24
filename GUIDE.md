# Le Brief — guide de rédaction de l'édition quotidienne

Le site est construit par `build.py` à partir de `template.html` et d'un fichier JSON d'édition. **Ne jamais modifier `template.html` ni écrire `index.html` à la main.** Le schéma exact est celui de `exemple.json` : le recopier champ par champ.

## Principes
- Tout en français. Chaque abréviation est développée à sa première apparition dans chaque fiche, par exemple « Fed (Réserve fédérale américaine) » ou « Md$ (milliards de dollars) ».
- Ne rater **aucune** des plus grosses actus de la veille, dans le monde entier : Asie, Afrique, Amériques, Moyen-Orient et Europe, pas seulement l'Europe et les États-Unis.
- Les faits doivent être sourcés et vérifiés par recherche web. Ne rien inventer : si un chiffre n'est pas confirmé, ne pas le mettre.
- Le style est express et clair.

## Structure de l'édition
- `date` : par exemple « Lundi 7 décembre 2026 ». `period` : par exemple « Actu du dimanche 6 décembre ».
- `lead` : la plus grosse info du jour (kicker, title, text, ctx, impact, why, src, et éventuellement strat).
- `figs` : 8 chiffres clés, toujours avec les mêmes libellés (`l`) : « CAC 40 », « S&P 500 », « Nasdaq », « Dow Jones », « Brent », « Or (once) », « Bitcoin », « Ether ». Chacun a le format `{"l","v","c","pk","quoi","why","src"}` :
  - `v` : la valeur ; `c` : la variation en %, avec son signe ;
  - `pk` : une phrase-clé sur ce qui s'est passé ;
  - `quoi` : « C'est quoi ? », expliqué pour un débutant (ce texte peut rester le même d'un jour à l'autre) ;
  - `why` : « Pourquoi ça a bougé », avec le contexte du jour ;
  - `src` : les sources.
  Ne mets PAS de champ `h` : `build.py` construit tout seul la courbe sur un mois à partir des éditions précédentes. Garde les mêmes libellés, sinon la courbe repart de zéro.
- `figsNote` précise l'heure de clôture des cours.
- `semaine` (**le dimanche uniquement**) : « La semaine en 5 minutes ». Format `{"period":"Semaine du … au …","title":"La semaine en 5 minutes","intro":"une phrase","items":[{"t":"titre","txt":"2-3 phrases","impact":"une phrase","src":[{"n":"Média","u":"https://lien-de-l-article"}]}]}`. **Chaque item a ses propres sources** (2 ou 3 articles précis qui confirment les faits et chiffres de cet item, pas des pages d'accueil) : elles s'affichent sous l'item. Reprends en priorité les sources des fiches de la semaine sur le même sujet. Mets au moins 5 items : les infos qui ont vraiment compté dans la semaine, tous sujets confondus. Les autres jours, n'ajoute pas ce champ.
- `essentiel` : **L'essentiel en 60 secondes**, 6 à 8 points d'une phrase. Ils couvrent les plus grosses infos de toutes les rubriques. `ref` vaut "lead" ou un morceau du titre de la fiche correspondante.
- Rubriques avec fiches complètes, nombre **minimum** de fiches : `monde` (6), `france` (4), `eco` (3), `tech` (6, dont l'Outil IA du jour), `science` (2), `culture` (2). **Ce sont des minimums, jamais des plafonds** : dès qu'il y a d'autres infos vraiment marquantes, ajoute autant de fiches que nécessaire, dans toutes les rubriques (sport compris). Ne jamais écarter un événement important pour respecter un nombre.

### Fiche standard
Le rendu affiche les champs dans cet ordre :
1. `ctx` — **La mise en contexte** : quelqu'un qui ne connaît RIEN au sujet doit tout comprendre. Elle explique qui sont les acteurs, ce que sont les institutions, d'où vient l'histoire et les notions techniques. Compter 3 à 6 phrases.
2. `text` — **Ce qui s'est passé** : les faits précis de la veille.
3. `impact` — une phrase d'impact, affichée dans la case et en tête de la fiche.
4. `why` — **L'impact** détaillé : conséquences concrètes et suite probable.
5. `fil` (facultatif) — **Le fil de l'histoire** : `{"t":"titre","items":[["date","événement"],…]}`, à utiliser pour les feuilletons en cours (guerres, crises, élections, bulle IA…).
6. `strat` (facultatif) — **Lecture stratégie** : `{"c":"Business|Géopolitique|Éco & marchés|Concept","t":"…"}`. Elle donne une lecture business, géopolitique, éco ou d'un concept clé (sans se limiter à des notions de cours). L'ajouter sur 1 fiche sur 3 environ, quand elle apporte vraiment quelque chose.
7. `src` — `[{"n":"Nom du média","u":"URL"}]`, avec au moins 1 source.

### Contenu des rubriques
- **monde** : les infos les plus importantes et marquantes du monde entier.
- **france** : politique, société, économie française.
- **eco** (Éco, business & marchés) : macroéconomie, marchés, et **business** (rachats, fusions-acquisitions, résultats d'entreprises, levées de fonds, nominations de patrons, faillites).
- **tech** (Tech, IA & crypto) : **LA rubrique prioritaire du lecteur, c'est là qu'il faut mettre le plus d'effort.** **Au moins 6 fiches** chaque jour (viser 7 ou plus dès qu'il y a de l'actu), avec au minimum ce mélange : 2 fiches IA (nouveaux modèles, OpenAI / Anthropic / Google / Meta / Mistral / xAI…, régulation, usages), 1 fiche crypto (marché, ETF, régulation, grands acteurs, stablecoins), 1 fiche tech / Big Tech (Apple, Microsoft, Nvidia, Amazon, Meta, Tesla…), 1 fiche startup ou levée de fonds (en priorité françaises et européennes quand il y en a), 1 fiche libre parmi ces sujets, plus **la fiche « Outil IA du jour »**.
  - Recherche dédiée et plus poussée que pour les autres rubriques : passe en revue au minimum TechCrunch, The Verge, Reuters Tech, Bloomberg Tech, CoinDesk, The Block, Les Echos / Maddyness / Frenchweb (French Tech), et les annonces officielles des grands labos d'IA.
  - Qualité : `ctx` particulièrement pédagogique (expliquer chaque notion technique : modèle, agent, inférence, ETF, stablecoin, levée, valorisation…), et une **Lecture stratégie** (`strat`) sur au moins la moitié des fiches tech.
  - Visibilité : au moins 2 points de **L'essentiel en 60 secondes** portent sur la tech, l'IA ou la crypto ; et si l'info du jour la plus importante est tech/IA/crypto, elle fait la une.
- **Sondage présidentielle 2027** (champ `sondage`, **uniquement** dans une fiche qui parle de l'élection présidentielle ; jamais ailleurs, jamais de fiche créée juste pour ça) : le **dernier sondage d'intentions de vote au 1er tour publié**, vérifié sur le site de l'institut ou sur un agrégateur sérieux (data.gouv.fr « Sondax », intentionsdevote.fr…). Prends **l'hypothèse la plus complète**, celle qui contient tous les principaux candidats déclarés ou pressentis (aujourd'hui notamment Le Pen ou Bardella, Mélenchon, Lisnard, Glucksmann, Philippe, Retailleau, Attal, Zemmour), et mets **tous** les candidats de cette hypothèse avec leur score exact, sans en retirer. Format : `{"inst":"institut et commanditaires","date":"dates du terrain et de publication","n":"taille de l'échantillon","marge":"marge d'erreur si connue","hyp":"quelle hypothèse est affichée","rows":[["Prénom Nom","parti",29.5],…],"note":"rappel qu'un sondage n'est pas une prédiction + fourchettes des principaux candidats selon les hypothèses","src":{"n":"…","u":"https://…"}}`. Neutralité stricte : mêmes informations pour chaque candidat, aucun commentaire sur qui « devrait » gagner.
- **Carte du monde (ordinateur)** : chaque fiche `monde` doit avoir un champ `geo` = [latitude, longitude] du lieu principal de l'info (ville ou région précise, en degrés décimaux, ex. `"geo": [50.45, 30.52]` pour Kiev). Vérifie le signe : ouest et sud sont négatifs (Washington = [38.9, -77.04]). La carte n'apparaît que sur ordinateur.
- **Outil IA du jour** (obligatoire, dernière fiche de `tech`) : `tag` = « 🛠️ Outil IA du jour ». Un outil ou une fonction d'IA réel, utilisable par un particulier ou un étudiant, **sorti ou mis à jour la veille** (le jour couvert par le brief). S'il n'y a vraiment aucune sortie notable ce jour-là, prends la plus récente des 7 derniers jours ET commence `text` par « Sorti le [date] » pour que le lecteur sache que ce n'est pas une actu du jour. `text` = ce que c'est et ce qu'il y a de nouveau ; `ctx` = les notions expliquées pour un débutant ; `impact` commence par « À quoi ça te sert : » avec un exemple concret ; `why` commence par « Comment l'essayer : » (où, gratuit ou payant, prix si connu) puis les limites. Source obligatoire (annonce officielle ou média tech). Jamais d'outil inventé ni de fonction non vérifiée ; ne pas reprendre un outil déjà présenté dans les 30 dernières éditions.
- **science** (Science & santé) : découvertes, espace, médecine, santé publique. **Pas de climat.**
- **culture** (Culture & médias) : cinéma, séries, musique, streaming, médias, expos, ET **influenceurs / créateurs de contenu** (grands événements comme le Crunch Creator, le GP Explorer ou des galas de boxe, grosses annonces, polémiques majeures, collaborations marquantes).
  - **Chaque jour, une fiche « 😂 Mème du jour »** (tag exactement `😂 Mème du jour`), en dernière fiche de la rubrique : le mème qui a le plus tourné la veille (ou, à défaut, dans les derniers jours), français ou international. `text` = ce que montre le mème et d'où il vient (plateforme, date, auteur si connu) ; `ctx` = la blague expliquée pour quelqu'un qui ne la connaît pas ; `impact` = à quoi il sert / ce qu'il dit de l'humeur du moment ; `why` = pourquoi il a percé (chiffres de vues, reprises). Champ **`img`** OBLIGATOIRE : l'image du mème doit TOUJOURS s'afficher, donc elle est copiée dans le dépôt. Procédure : trouve l'URL de l'image (balise og:image de l'article qui explique le mème, ou image du post d'origine), télécharge-la (`curl -sL -A "Mozilla/5.0" -o /tmp/meme "URL"`), vérifie avec `file /tmp/meme` que c'est bien une image (JPEG, PNG, WebP, AVIF ou GIF) qui montre le mème ou son sujet, puis convertis-la avec Python Pillow en JPEG de 1000 px maximum : `memes/AAAA-MM-JJ.jpg` (date de l'édition). Si la première image ne se télécharge pas ou n'est pas une image, essaie une autre source ; ne publie jamais le mème sans image. Ajoute ce fichier au commit. Format : `{"u":"memes/AAAA-MM-JJ.jpg","alt":"description courte","credit":"média / plateforme d'origine"}`. L'image n'apparaît que dans la fiche ouverte, jamais sur la carte. Sources : l'article qui explique le mème (Know Your Meme, Daily Dot, Fast Company, Numerama, Konbini, Le Tribunal du Net…). Pas de mème haineux, sexuel ou qui se moque d'une victime.

### Sport (`sport`)
- **Une fiche par sport, uniquement s'il y a eu un moment marquant.** Pas de fiche pour un sport sans actu.
- Sports obligatoires : Foot, Basket (NBA), F1, Tennis. build.py refuse de publier s'il manque une de ces fiches. Si un sport n'a vraiment aucune actu (intersaison, pas de match), ajoute dans edition.json un champ "sportAbsent": {"Tennis": "intersaison, aucun tournoi majeur"} avec la raison vérifiée ; il n'est pas affiché sur le site. Les 4 sports obligatoires sont un minimum, pas une limite : ajoute aussi une fiche pour **tout événement vraiment marquant dans n'importe quel autre sport** (rugby, handball, ski, cyclisme, athlétisme, MMA/UFC, boxe, natation, voile, JO, compétitions internationales des équipes de France, record, exploit, transfert ou scandale majeur, décès d'une légende…). Cherche-les activement chaque jour, en particulier les résultats des équipes de France.
- **Affaires hors terrain (à chercher chaque matin)** : en plus des résultats, fais au moins une recherche sur les grosses affaires du sport : rupture ou signature de contrat, sponsors (Nike, Adidas…), transferts, rachats de clubs, nouvelles ligues, conflits, procès, dopage, scandales. Si l'une est vraiment marquante, elle a sa propre fiche, tag `Sport business` (ou le nom du sport concerné s'il n'a pas déjà une fiche), même si le sport a déjà une fiche de résultats. Format : `"blocks": null` et `"next": ""`, avec `text` (ce qui s'est passé), `impact`, `why` (l'impact) et `src`. S'il n'y a rien de marquant, pas de fiche. Exemple raté en décembre 2026 : la rupture entre Nike et Kevin Durant.
- **Pas de mise en contexte pédagogique** : pas de champ ctx pour le sport.
- Format : `blocks` contient des blocs `{"h":"Nom de la compétition","res":[["Équipe A","2-1","Équipe B",0]],"key":"À retenir","tables":[…]}`. Le dernier nombre vaut 0 si A gagne, 2 si B gagne, -1 en cas de nul. `next` donne le prochain rendez-vous.
- **Foot** : un bloc par championnat qui a joué parmi Ligue 1, Premier League, Liga, Serie A et Bundesliga, plus la Ligue des champions et les autres coupes européennes s'il y a eu des matchs. Chaque bloc a des résultats et un classement (top et bas de tableau, format de `exemple.json`).
- Utiliser les données sportives officielles (scores, classements) et vérifier chaque score.

### Agenda (`agenda`) — « À surveiller »
- Uniquement les **3 prochains jours** (le jour de l'édition et les 2 suivants). `when` vaut par exemple « Lun. 7 déc. ».
- Champs : `when`, `time` (heure française), `tag`, `title`, `text`, `watch` (ce qu'il faut regarder, court), `impact`, `why`, `src`. Prévoir au moins 4 rendez-vous vraiment importants, sans plafond.

## Vérification obligatoire avant publication
Rien ne part en ligne sans ces deux contrôles. Ils sont faits si possible par un agent de vérification indépendant, qui n'a pas rédigé l'édition.

### 1. Exactitude : tout doit être vrai
- **Chaque fait** (qui, quoi, quand, où) est confirmé par la source citée. Rouvre la page avec WebFetch pour le vérifier ; une source qui ne dit pas ce qu'on lui fait dire est remplacée.
- **Chaque chiffre** (montants, pourcentages, bilans humains, cours, scores, classements) est vérifié mot pour mot dans une source. Les chiffres importants (lead, essentiel, chiffres clés) sont confirmés par **deux sources indépendantes**.
- **Chiffres clés :** les 8 cours sont ceux de la clôture de la dernière séance (pas un cours en séance). La variation affichée est cohérente avec la valeur de la veille.
- **Sport :** chaque score et chaque classement est vérifié avec fetch_sports_data ou un site officiel (ligue, fédération).
- **Dates et noms :** la date de l'événement est bien celle de la veille (pas un article ancien recyclé). Les noms, fonctions et titres sont actuels (vérifier qui occupe le poste aujourd'hui).
- **Agenda :** chaque rendez-vous est confirmé à la bonne date et à la bonne heure française.
- **Mise en contexte :** aucune affirmation de mémoire non vérifiée.
- **En cas de doute :** on retire l'info ou le chiffre plutôt que de publier quelque chose d'incertain. Si deux sources se contredisent, on l'écrit.

### 2. Exhaustivité : aucun événement marquant oublié
- Compare l'édition à **au moins 5 récapitulatifs indépendants** de la veille, par exemple :
  - la page « Portail:Actualité » de Wikipédia (fr) et « Portal:Current events » (en) pour la date d'hier ;
  - les unes de Reuters, AP (Associated Press), AFP (Agence France-Presse) via franceinfo ou Le Monde, BBC et Al Jazeera.
- Tout événement présent dans au moins deux de ces récapitulatifs doit figurer dans l'édition. S'il manque, ajoute-le en remplaçant l'info la moins importante de sa rubrique.
- Passe en revue chaque catégorie de « gros événement » et vérifie qu'aucun n'est oublié :
  - guerre ou attaque ;
  - catastrophe naturelle ou accident majeur ;
  - élection ou changement de gouvernement ;
  - décès d'une personnalité ;
  - décision de banque centrale ;
  - krach ou envolée de marché ;
  - gros résultat ou rachat d'entreprise ;
  - annonce IA ou tech majeure ;
  - grand résultat sportif (finale, record, titre) ;
  - événement culturel majeur.
- Vérifie spécifiquement les régions souvent oubliées : Asie, Afrique, Amérique latine.

`build.py` fait en plus des contrôles automatiques de forme : les 8 libellés de chiffres clés, le signe des variations, les liens des sources, les renvois de l'essentiel et les titres en double. Il refuse de publier si un contrôle échoue.

## Publication
```
python3 build.py edition.json   # vérifie les champs, archive l'édition précédente, écrit index.html
git add index.html && git commit -m "Brief du <date>" && git -c push.negotiate=true push origin HEAD:main
```
