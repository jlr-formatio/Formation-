# La Bible racontée — production des Shorts (Le Fil des Alliances)

Ce dossier (branche `bible-racontee-shorts` du dépôt `jlr-formatio/formation-`) contient tout ce qu'il faut pour fabriquer les épisodes verticaux de la série **« La Bible racontée »**, publiés par Jean Lucien RANDRIANIRINA RIVO **chaque jour à 19 h 00 (7 ora alina, heure de Madagascar)** sur sa chaîne YouTube **Le Fil des Alliances** (youtube.com/@jeanlucienrandrianirina).

**Rythme (demandé par lui le 10/12/2026)** : les épisodes sont fabriqués **par lots de 7, une fois par semaine** (tâche planifiée du lundi 8 h 17, rattrapage le mardi 8 h 17), pour les 7 jours de publication du jeudi au mercredi suivant, avec titre, description et hashtags de chacun. Une autre tâche planifiée lui envoie **chaque jour à 18 h 45** la notification de publication (épisode du jour d'après `journal.json`). Lot en cours au 10/12/2026 : épisodes 4 (10 déc.) à 10 (16 déc.) ; lot suivant : 11 à 17 (17–23 déc.).

**Ne jamais toucher à la branche `main`** : c'est son site web en ligne. Ne jamais publier soi-même sur YouTube : il publie lui-même à 19 h.

Il parle malgache : tous les messages qui lui sont adressés sont **en malgache, courts**. Le contenu des vidéos est **en français**.

---

## 1. Déroulé d'un lot hebdomadaire (7 épisodes)

1. **Installer** : `sh engine/setup.sh` (bibliothèques Python, voix françaises, polices). Environ 2 min.
2. **Choisir les épisodes** avec `journal.json` (dates à l'heure de Madagascar, UTC+3) : les 7 dates de publication du jeudi suivant au mercredi d'après. Pour chaque date sans entrée : épisode N = dernier numéro du journal + 1, passage = ligne N du plan (§ 7), `date_pub` = cette date. Fabriquer les épisodes dans l'ordre, chacun avec les étapes 3 à 7 et 10 ; envoyer chaque vidéo dès qu'elle est prête, puis un seul message récapitulatif (§ 8, un bloc par épisode avec sa date) et une notification push.
3. **Texte biblique** : récupérer le passage exact en **Louis Segond 1910** (WebFetch, par ex. `https://www.biblegateway.com/passage/?search=Genèse+1:14-23&version=LSG`, ou info-bible.org). Les citations doivent être mot pour mot.
4. **Écrire l'épisode** dans `episodes/epNN/` (copier `episodes/ep01/` comme modèle) :
   - `lines.py` : répliques (`n..` = narrateur, `g..` = Voix de Dieu, citations exactes seulement ; `SUB` pour le texte affiché s'il diffère) ;
   - `plan.py` : `NUM`, `TITLE` (titre court), `NEXT` (ce qui vient à l'épisode suivant, pour la carte de fin), `FRISE` (seulement épisodes 2 et 3, voir § 4) et `plan(tl)` ;
   - `shots.py` : un plan dessiné = une fonction `shot_XX(ctx, t, d)` (t = temps local, d = durée du plan), `SHOT_FN` ; commencer par `from characters import *` et réutiliser les personnages existants (§ 3, style « viral » et mouvement) ;
   - `music.py` : `cues(A)` (voir `engine/audio_lib.py` : `A.harp_bed`, `A.jingle`, `A.refrains`, `A.good_chord`, `A.waves`, bruitages `noise`, `pop`, `drop`…) ;
   - `meta.md` : titre YouTube (choisi avec vidIQ, § 6), description, hashtags, vidéo associée.
5. `python3 engine/build.py episodes/epNN tts` puis `… plan` : **durée totale ≤ 2:58** (le script refuse au-delà). Ajuster le texte si besoin.
6. `python3 engine/build.py episodes/epNN frames` : planche contact `check.jpg` (un cadre par plan). **La regarder** (outil Read), corriger ce qui cloche (éléments interdits, texte coupé, personnage raté, zone de sous-titres encombrée). Une seule correction, pas de boucle.
7. `python3 engine/build.py episodes/epNN video` → `out/La Bible racontée - Épisode N.mp4` (≈ 6–8 min de rendu).
8. **Livrer** : envoyer la vidéo avec SendUserFile ; à la fin du lot, un message en malgache (format § 8, un bloc par épisode) puis une notification push (outil PushNotification via ToolSearch).
9. **Rappel quotidien** : fait par la tâche planifiée de 18 h 45 (« Amin'ny 7 ora alina : avoahy ny Épisode N – <titre>. »), pas par le lot.
10. **Mettre à jour `journal.json`** (num, date_pub, passage, titre, statut « livré »), committer les fichiers de l'épisode (pas `vo/`, `segs/`, `out/`, `*.wav` : voir `.gitignore`) et pousser :
    `git -c push.negotiate=true push origin bible-racontee-shorts`.
    Si `engine/characters.py` a été créé ou enrichi, le committer aussi.

---

## 2. Règles d'écriture (consignes données par Jean Lucien)

- **Public : tout public, familles** (pas « conçue pour les enfants » sur YouTube). Langue simple, imagée, phrases courtes, compréhensible par un enfant de 6 ans sans être infantile. Tutoiement possible (« Et toi… »), jamais de formule réservée aux enfants (« demande à un adulte »).
- L'épisode se comprend **sans avoir vu les précédents**.
- **Accroche** dès la première seconde : un son, une image, une question liée au passage. Pas de longue salutation, pas d'introduction identique d'un épisode à l'autre.
- **PAS d'écran titre (décidé le 24/12/2026, les vues baissaient)** : après la réplique d'accroche `n01`, on enchaîne directement sur le récit (`tl.shot('P02')`), sans `tl.shot('TITLE')` ni phrase du type « Écoute cette histoire ». Début type : `tl.shot('P01'); tl.say('n01', 0.25); tl.wait(0.35)`. Carte de fin : 4 s (`tl.shot('ENDCARD'); tl.wait(4.0)`). Ces règles remplacent l'exemple de `episodes/ep01/` et la durée de 6 s ci-dessous. Modèle à copier : `episodes/ep18/`.
- **280 à 320 mots prononcés.** Vraies pauses. Expliquer un mot difficile au moment où il sert.
- **Fidélité** : respecter le sens, l'ordre des événements et l'identité des personnages. **Citations directes = uniquement des paroles présentes dans le passage** (Louis Segond 1910). Pour simplifier une parole difficile, le narrateur la reformule. **N'inventer aucune parole de Dieu ou de Jésus, aucune motivation cachée, aucun miracle.** Psaume, prière ou enseignement : s'appuyer sur ses images, sans inventer d'intrigue.
- Événements éprouvants : montrer avec pudeur ce qui arrive et les réactions visibles, sans images graphiques.
- Fondement théologique de la chaîne : protestant réformé.
- **Avant la question finale**, un seul appel : « Pour voir la suite, abonne-toi à la chaîne Le Fil des Alliances ! » (varier légèrement la formule).
- **Terminer par une question simple** qui fait repenser au récit, suivie d'environ 3 s de musique seule, puis la carte de fin (4 s).
- Si un mot hébreu ou grec est cité dans `meta.md` ou dans un message : l'écrire dans son alphabet d'origine (pas en translittération), avec sa racine.

## 3. Style visuel (moteur `engine/core.py`)

- Dessin animé 2D, aplats peints, dégradés doux, grain de gouache, formes rondes lisibles sur téléphone, couleurs chaudes ; décors inspirés du lieu et de l'époque. Palette de base : nuit #10183A, lumière #F6C453, ciel #5FB3E6, mer #1FA2A8, sable #D9A35B, verdure #5DBB63.
- **AUCUN ZOOM, jamais** (il les trouve pénibles) : plans fixes, panoramiques lents, montées/descentes lentes, parallaxe, éléments qui bougent. Fondus de 0,6 s automatiques entre plans.
- Un nouveau plan toutes les 8 à 15 s environ (12 à 16 plans par épisode, générique et carte de fin compris).
- Zones de l'écran 1080×1920 : 0–11 % icônes YouTube (vide) ; 11–19 % frise ; 19–61 % action principale ; **62–81 % sous-titres** (dessinés par le moteur vers y = 1395 : garder ce fond calme) ; 82–100 % interface YouTube (rien d'important) ; 13 % de droite = boutons.
- **Dieu n'est jamais représenté** par un visage, une main ou une silhouette humaine : sa parole = lumière dorée sans source visible + voix ; l'Esprit = souffle lumineux (`breath()`).
- Jamais de texte dans les dessins, sauf générique et carte de fin (gérés par le moteur).
- Respect des étapes du récit : par exemple, pas de soleil avant le jour 4, pas d'animaux avant les jours 5–6.

### Style « viral » et mouvement (à partir de l'épisode 2 — demandé par Jean Lucien le 07/12/2026)

Dès l'épisode 2, chaque épisode doit être **viral et vivant** : le look « viral » s'applique d'abord aux **animaux** (épisode 2), puis aux humains (épisode 3 et suivants).
- **Animaux déjà dessinés** dans `engine/characters.py` (à réutiliser tels quels) : `draw_poisson` (4 couleurs), `draw_grand_poisson` (« les grands poissons », paisible, jamais un monstre), `draw_oiseau` (4 couleurs, en vol ou posé) ; depuis l'épisode 3 : `draw_mouton`, `draw_lion` (lionne : `mane=False`), `draw_lezard`, `draw_lapin`. Grands yeux brillants, clignements, sourcils, joues rosées, nage et battements d'ailes permanents.
- **Rien n'est jamais figé** : dans chaque plan, au moins un élément bouge en continu (personnage qui nage, vole, respire, cligne ; eau, nuages, bulles, feuilles), et **un petit événement visuel toutes les 3 à 4 s** (un personnage entre dans le cadre, une réaction de surprise ou de joie, un saut, un jet d'eau…) synchronisé avec la narration et un bruitage discret. Toujours **sans zoom**.
- Dès qu'il y a des êtres vivants dans le récit, **un personnage expressif est visible dans la plupart des plans** ; leurs émotions suivent le récit.
- Le soleil, la lune et les étoiles **n'ont jamais de visage** (ce sont des luminaires créés, pas des êtres) ; les animaux ne parlent jamais (sauf le serpent de Genèse 3, avec les seules paroles du texte).

### Personnages humains (à partir de l'épisode 3)

Jean Lucien veut des personnages **au look plus « viral »** : attachants, expressifs, très lisibles en Shorts.
- Style : personnages 2D stylisés modernes, tête grande (≈ 1/3 de la hauteur), **grands yeux expressifs avec reflets**, sourcils mobiles, joues rosées, formes simples et propres, contour léger. Teintes de peau du Proche-Orient ancien (#C68A5E, #A86B45, #8D5A3B), cheveux sombres, tuniques simples aux couleurs terre (sable, ocre, olive, bleu indigo).
- Émotions nettes (joie, surprise, peur, tristesse), **clignements d'yeux**, petits gestes (main levée, tête qui penche), bouche qui bouge seulement quand le personnage dit une parole citée du texte. Plans taille et gros plans de trois-quarts, qui accrochent l'œil.
- Déjà créés : épisode 6 `draw_serpent` (rusé, jamais effrayant) ; épisode 7 habits de peau (`outfit='peau'`, dès Genèse 3.21) ; épisode 8 `draw_cain`, `draw_abel`, `draw_bebe`, `draw_baton` ; épisodes 9-10 `draw_noe`, `draw_femme_noe`, `draw_fils_noe('sem'|'cham'|'japhet')`, `draw_belle_fille(0..2)`, `draw_arche`. Émotions : 'joie', 'calme', 'surprise', 'triste', 'peur', 'colere', 'repos'.
- Déjà créés (épisode 3) : `draw_adam` (l'homme) et `draw_eve` (la femme), poses `down`, `open`, `joy`, `wave`, `wave_out`, `reach`, `hold`, `pet`, `hand`, `rest` (`blend_pose` pour passer de l'une à l'autre), paupières `lid` (sommeil, réveil).
- **Chaque personnage est dessiné par une fonction dans `engine/characters.py`** (fiche couleurs en docstring : peau, cheveux, yeux, vêtements, signes distinctifs). La créer à sa première apparition, puis **la réutiliser à l'identique** dans tous les épisodes suivants (cohérence d'un épisode à l'autre). Committer le fichier.
- **Adam et Ève : pudeur absolue.** Avant Genèse 3.21 : cheveux longs et grandes feuilles/feuillage disposés comme un vêtement, cadrages taille, jamais de nudité. Après 3.21 : tuniques de peau.
- Le fruit défendu n'est **pas une pomme** (le texte dit « fruit ») : fruit rond générique. Le serpent est un serpent rusé, pas un dragon, pas effrayant.

## 4. Frise des 7 jours (épisodes 1 à 3 seulement)

Médaillons 0..6 = jours 1..7 (`core.medallion_icon`). Dans `plan.py` :
- épisode 2 (jours 4–5) : `FRISE = {'days': [3, 4], 'already': 3, 'quiz': [3, 4], 'on_from': '<dernier plan>'}` et `tl.refrain_ids` = les deux répliques « Il y eut un soir… » ;
- épisode 3 (jours 6–7) : `FRISE = {'days': [5, 6], 'already': 5, ...}` (le 7e jour n'a pas de refrain : allumer le médaillon 6 avec une réplique choisie, en l'ajoutant à `refrain_ids` seulement si c'est un « Il y eut un soir… » ; sinon utiliser `tl.quiz`).
  (Fait à l'épisode 3 : `tl.extra_dings = [tl.end('n22') - 0.35]` dans `plan.py` allume le médaillon du 7e jour sans refrain ni étalonnage du soir.)
- Après l'épisode 3 : `FRISE = None`.

## 5. Son

- Voix (`engine/tts.py`) : narrateur = voix féminine douce (fr_FR-siwis-medium) ; **Voix de Dieu** (ids `g..`) = voix masculine grave avec réverbération (fr_FR-tom-medium), sous-titres dorés. Serpent de Genèse 3 (voix `S`, ids `s..`) : voix grave et feutrée, sous-titres vert clair. Les autres paroles humaines citées sont lues par le narrateur (bouche du personnage animée avec `talk`). Une réplique ne doit contenir que des mots prononçables : pas de guillemets dans le texte dit (les mettre dans `SUB`).
- Musique de synthèse douce (harpe, nappes, cloches) ; jingle au générique et à la carte de fin ; accord chaud sur « Dieu vit que cela était bon » ; bruitages discrets liés à l'image. La musique baisse automatiquement sous la voix. Loudness finale −15 LUFS.

## 6. Métadonnées YouTube (`meta.md`, et dans le message de livraison)

- Titre court et fidèle (≤ 60 caractères).
- Description de deux phrases, avec la référence biblique (Louis Segond 1910).
- Trois hashtags pertinents (ex. #Bible #Genèse #Création).
- Réglage : **« Non, elle n'est pas conçue pour les enfants »**.
- Vidéo associée (Shorts → « Vidéo associée ») quand le récit correspond à un long épisode de la chaîne : Caïn et Abel (ép. 1), Noé (ép. 2), Abraham (ép. 3), Isaac (ép. 4), Jacob (ép. 5), Joseph (ép. 6), Moïse (ép. 7 à 10).

### vidIQ (demandé par Jean Lucien le 07/12/2026 : « viral avec vidIQ »)

Son compte vidIQ (connecteur vidIQ, outils `mcp__vidIQ__*` via ToolSearch) a **150 crédits par mois** (renouvelés le 4 de chaque mois ; un lot de 7 titres = 35 crédits). Une seule utilisation par épisode, pour le titre :
1. `vidiq_balance` (gratuit). S'il reste moins de 5 crédits : sauter l'étape et le signaler en une ligne dans le message de livraison.
2. Une fois `lines.py` écrit : **un seul appel** `vidiq_generate_titles` (5 crédits) avec `type: "short"`, `language: "fr"`, `regionCode: "FR"`, `numTitles: 5`, `title` = titre de travail, `description` = résumé du passage en deux phrases, `previousTitles` = titres des épisodes précédents (journal). Ne jamais relancer, même si les titres déçoivent.
3. Garder le titre au **meilleur score qui reste fidèle au texte** (≤ 60 caractères, rien d'inventé, pas de promesse trompeuse) ; sinon garder le titre de travail. L'écrire dans `meta.md` (avec son score) et dans le message de livraison.
4. **Jamais** de génération vidéo, de miniature ou d'image vidIQ (48 à 640 crédits par clip de 8 s : un épisode coûterait plus de 1 000 crédits), ni de publication par vidIQ, sauf demande expresse de sa part.

## 7. Plan des épisodes

| N | Passage | Titre court |
|---|---|---|
| 1 | Genèse 1.1-13 | Que la lumière soit ! |
| 2 | Genèse 1.14-23 | Des lumières dans le ciel |
| 3 | Genèse 1.24 – 2.3 | À l'image de Dieu |
| 4 | Genèse 2.4-17 | Le jardin d'Éden |
| 5 | Genèse 2.18-25 | Une aide semblable à lui |
| 6 | Genèse 3.1-7 | Le serpent et le fruit |
| 7 | Genèse 3.8-24 | Où es-tu ? |
| 8 | Genèse 4.1-16 | Caïn et Abel |
| 9 | Genèse 6.5-22 | Noé construit l'arche |
| 10 | Genèse 7.1-24 | Le déluge |
| 11 | Genèse 8.1-22 | La colombe et la terre sèche |
| 12 | Genèse 9.8-17 | L'arc-en-ciel de l'alliance |
| 13 | Genèse 11.1-9 | La tour de Babel |
| 14 | Genèse 12.1-9 | Abram, pars ! |
| 15 | Genèse 15.1-6 | Regarde les étoiles |
| 16 | Genèse 18.1-15 | Trois visiteurs |
| 17 | Genèse 21.1-7 | Isaac, le rire |
| 18 | Genèse 22.1-19 | Dieu pourvoira |
| 19 | Genèse 24.1-27 | Rebecca au puits |
| 20 | Genèse 25.19-34 | Ésaü et Jacob |
| 21 | Genèse 27.1-29 | La bénédiction |
| 22 | Genèse 28.10-22 | L'échelle de Jacob |
| 23 | Genèse 32.22-32 | Jacob lutte |
| 24 | Genèse 37.1-11 | Les rêves de Joseph |
| 25 | Genèse 37.12-36 | Joseph vendu |
| 26 | Genèse 40.1-23 | Les rêves en prison |
| 27 | Genèse 41.1-36 | Les rêves de Pharaon |
| 28 | Genèse 41.37-57 | Joseph gouverneur |
| 29 | Genèse 42.1-28 | Les frères en Égypte |
| 30 | Genèse 45.1-15 | Je suis Joseph |

Après la ligne 30 : continuer dans l'ordre du récit biblique (Genèse 46–50, puis Exode, Josué, Juges, Ruth, 1–2 Samuel, 1–2 Rois, Jonas, Daniel, Esther, puis les Évangiles et les Actes), un récit de 10 à 25 versets par épisode, coupé à un endroit naturel ; ajouter chaque nouvelle ligne à ce tableau dans le commit.

### Leçon de l'épisode 3 (9 déc. 2026)
La version faite ailleurs (ChatGPT), au titre « Bible racontée Épisode 3 | … 🌍 » sans mots-clés ni hashtags et au style différent, a fait 4 vues en 24 h contre 208 et 218 pour les épisodes 1 et 2 publiés à la même heure. Garder le même style visuel, une accroche dès la 1re seconde et des titres à mots-clés + `#Bible #Genèse`.

## 8. Message de livraison (malgache)

```
<date de publication> — La Bible racontée – Épisode N (Référence).
Avoahy amin'ny 7 ora alina ao amin'ny Le Fil des Alliances.

Titre : …
Description : …
Hashtags : …
Paramètre : « Non, elle n'est pas conçue pour les enfants ».
Vidéo associée : … (raha misy)
```
Ajouter une ligne seulement si un point mérite son attention (mot à vérifier à l'écoute, choix de fidélité).
