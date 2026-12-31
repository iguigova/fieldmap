# How the maps are made

What each field's map holds, and every step that builds it. The
[README](../README.md) says how to use the maps and build them.

## What the maps cover

| Field | Journals | Papers, 2015–2025 | Subfields |
|---|---|---|---|
| Biostatistics | 8 | 11,276 | 40 |
| Ecology | 10 | 19,650 | 40 |
| Epidemiology | 8 | 15,092 | 40 |
| Physiology | 12 | 23,883 | 40 |
| Psychology methods | 11 | 7,070 | 40 |
| Theology | 15 | 6,322 | 40 |

- **Papers:** every article OpenAlex lists in the field's journals from
  2015 to 2025. A subfield that publishes mostly in other journals looks
  smaller here than it is.
  - Biostatistics: Biometrics, Statistics in Medicine, Biostatistics,
    Statistical Methods in Medical Research, Biometrical Journal, BMC
    Medical Research Methodology, Statistics in Biosciences and The
    International Journal of Biostatistics.
  - Ecology: Ecology, Ecology Letters, Journal of Ecology, Journal of
    Animal Ecology, Oikos, Ecological Monographs, Global Ecology and
    Biogeography, Functional Ecology, Oecologia and Ecography.
  - Epidemiology: American Journal of Epidemiology, Epidemiology,
    International Journal of Epidemiology, European Journal of
    Epidemiology, Journal of Clinical Epidemiology, Annals of
    Epidemiology, Journal of Epidemiology & Community Health and
    Paediatric and Perinatal Epidemiology.
  - Physiology: The Journal of Physiology, Journal of Applied
    Physiology, Experimental Physiology, Acta Physiologica, Pflügers
    Archiv and the seven sections of the American Journal of Physiology:
    Heart and Circulatory; Renal; Endocrinology and Metabolism; Lung
    Cellular and Molecular; Regulatory, Integrative and Comparative;
    Cell; and Gastrointestinal and Liver.
  - Psychology methods: Psychological Methods, Psychometrika,
    Multivariate Behavioral Research, Behavior Research Methods,
    Structural Equation Modeling, British Journal of Mathematical and
    Statistical Psychology, Educational and Psychological Measurement,
    Applied Psychological Measurement, Journal of Educational
    Measurement, Journal of Educational and Behavioral Statistics and
    Advances in Methods and Practices in Psychological Science.
  - Theology: Harvard Theological Review, Modern Theology, Journal of
    Biblical Literature, Religious Studies, The Journal of Theological
    Studies, Theological Studies, Scottish Journal of Theology,
    International Journal of Systematic Theology, Journal for the Study
    of the New Testament, Vetus Testamentum, New Testament Studies, The
    Journal of Religion, Journal of the American Academy of Religion,
    Faith and Philosophy and Journal of Religious Ethics.
- **Subfields:** groups of papers that use the same words and cite the
  same work. Each is named by the five words that set it apart from the
  rest, such as *missing, imputation, mi, multiple, missingness* in
  biostatistics. Some are topics rather than methods, such as *covid*.
  Report words name a few in epidemiology, such as *mortality, cause,
  death, deaths, causes*, 525 papers. Epidemiology's
  *research, epidemiology, public, policy, science*, 547 papers, holds
  commentary on the field itself and letters.
- **Papers without an abstract:** they take no part in building the
  subfields, since a title alone groups with other titles rather than
  with its topic. An abstract longer than 500 words counts as none: no
  journal here allows one that long, and OpenAlex then holds the
  article's own text. So does one shorter than 50 words: OpenAlex then
  holds a data-availability line, a correction, an author list, an
  affiliation or a fragment of the abstract. Each is placed by the works
  it cites, then by its title, and left off the map when neither matches: 501 of 555 are
  placed in biostatistics, 2,401 of 2,898 in ecology, 4,973 of 5,268 in
  epidemiology, 2,545 of 2,910 in physiology, 1,330 of 1,371 in
  psychology methods and 1,169 of 1,295 in theology.
- **Placement:** a paper in the map's journals is matched by its DOI. Any
  other paper with a DOI is placed by the works it cites, as OpenAlex lists
  them. A paper whose citations match no subfield, or that has no DOI, is
  placed by the words in its title, and left unplaced when its title
  matches no subfield closely. On a fifth of each map's own papers, held
  back while the rest built the subfields, citations picked the paper's
  own subfield 69% of the time in biostatistics, 62% in ecology, 43% in
  epidemiology, 56% in physiology, 66% in psychology methods and 29% in
  theology, and title words 52%, 46%, 52%, 51%, 56% and 49%.
  Epidemiology's papers cite clinical work widely, and OpenAlex lists no
  references for a third of the International Journal of Epidemiology's.
  OpenAlex lists references for 3,632 of theology's 6,463 works, and
  Crossref lists none for those it lacks: their publishers deposit none.
  The line under *Load a BibTeX file* gives the counts.
- **Reviews:** the works OpenAlex types as reviews in the same journals
  and years. They take no part in building the subfields; each is placed
  by the works it cites, as an outside paper is. Biostatistics places
  524 of 545, and four of its subfields get none, such as *cure,
  mixture* and *recurrent, events*. Ecology places 544 of 548, and every
  subfield gets some. Epidemiology places 1,424 of 1,559, and every
  subfield gets some. Physiology places 3,452 of 3,981, and every
  subfield gets some. Psychology methods places 99 of 104, and 11
  subfields get none. Theology's journals publish no work OpenAlex
  types as a review, and each subfield says so.
  Some are systematic reviews of a clinical question rather than
  introductions to a method. Opening the
  list asks OpenAlex for the 50 most-cited reviews from any journal and
  year citing the subfield's five core works, the five it cites most
  tellingly, and adds the first five that place in the subfield and are
  not already listed. On 2026-11-19, psychology methods' *word, words,
  norms, semantic, language*, which has none of the map's reviews, got
  five, among them *Semantic memory: A review of methods, models, and
  current challenges* and *The ubiquity of frequency effects in first
  language acquisition*.
- **Reading order:** the ten papers a subfield's own papers cite most,
  each placed after the ones of the ten it cites, and the most cited
  first otherwise. A loop of papers citing each other starts at its most
  cited. Each says which earlier entries it builds on. A subfield's ten
  hold a median of three that build on another in epidemiology,
  biostatistics and physiology, three and a half in ecology, five in psychology methods
  and none in theology; four epidemiology subfields hold none, two in
  ecology and physiology, one in biostatistics and 23 of theology's 40. The maps start in 2015, so a classic from before
  then is not in the order.
- **New papers:** the page asks OpenAlex, when the list is opened, for
  the 50 newest works dated from the map's last year to today that cite
  any of the subfield's five core works, and shows the first five that
  place in that subfield by what they cite. On 2026-11-19, every
  subfield of biostatistics, epidemiology and psychology methods showed
  five, and 38 of ecology's 40; of the works asked for, 1,480 of 2,000
  placed back in biostatistics, 889 of 2,000 in ecology, 1,677 of 2,000
  in epidemiology and 1,405 of 1,974 in psychology methods.
  `node docs/new_papers.mjs <slug>…` asks again and prints these counts. Many apply a method rather
  than develop it, such as a cohort study of mortality after heart-valve
  replacement under biostatistics' joint-modelling subfield.
- **Who:** the authors, institutions and funders OpenAlex records on a
  subfield's papers from 2021 to 2025. Nearly all of those papers name an
  institution; 77% name a funder in biostatistics, 83% in ecology, 66% in
  epidemiology and 54% in psychology methods. OpenAlex sometimes credits a paper to
  the wrong person of the same name: of 58 recent biostatistics papers
  it credits to Yale's Fan Li, one is by Duke's Fan Li, and one by both
  credits both to Yale's. It names a funder and its parts separately: of
  581 recent biostatistics papers that name the National Cancer
  Institute, 397 also name the National Institutes of Health, and only
  those count for both.
- **Venues:** each field's journals above, and no others. OpenAlex gives
  each one's fee for the latest year it lists, whether it is fully open
  access and whether it is in MEDLINE. For a journal that is not fully
  open access, the fee is the price of making one article open. DOAJ, the
  Directory of Open Access Journals, gives a journal's licences and fee
  waiver. It lists BMC Medical Research Methodology among biostatistics'
  journals, Functional Ecology and Ecography among ecology's, Advances in
  Methods and Practices in Psychological Science among psychology
  methods', and none of epidemiology's; for the rest,
  neither is known here.

## Method

`src/fieldmap/build.py` holds every step, and its constants hold every
setting.

1. **Papers.** Every work OpenAlex types as an article in the field's
   journals and years, less those with no title and the journals' cover
   pictures. A paper's text is its title and abstract, less a LaTeX
   preamble around a formula, a publisher's copyright notice and its
   notice on supporting information. An abstract over 500 words is the
   article's own text, and one under 50 is a line about the article or
   a fragment of its abstract; either way the paper is taken as having
   none.
2. **Words.** Each paper becomes a TF-IDF vector of single words and
   two-word phrases, with sublinear term frequency. A word is a run of
   two or more letters, digits or underscores holding a letter, so a
   verse or volume number is none. English stop words are dropped, with
   German and French articles and prepositions, and words every methods
   abstract uses, such as *method*, *model* and *propose*. A term is kept when it is in at least
   5 papers and at most 40% of them. The build writes these stop words
   into `data/fields.json`, the index of maps, where the page reads them
   for a title it places and for a topic's titles.
3. **Citations.** Each paper becomes a second TF-IDF vector, whose terms
   are the works it cites. A cited work is kept when at least 2 papers
   cite it.
4. **One space.** Both vectors are scaled to unit length and laid side by
   side, so words and citations weigh the same. Truncated SVD reduces them
   to 100 dimensions, and the result is scaled to unit length again.
5. **Groups.** k-means with k = 40, best of 10 starts, seed 0. The number
   40 is set by hand in each field's file, not chosen by a fit statistic;
   *Stability* below says how much the groups depend on it.
6. **Names.** Each group's words are scored by class-based TF-IDF: how
   often a term appears in the group, weighted by how rare it is across
   groups. The name is the five top terms, skipping a term whose words
   are inside a term already picked.
7. **Layout.** The distance between two groups is the cosine distance
   between their centres; metric MDS lays those distances out in two
   dimensions.
8. **Papers to start with.** A group's five papers with the most
   citations in OpenAlex, and its five most-cited reviews. A review is
   placed in the group whose cited works it cites most, scored as the
   page scores a paper's citations, and left unplaced when it cites none
   of them. The reading order is the group's ten papers cited most by its
   own papers, ordered so each follows the ones of the ten it cites; when
   none is free of the rest, the most cited goes next.
9. **Reruns.** k-means runs four more times on the same vectors, with
   seeds 1 to 4. A group is found again in a rerun when a group there
   shares at least half of the papers in either (Jaccard ≥ 0.5). Each
   group ships the number of reruns that found it, and the page marks one
   found in at most two as soft.

10. **Who.** For each group, the five authors, institutions and funders
    named on the most of its papers from the map's last five years, by
    OpenAlex id. A paper counts once for each.
11. **Nearest.** Two groups' strength is the citations between them, both
    ways, divided by the square root of the product of their sizes, so two
    large groups are not near just for being large. Each group ships the
    three strongest, with their citation counts.
12. **Venues.** Each group ships the number of its papers in each journal.
    `src/fieldmap/venues.py` turns each journal's OpenAlex and DOAJ
    records into the facts the page shows, and the map ships them with
    the day they were fetched.
13. **Placement test.** A fifth of the papers, drawn with seed 0, is held
    back. The rest are profiled under the map's own groups, and each
    held-back paper is placed by its citations and, separately, by its
    title, as the page places a paper off the map. The map ships how many
    of each landed in the paper's own group, and the page states the
    shares.

`uv run fieldmap check` tests a map against subfields named in the
field's file: every one of five named subfields must name a group, and
most of those held back must, as many as the file says. A new field's
subfields come from an outside list of the field's units or classes,
such as its scholarly society's, written before its papers are fetched.

- **Biostatistics:** the five named in
  [the Academia.SE question](https://academia.stackexchange.com/questions/228054)
  that started this map (causal inference, research synthesis, ML
  methods, spatial statistics, missing data) are all found, and four of
  five held back (survival analysis, clinical trial design, longitudinal
  data, multiple testing, statistical genetics). No group names multiple
  testing by that phrase; the nearest is *test, tests, confidence,
  intervals, sample*.
- **Ecology:** all five named (pollination, food webs, biogeography,
  plant-soil, animal movement) and all five held back (forests, disease
  ecology, climate and phenology, seed dispersal, birds). One group
  answers for two subfields: *migration, migratory, breeding, migrants,
  birds* for animal movement and birds.
- **Epidemiology:** all five named (causal inference, cancer,
  cardiovascular, infectious disease, perinatal) and four of five held
  back (diet, air pollution, mental health, research methods, social
  inequality). Research methods is missed; the nearest group is
  *guidelines, guideline, reviews, evidence, recommendations*.
- **Physiology:** its named subfields are the systems the American
  Journal of Physiology's sections cover. All five named (heart and
  circulation, renal, lung, endocrinology and metabolism,
  gastrointestinal and liver) and all six held back (exercise, hypoxia
  and altitude, skeletal muscle, autonomic regulation, mitochondria,
  pregnancy) are found.
- **Psychology methods:** all five named (structural equation modeling,
  item response theory, missing data, meta-analysis, Bayesian methods)
  and all five held back (multilevel and longitudinal, mediation,
  measurement invariance, replication, experiment software).
- **Theology:** its subfields are program units of the American Academy
  of Religion, 2026, chosen after a first map of these journals was
  built. All five named (Philosophy of Religion, Christian Systematic
  Theology, Ethics, History of Christianity, and Sacred Texts, Theory,
  and Theological Construction) are found, and seven of eight held back
  (Augustine, Kierkegaard, Schleiermacher, the study of Islam, Buddhism,
  Jewish studies, Catholic studies, secularism). Schleiermacher is
  missed.

### Stability

`uv run fieldmap stability` reruns k-means on the same vectors at
k = 30, 40 and 50, each with seeds 0 to 4, and compares the runs as step
9 does. On each map's data, run 2026-12-29, physiology's 2026-12-30:

| Field | k | Seeds agree (mean adjusted Rand index, seed 0 against 1–4) | Groups found again under another seed | The map's 40 groups found at this k, seed 0 | Runs passing the check |
|---|---|---|---|---|---|
| Biostatistics | 30 | 0.63 | 71% | 60% | 5 of 5 |
| | 40 | 0.58 | 69% | 100% | 5 of 5 |
| | 50 | 0.66 | 76% | 80% | 5 of 5 |
| Ecology | 30 | 0.62 | 72% | 65% | 2 of 5 |
| | 40 | 0.66 | 76% | 100% | 5 of 5 |
| | 50 | 0.71 | 81% | 85% | 5 of 5 |
| Epidemiology | 30 | 0.58 | 68% | 60% | 3 of 5 |
| | 40 | 0.66 | 79% | 100% | 5 of 5 |
| | 50 | 0.68 | 78% | 82% | 5 of 5 |
| Physiology | 30 | 0.70 | 78% | 52% | 5 of 5 |
| | 40 | 0.67 | 72% | 100% | 5 of 5 |
| | 50 | 0.67 | 77% | 82% | 5 of 5 |
| Psychology methods | 30 | 0.60 | 74% | 57% | 3 of 5 |
| | 40 | 0.61 | 69% | 100% | 5 of 5 |
| | 50 | 0.69 | 75% | 88% | 5 of 5 |
| Theology | 30 | 0.59 | 60% | 52% | 5 of 5 |
| | 40 | 0.59 | 65% | 100% | 5 of 5 |
| | 50 | 0.62 | 75% | 78% | 5 of 5 |

About two in three to four in five of a map's groups come back under
another seed; the rest split or merge differently from run to run. Of
the 40 groups, the four reruns all find 17 in biostatistics, 20 in
ecology, 20 in epidemiology, 22 in physiology, 25 in psychology methods
and 15 in theology, and none find 3, 0, 2, 2, 2 and 4. Two maps' largest group is
found again in no rerun: epidemiology's *income, prevalence, social*,
with 880 papers, and theology's *book, job, wisdom*, with 531. k = 40 is
no clear optimum: seeds agree more at k = 50 on every map but
physiology, where they agree most at k = 30.

## Books on a subject

Books have no abstracts or reference lists, and OpenAlex holds articles,
so a subject's books are read from [Open Library](https://openlibrary.org)
instead, in the browser, as a topic's works are read from OpenAlex. A
subject's map, `?books=<subject>`, takes the field map's place on the
page, as a topic's map, `?topic=<text>`, does.

- **Books:** the 200 books Open Library files under the subject, those
  with the most editions first. On 2026-12-29 it filed 21,366 under
  science fiction and 16,918 under picture books.
- **Subjects:** each book's Open Library subjects, lower case, once
  each. A heading's *, fiction* and a closing qualifier such as
  *(fictitious character)* are dropped, so *bears, fiction* and *bears*
  are one. A bookshop's shelf heading counts as its last part other than
  *general*, so *fiction, science fiction, space opera* is *space opera*,
  and a heading in two reversed parts is turned round, so *dent, arthur*
  is *arthur dent*. A cataloguer's key:value tag, such as
  *award:caldecott_award*, and a reading level are left out.
- **Groups:** a book's subjects take the place of a work's citations in
  a topic's groups: each subject is weighted by how few of the books
  carry it, one that only one book carries, or half of them or more,
  links none, and Louvain's method splits the links into groups of five
  books or more, at most eight. A group is named by its most telling
  subjects, scored as a topic group's title terms are, and lists its
  five books with the most editions.
- **Your reading:** a Goodreads or Open Library export, as CSV, read in
  the browser. A book counts when it is on Goodreads' *read* shelf or
  Open Library's *Already Read*, or always when the file has neither
  column. It is on the map when its Open Library work is one of the
  map's books, or its title, up to any subtitle, is and the authors share
  a surname. A book on the map in a group counts in that group. Any
  other is placed in the group whose subjects its own share most, by the
  cosine of their subject vectors, weighted as the groups are: its
  subjects come from the map's own record of it, from Open Library's
  export, or from Open Library's search by its ISBNs, 50 to a request.
  A book that shares no weighted subject with any group is not placed.
  The sample reader has read the three books with the most editions
  in each of the larger half of the groups.

On 2026-12-29, science fiction's six groups included *english science
fiction; british and irish fiction; utopias*, opening with
*Frankenstein*, *The Time Machine* and *1984*; *space opera; john carter*,
opening with *A Princess of Mars*; and *arthur dent; ford prefect*,
opening with *The Hitchhiker's Guide to the Galaxy*. Picture books'
eight included *domestic animals; farm life* and *dogs; bedtime;
sleep*. Open Library's subjects mix themes with
formats and languages, such as *board books* and *spanish language*, so
some groups are a format rather than a theme.

The code was written with Claude, an AI assistant. Every number on the
map and in these documents comes from running it.
