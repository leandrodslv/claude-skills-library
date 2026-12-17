# Formats pris en charge — ce qui est extrait, avec quel moteur, et les limites

Le format est identifié par le **contenu** du fichier (signature, structure interne), pas par l'extension : un `.doc` qui est en réalité du HTML, un `.docx` renommé en `.zip` ou un PDF sans extension sont reconnus (avertissement « l'extension ne correspond pas au contenu »).

Légende des moteurs : **natif** = Python standard, toujours disponible ; *(ext.)* = outil optionnel, utilisé s'il est installé et **testé pour de vrai** (`--doctor`). L'outil essaie les moteurs par priorité croissante et s'arrête au premier dont la note de qualité est ≥ 0,90.

## Tableau récapitulatif

| Famille | Extensions | Moteurs (par priorité) |
|---|---|---|
| Word | `.docx .docm .dotx` | natif · pandoc *(ext.)* · markitdown *(ext.)* |
| Word ancien | `.doc` `.wps` | LibreOffice *(ext.)* → lecteur natif « texte fidèle » |
| PowerPoint | `.pptx .pptm .ppsx .potx` | natif · markitdown *(ext.)* |
| PowerPoint ancien | `.ppt .pps` | LibreOffice *(ext.)* → lecteur natif |
| Excel | `.xlsx .xlsm` | natif (lecture en flux) · markitdown *(ext.)* |
| Excel ancien | `.xls` · `.xlsb` | LibreOffice *(ext.)* → lecteur natif BIFF8 (`.xls`) ; `.xlsb` : LibreOffice seulement |
| OpenDocument | `.odt .odp .ods .odg` | natif · LibreOffice *(ext.)* · pandoc *(ext.)* |
| RTF | `.rtf` | natif · LibreOffice *(ext.)* · pandoc *(ext.)* |
| Office XML 2003 | « Feuille de calcul XML » (`.xml`/`.xls`), « Document Word XML » (`.xml`) | natif |
| PDF | `.pdf` | pymupdf4llm *(ext.)* · docling *(ext.)* · pdftotext *(ext.)* · pdfplumber *(ext.)* · markitdown · pypdfium2 · pypdf · **lecteur natif** |
| SVG | `.svg .svgz` | natif |
| Diagrammes | `.drawio .excalidraw .vsdx`, SVG Graphviz/Mermaid/draw.io | natif → bloc `mermaid` |
| HTML | `.html .htm .xhtml` (et faux `.xls/.doc` HTML) | natif · markitdown · pandoc |
| E-books | `.epub` | natif · pandoc |
| Tableaux de données | `.csv .tsv` | natif |
| Données structurées | `.json .jsonl .yaml .xml` (RSS/Atom) | natif |
| Notebooks | `.ipynb` | natif · pandoc |
| Bases de données | `.db .sqlite .sqlite3` | natif (lecture seule) : tables, schéma, aperçu |
| Texte, Markdown, code | `.txt .md .log` et une soixantaine de langages (`.py .js .sql .sh …`) | natif |
| Balisage | `.tex .rst .org .adoc .textile …` | pandoc *(ext.)* → natif (texte brut balisé) |
| E-mails | `.eml .mbox .mhtml .msg` | natif |
| Images | `.png .jpg .gif .webp .bmp .tiff …` | natif : métadonnées + OCR *(tesseract, ext.)* + lecture visuelle |
| Archives | `.zip .tar .tgz .gz .bz2 .xz` | ouverture sûre, puis chaque membre converti |
| Audio / vidéo | `.mp3 .wav .mp4 …` | **sur demande** : `--engines whisper` (faster-whisper) |

Non convertibles (message explicite + piste) : Apple iWork sans LibreOffice (exporter en PDF/DOCX), Figma `.fig` (lecture via le MCP Figma et le lien du fichier, sinon export SVG/PDF/PNG — voir SKILL.md), Sketch, Publisher, Visio binaire `.vsd` (enregistrer en `.vsdx`), XPS, Parquet (exporter en CSV), 7z/RAR (extraire d'abord), fichiers Office chiffrés (retirer le mot de passe), binaires inconnus.

## Détail par famille

### Word (`.docx`)
**Extrait** : titres (styles, niveaux de plan, numérotation ; **déduits de la taille/graisse** quand le document n'a aucun style de titre, désactivable par `--no-infer-headings`), listes à puces/numérotées/lettrées multi-niveaux, tableaux (cellules fusionnées horizontalement et verticalement aplaties, en-têtes à deux niveaux fusionnés, tableau d'une seule cellule → citation), gras/italique/barré/code, exposants/indices (Unicode pour les exposants courts, `<sup>` sinon ; « 1er » reste en clair), liens (y compris champs `HYPERLINK`), notes de bas de page et de fin `[^1]`, **commentaires** en notes `[^c1]` avec auteur, date, texte commenté et réponses, **modifications suivies** (acceptées, ou `<ins>`/`<del>` avec `--track-changes mark`), images (texte alternatif conservé), graphiques (données en tableau), SmartArt (listes imbriquées), zones de texte (sans doublon), équations OMML → LaTeX (`$…$`, `$$…$$`), contrôles de contenu, cases à cocher, table des matières retirée (sauf `--keep-toc`), en-têtes/pieds de page (avec `--headers-footers`).
**Limites** : mise en page (colonnes, positionnement flottant) aplatie ; objets OLE incorporés (Excel, etc.) extraits en annexe mais non convertis (avertissement) ; dessins vectoriels sans texte non décrits (utiliser `--render` pour les voir) ; objets OLE incorporés non extraits.

### PowerPoint (`.pptx`)
**Extrait** : une section `## Slide N — titre` par diapositive **dans l'ordre réel du diaporama** (pas celui des fichiers), sections du diaporama en `##` (les diapositives passent alors en `###`), ordre de lecture reconstitué d'après la géométrie (titre d'abord), puces hiérarchisées, tableaux, graphiques (données), SmartArt, groupes de formes, **connecteurs → diagramme `mermaid`**, images avec texte alternatif, **notes du présentateur**, commentaires, diapositives masquées signalées (`--no-hidden` pour les ignorer). Diapositive faite d'images sans texte → marquée pour lecture visuelle.
**Schémas en formes libres** (boîtes + flèches sans connecteurs) : liens déduits de la position des formes → `mermaid`, signalé « à vérifier ». **Limites** : schémas trop libres (courbes, pas de flèches), animations, vidéos et audio incorporés non restitués — `--render` produit un PNG par diapositive pour vérifier (les diapositives masquées n'y figurent pas).

### Excel (`.xlsx`)
**Extrait** : une section `## <feuille>` par feuille, les blocs séparés par des lignes vides deviennent des tableaux distincts (un titre seul au-dessus d'un tableau reste un titre), types lisibles (dates ISO, pourcentages, booléens, nombres sans bruit flottant `0.30000000000000004` → `0.3`), cellules fusionnées répétées, liens, commentaires (classiques et fils de discussion), graphiques et zones de texte des dessins, feuilles masquées signalées. Formule sans valeur en cache (classeur jamais recalculé) → la formule est affichée et signalée ; `--formulas` ajoute toujours les formules.
**Limites** : mise en forme conditionnelle, couleurs et validations de données non restituées ; grandes feuilles **tronquées à 1000 lignes** dans le Markdown (`--table-rows`) avec un CSV complet `<feuille>.csv` dans le dossier d'assets ; TCD lus comme des cellules ordinaires (valeurs en cache).

### Anciens formats Office (`.doc .ppt .xls .xlsb .wps`)
Avec **LibreOffice** : conversion vers OOXML (un seul lancement pour tout un lot) puis convertisseurs natifs → fidélité complète. Sans lui : lecteurs natifs volontairement « texte fidèle » — `.doc` : texte complet, **tableaux avec leurs lignes et cellules vides** (fins de ligne lues dans les propriétés de paragraphe), mais titres et listes perdus ; cellules fusionnées → colonnes d'en-tête possiblement décalées (avertissement) ; `.xls` (BIFF8) : valeurs de cellules et feuilles ; `.ppt` : texte des diapositives, **tableaux reconstitués d'après la position des cases** et **notes du présentateur** (sans images ni graphiques). `--doctor` indique quelle situation s'applique.

### OpenDocument et RTF
`.odt/.odp/.ods` : mêmes fidélités que leurs équivalents OOXML (titres, listes fusionnées, tableaux, notes de bas de page, objets graphiques et formules incorporés, connecteurs). RTF : texte, gras/italique, titres (styles), listes, tableaux, liens (champs imbriqués compris), images PNG/JPEG, notes, caractères Unicode et pages de codes.

### PDF
Un marqueur `<!-- page N -->` précède chaque page (`<!-- page N (OCR 87 %) -->` pour une page lue par OCR). Le moteur choisi dépend de ce qui est installé (`--doctor`) :
- **pymupdf4llm** : Markdown structuré (titres, tableaux, colonnes, images) — le meilleur choix si le PDF compte ;
- **pdftotext (poppler)** : texte fiable, ordre de lecture correct sur plusieurs colonnes, très rapide ;
- **pdfplumber** : tableaux (à demander : `--engines pdfplumber`) ;
- **lecteur natif** (aucune installation) : objets et flux compressés, polices avec table Unicode, colonnes, **texte couché ou à l'envers (pages pivotées) remis à l'horizontale**, tableaux reconnus par le recouvrement des colonnes (nombres alignés à droite compris) ou par leurs bordures dessinées (**cellules fusionnées horizontalement et verticalement** reconstituées d'après les traits), paragraphes d'après l'espacement, titres (y compris sur plusieurs lignes) d'après la taille de police et le gras, **en-têtes, pieds de page et numéros retirés par leur position** (marge haute/basse, texte **strictement identique** sur la moitié des pages — seul un numéro de page « page 3 », « 3 / 12 » est ignoré dans la comparaison, donc « PAGE-0200 … » et « PAGE-0201 … » restent du texte ; même quand la lecture à deux colonnes les place au milieu du texte). **Chaque retrait est signalé** dans les avertissements (« en-tête/pied de page répété retiré : « Rapport annuel » (12 page(s)) »).
- **Choix entre moteurs** : à notes voisines, le texte que les autres moteurs retrouvent l'emporte (un OCR de page à l'envers est écarté). Le lecteur natif ne passe devant le moteur externe que s'il lit **le même texte dans le même ordre** (au moins 97 % des mots et 95 % des couples de mots consécutifs de part et d'autre) *et* que ses tableaux contiennent des cellules absentes de la sortie externe (cellules coupées en deux). Sinon l'externe est gardé : sur des PDF réels le natif entremêle parfois les colonnes ou retient du texte en double (voir `engines.md`).
- **Titres et formulaires** : une ligne qui se poursuit (parenthèse ouverte, préposition ou conjonction en fin, minuscule à la ligne suivante) n'est jamais un titre ; dans un formulaire, le numéro d'un champ isolé sur sa ligne est rattaché à son libellé (« 2 Business name… »).
- **Fichier tronqué ou abîmé** (pas de `startxref … %%EOF`) : annoncé comme tel — jamais « page scannée » ; les pages récupérables sont gardées, les autres marquées `PAGE ILLISIBLE`, et si rien n'est lisible : erreur claire « abîmé ou tronqué ».
Avec les moteurs « texte » (pdftotext, pdfplumber, pypdfium2, pypdf, natif) : numéros de page et en-têtes/pieds répétés retirés — jamais plus de la moitié d'une page, et « Chapitre 3 » n'est pas pris pour un en-tête. Pages sans texte → **OCR** (tesseract, 200 dpi) sinon lecture visuelle (PNG de la page fourni quand un outil de rendu existe).
**Limites** : PDF chiffrés — ouverts si le mot de passe d'ouverture est vide (cas des PDF « sécurisés » contre la copie ou l'édition : RC4 40/128, AES-128, AES-256, y compris par le lecteur natif) ; un vrai mot de passe d'ouverture est signalé, jamais contourné ; tableaux sans bordures aplatis par les moteurs texte ; formules mathématiques et manuscrits → lecture visuelle ; polices sans table Unicode (`(cid:12)`) → caractères signalés, essayer un autre moteur.

### Visio, OpenDocument Draw, bases SQLite
**Visio `.vsdx`** : une section par page ; formes étiquetées et connecteurs → `mermaid` (sens d'après les pointes de flèche), textes non reliés listés dans l'ordre de lecture ; page sans texte → lecture visuelle. **`.odg`** : même traitement que les diapositives ODP (texte des formes, connecteurs → Mermaid). **SQLite** : ouverte en lecture seule (jamais modifiée, aucun fichier journal), tables et vues avec colonnes/types/clés, nombre de lignes et aperçu (20 lignes par table, `--table-rows` pour une table unique), binaires résumés (`‹binaire 8 o›`).

### SVG et diagrammes
Un SVG est du XML : le texte est **entièrement** récupérable, dans l'ordre de lecture (positions et transformations appliquées ; texte masqué ignoré ; `foreignObject` et `switch` gérés). Détection de structure : Graphviz, draw.io (fichiers `.drawio`, compressés inclus, et SVG exportés), Excalidraw, Mermaid → nœuds et liens en `flowchart` Mermaid (groupes/clusters reconstitués). **Sortie des schémas** (`--diagrams both|mermaid|text`) : un bloc `mermaid` **et** une version Markdown pure — tableau « De | → | Vers | Étiquette », liste des groupes/couloirs, éléments sans lien — lisible partout, sans moteur Mermaid ; `text` ne garde que cette version.

**Schémas dessinés sans structure** (Inkscape, Illustrator, Figma, PowerPoint exporté, script maison) : les liens sont **déduits de la géométrie** (`svg_geometry.py`) — nœud = forme fermée portant du texte (**aspect conservé** : losange = décision, cylindre = base de données, ellipse/cercle, rectangle arrondi ; une forme **sans texte** devient un nœud si un lien la touche — sa légende est le texte libre voisin, sinon « forme sans texte n°k (cercle) » — à condition qu'au moins deux nœuds portent du texte), lien = trait ou chemin dont chaque extrémité touche un nœud, sens = marqueur `marker-start/end` (y compris posé par une classe CSS) ou petit triangle dessiné, étiquette = texte court près du trait, cadre/couloir = forme qui en contient d'autres (sous-graphe nommé). Un lien sans sens connu reste non orienté (`---`, du haut vers le bas). Garde-fous : si moins de la moitié des traits se rattachent à des nœuds, **aucun graphe n'est inventé** (texte seul + signalement « à lire visuellement ») ; un graphique en courbe n'est pas pris pour un schéma ; l'avertissement « schéma reconstitué… à vérifier » est toujours posé. Petit SVG (icône, logo) : source simplifiée ≤ 8 Ko incluse ; SVG sans texte ni structure → **lecture visuelle** avec rendu PNG (rsvg-convert, Inkscape, cairosvg, ImageMagick, Chrome ou LibreOffice — le premier disponible). Courbes matplotlib (texte en chemins) : texte relu dans les commentaires du fichier.

### HTML, EPUB
Titres, listes imbriquées, tableaux (tableaux de mise en page aplatis, cellules avec listes/retours à la ligne), code avec langage, citations, liens, images (data-URI extraites), maths KaTeX/MathJax. **Contenu principal** sélectionné et bruit retiré (menus, cookies, pieds de page) — `--html-mode full` garde tout. **SVG en ligne** : nom accessible et libellés dans l'ordre de lecture (ou diagramme `mermaid` pour un Graphviz/draw.io/Mermaid), icônes et décorations ignorées ; `<img>` SVG : libellés en texte alternatif. Encodage lu depuis `<meta charset>` — **seulement s'il décode sans erreur** (un charset annoncé mais faux, UTF-8 pour du latin-1, est ignoré au profit d'une détection par contenu). Icônes « modifier sur Wikidata » retirées ; URL d'images distantes `//hôte/…` complétées en `https://`, paramètres de suivi (`utm_*`, `fbclid`, `gclid`) supprimés des liens et des images. EPUB : chapitres dans l'ordre du *spine*, titre du livre en `#` et chapitres en `##`, images extraites.

### Données et texte
- **CSV/TSV** : séparateur et encodage devinés (UTF-8, cp1252, cp1251, CJK…), guillemets et retours à la ligne dans les cellules, tableau + **schéma des colonnes** (type, non-vides, aperçu) ; plafonné à `--table-rows`.
- **JSON/JSONL** : liste d'objets → tableau (colonnes imbriquées aplaties `a.b`) ; sinon bloc `json` borné. **YAML/XML** : bloc de code (XML : résumé de la racine, des balises et de la profondeur). **Notebooks** : cellules Markdown telles quelles, code en blocs, sorties texte et images extraites.
- **Markdown/texte/code** : recopiés (en-tête YAML d'un `.md` mis en bloc de code), langage détecté pour le code.
- Encodages : UTF-8/16/32, cp1252, cp1250, ISO-8859-2 (polonais), cp1254, cyrillique (cp1251, KOI8-R), grec, hébreu, arabe, japonais, chinois, coréen — devinés sans dépendance.

### E-mails
`.eml/.mbox/.mhtml/.msg` : objet en titre, de/à/cc/date, corps (la version HTML quand elle apporte tableau, liste, lien ou davantage de contenu, sinon le texte brut — jamais les deux), **pièces jointes extraites puis converties** : courtes (≤ 3 000 mots, sans image) elles sont **lues directement dans le mail** (`### Pièce jointe : nom`, e-mail transféré compris), les autres deviennent un fichier lié (`<nom>_attachments/`).

### Images
Dimensions, format, métadonnées (EXIF, texte PNG) ; **OCR** si tesseract est installé (`--ocr-lang fra+eng` pour forcer les langues) ; une image sans texte reconnu ou à faible confiance est marquée pour lecture visuelle. Une image n'est jamais « décrite » par le script : c'est ton travail (`vision-protocol.md`).

## Sécurité (toutes familles)
XML : entités externes et déclarations d'entités refusées. ZIP/OOXML/ODF/EPUB : plafonds de taille décompressée, de nombre de membres et de ratio (zip bombs), chemins normalisés (aucune écriture hors du dossier de sortie). Macros VBA : jamais exécutées, signalées. Aucun accès réseau : les images distantes d'un HTML restent des liens, jamais téléchargées.
