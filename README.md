# fieldmap

A map of a research field's subfields, with your reading list laid over it
so the gaps show up. For each subfield it says what to read first, who
works there, which subfields are nearest and which journals publish it.
The same map can show a topic in any field, its works grouped by the
papers they cite, with a reading path, or the books on a subject, such as
science fiction, grouped by the subjects they share.

Live at [iguigova.github.io/fieldmap](https://iguigova.github.io/fieldmap/),
with a map of each of these fields:

- **[Biostatistics →](https://iguigova.github.io/fieldmap/)**
- **[Ecology →](https://iguigova.github.io/fieldmap/?map=ecology)**
- **[Epidemiology →](https://iguigova.github.io/fieldmap/?map=epidemiology)**
- **[Physiology →](https://iguigova.github.io/fieldmap/?map=physiology)**
- **[Psychology methods →](https://iguigova.github.io/fieldmap/?map=psychology-methods)**
- **[Theology →](https://iguigova.github.io/fieldmap/?map=theology)**

and of the books on these subjects:

- **[Science fiction →](https://iguigova.github.io/fieldmap/?books=science_fiction)**
- **[Picture books →](https://iguigova.github.io/fieldmap/?books=picture_books)**

![A walk through Fieldmap's biostatistics map. The page shows a map of 40
grey circles, one per subfield, and links to the other fields under its
title. Clicking "Try a sample reading list" fills eight circles with a
count of the reader's papers and turns the other 32 into hollow dashed
circles. Below the map, the 32 gaps are listed; opening one shows the
reviews to start with. Nine circle names are in italics, the soft
subfields. Typing "missing data imputation" into the topic box gives a
reading path from 200 papers OpenAlex found: five reviews to start with,
then the older works they build on, in reading order. Below it, a small
map shows the topic's six groups, named information, generative,
imputation techniques, traffic, feature and electrical. Last, the theme
switch turns the page dark.](docs/demo.gif)

## Use it

1. Export a reference library as a BibTeX file. In Zotero: right-click
   *My Library* or a collection, choose *Export Library…* or *Export
   Collection…*, and pick BibTeX.
2. Open the field's map, linked above, and choose *Load a BibTeX file*.
3. Read the map:
   - **Filled circle with a number:** a subfield the library covers; the
     number is how many of its papers sit there.
   - **Hollow, dashed circle:** a gap, a subfield the library has no
     papers in.
   - **Italic name:** a soft subfield, one the clustering found again in
     at most two of four reruns. Its edges depend on chance more than on
     the papers. Each subfield's card says how many reruns found it.
   - **Line:** joins a subfield to one of the three it cites and is cited
     by most. Point at or tab to a circle to light up its three.
4. Open a gap in the *Gaps* list below the map. *Reviews to start with*
   lists the five most-cited reviews from the map's journals placed in
   that subfield, then asks OpenAlex for up to five more from any
   journal. *Reading
   order* lists the ten papers its own papers cite most, each after the
   ones of the ten it builds on. *Most-cited papers to start with* lists
   the five papers from it cited most often, and *New papers citing it*
   the newest papers since the map's last year that build on its work.
   *Who publishes here* lists its five most frequent authors and
   institutions from 2021 to 2025, and *Who funds it* its five most
   frequent funders. *Nearest by citation* links its three closest
   subfields.
5. Open *Where it publishes* on a subfield to see which of the map's
   journals its papers appeared in, most first. Each journal says whether
   it is fully open access, its fee, whether it is in MEDLINE and, when
   DOAJ lists it, its licences and whether it waives the fee. Each fact
   links to its source, and the heading gives the day they were fetched.

*Try it with a sample reader* shows the same thing without a library: it
lays on the first three papers to start with in each of the eight largest
subfields, and the line under the button says so.

The file is read in the browser. Only the DOIs of papers that aren't on the
map leave it: they are sent to [OpenAlex](https://openalex.org) to look up
what those papers cite. Opening *Reviews to start with* or *New papers
citing it* asks OpenAlex too, with the works that subfield cites, and
sends nothing from the file.

The page counts its visits with Google Analytics, which sets cookies.
It sends each page's address, which names the map: the field, the topic
typed or the subject. It sends nothing from the file.

The links under the title open the maps already chosen. The one search
box below them maps something new from the source of the map on show:
papers on a field's or a topic's map, books on a subject's. It starts
empty, and a line under it says what it searches. To search the other
source, open one of its maps first, a field or a subject under *Books*.

For a topic outside these fields, type it, or a paper's DOI, into *Or map
your own topic* on a field's or a topic's map and choose *Map it*. The page asks
OpenAlex for the works on it and draws their groups as the map, grouped
by the papers they cite, with a card per group giving its reading order
and most-cited works. *Its reading path* lists its reviews to start with,
a reading order, its most-cited papers and its new papers from the last
twelve months. The address names the topic, as in
[`?topic=missing data imputation`](https://iguigova.github.io/fieldmap/?topic=missing%20data%20imputation),
so a topic's map can be shared as a link. A topic's map takes no reading
list.

For books, pick a subject under *Books*, or type one into *Or map another
subject* on a subject's map and choose *Map it*. The page asks
[Open Library](https://openlibrary.org) for the 200 books under it with
the most editions and draws their groups as the map, grouped by the
subjects they share, with a card per group listing its most-published
books. The address names the subject, as in
[`?books=science_fiction`](https://iguigova.github.io/fieldmap/?books=science_fiction).

To lay your reading on a books map, export your books as a CSV file from
Goodreads or Open Library and choose *Load a reading log*; *Try it with a
sample reader* shows the same thing without one. Only the books marked
read count: Goodreads' *read* shelf and Open Library's *Already Read*.

- **On the map:** a book whose Open Library work, or whose title and
  author's surname, is one of the map's books, in that book's group.
- **Placed by its subjects:** any other book, in the group whose subjects
  its own share most. Open Library's export lists a book's subjects; for
  a Goodreads export, the ISBNs of books off the map are sent to Open
  Library, 50 to a request, to look them up.
- **Not placed:** a book with no subjects to go by, or none a group shares.

The file is read in the browser, and only those ISBNs leave it.

## A topic's reading path

The browser asks OpenAlex directly, from the reader's connection, so a
reading path costs nothing to host. OpenAlex gives each connection free
credits a day, and each answer states what it cost, what is left and the
daily allowance in its `X-RateLimit-Credits-Used`, `X-RateLimit-Remaining`
and `X-RateLimit-Limit` headers; the page adds them up and says under a
reading path how many it used and how many are left.

The browser keeps each answer from OpenAlex and Open Library for a day, so
reopening a map spends no credits, and a reading path drawn wholly from
kept answers states no cost. A field's own map file is read afresh each
time, so a rebuilt map shows at once. A browser that keeps nothing, such
as one opening the page from a file, asks the sources each time.

- **Works:** one page of 200 from OpenAlex's search for the topic,
  articles and reviews, in the order it ranks them; for a DOI, the paper
  and the 200 works citing it that are cited most.
- **Core works:** the five works those cite most.
- **Reading order:** the ten works they cite most, from any year, ordered
  as a subfield's reading order is. `tests/reading_cases.json` holds cases
  both the pipeline and the page must order the same way.
- **Reviews:** for a topic, the reviews its search found, in its order;
  then any other review among the works, or among the 50 most-cited
  reviews citing a core work, that cites at least two core works, those
  citing more first and then the most cited.
- **New papers:** the 50 newest works from the last twelve months citing
  a core work, keeping those that cite at least two, those citing more
  first.
- **Groups:** two works are linked by the papers they both cite, each
  paper weighted by how few of the works cite it; a paper cited by only
  one work, or by half of them or more, links none. Louvain's method
  splits the links into communities, and each of five works or more is
  a group, at most eight, largest first. A group is named by up to five
  title terms, single words or pairs, those in two or more of its
  titles first. Each term scores its count in the group times the log
  of the works over those whose title holds it, so a word in every
  title, such as the topic's own, names no group. The groups are laid
  out by classical MDS on the distances between their citation profiles, and
  each is joined to the three whose citations are most alike. A group's
  reading order is the ten works its own works cite most, ordered as
  the topic's is, at one more request per group. On 2026-11-18, the DOI
  of *Global warming and recurrent mass bleaching of corals* gave four
  groups holding 197 of its 201 works: *coral, reefs, reef*,
  *heatwaves, marine, climate*, *coral, microbiome, reef building* and
  *climate, change, earth*. *Attention Is All You Need* gave seven,
  holding all 201 of its works, among them *language, bert, text*,
  *vision, transformer, image*, *large language, chatgpt, gemini*,
  *diffusion, image, resolution* and *protein, accurate, structure*.

Citations tell which works build on a topic, not whether they are about
it. A study that uses a method cites it as a review of the method does.
On 2026-11-17, *missing data imputation* gave the three reviews its
search found, then the STROBE reporting guideline and *Missing Data
Analysis: Making It Work in the Real World*. Its new papers included a
study of refugees' housing quality that cites at least two of its core
works. A paper cited mainly as software gives the loosest path: for
*mice*, the R package for multiple imputation, *Missing Data in Clinical
Research: A Tutorial on Multiple Imputation* ranked second among five
reviews; the other four, such as a meta-analysis of semen quality, cite
the package without being about it.

## Build it

The map is built by a Python pipeline run with
[uv](https://docs.astral.sh/uv/), from [OpenAlex](https://openalex.org)
data:

```sh
uv run fieldmap fetch      # download the papers into data/raw/<slug>/
uv run fieldmap reviews    # download the reviews into data/raw/<slug>/
uv run fieldmap who        # download their authors and funders, by id
uv run fieldmap venues     # download the journals' OpenAlex and DOAJ records
uv run fieldmap build      # cluster them into data/<slug>.json
uv run fieldmap check      # check the field's subfields are found
uv run fieldmap stability  # rerun the clustering at other k and seeds
```

Each command takes `--field <slug>`, biostatistics by default. A list
request costs one of OpenAlex's free daily credits, as *A topic's
reading path* above says; downloading a field takes one request per 200
papers and one per 100 for their authors, so a field of 20,000 papers
takes about 300.

`index.html` draws the page and `fieldmap.js` holds its logic: reading
the address, reading BibTeX, placing papers, laying out the map, reading
a topic's path, grouping a subject's books and laying a reading log on
them. The page loads the site's
shared `brand.css` and `brand.js` from the folder above, so serve that
folder to run it locally and open `/fieldmap/`.

Tests: `uv run pytest` for the pipeline, at full line coverage, and
`npm test` for `fieldmap.js` and the scripts in `docs/`; `npm run
coverage` runs the same tests and fails below full line coverage of
`fieldmap.js`. Lint: `uv run ruff check src tests`.

The demo GIF: serve the folder above on any port, open it in a
Playwright page started in that folder, and run `docs/demo.playwright.js`
through that page. It records frames into `docs/frames/`, and
`docs/make_demo.sh` turns them into `docs/demo.gif`. Its walk maps one
topic, on OpenAlex's free daily credits, and then the science fiction
books.

[docs/method.md](docs/method.md) says what each map covers and every step
that builds it, with how much the subfields depend on chance.

## Edges

- A map holds only its field's journals, from 2015 to 2025. A subfield
  that publishes mostly elsewhere looks smaller than it is, and a classic
  from before 2015 is not in a reading order.
- The number of subfields, 40, is set by hand, not chosen by a fit
  statistic. About one in four comes out differently under another seed,
  and the page marks a subfield found again in at most two of four reruns
  as soft.
- Citations tell which works build on a topic, not whether they are about
  it. A study that uses a method cites it as a review of the method does.
- Theology's journals publish no works OpenAlex types as reviews, and
  OpenAlex lists references for about half its papers, so its reading
  orders are short and its nearest subfields rest on fewer citations.
- A books map groups by Open Library's subjects, not by citations or
  content. Those subjects mix themes with formats and languages, such as
  *board books* and *spanish language*, so some groups are a format.
  Some subjects are loose: on 2026-12-30, Open Library's most-published
  books under *drama* included *Pride and Prejudice* and *A Christmas
  Carol* beside *Hamlet*, so a drama map is not a map of plays.
- It maps a field; it does not follow the citations to one paper. For
  that, [Semantic Scholar](https://www.semanticscholar.org) emails each
  new paper that cites one: open the paper's page and choose *Create
  Alert*. [Google Scholar](https://scholar.google.com) has citation alerts
  too.

## Extend it

Each of these is a change to the pipeline and the page, and open to a
request:

- **More journals.** A field's venues are the journals its map is built
  from. A journal added to a field's file joins both the map and the
  venues on the next build.
- **Another field.** Each field is one file under `src/fieldmap/fields/`:
  its name, journals, years, number of groups, the subfields its check
  needs and, when one was found by hand, a note on its *Who* data. The
  check's subfields come from an outside list of the field's units or
  classes, such as its society's, written before its papers are fetched. A new
  field is a new file there and its slug in `SLUGS` in
  `src/fieldmap/fields/__init__.py`. The page loads `data/<slug>.json` for
  `?map=<slug>` in its address, biostatistics without one, and links every
  map `data/fields.json` lists. The build writes that index beside the
  maps, with the words every title is read without, which a topic's map
  reads its titles without too.
- **Another subject of books.** Any Open Library subject maps from its
  address, `?books=<subject>`; one added to the links under *Books* in
  `index.html` is offered to every visitor.
- **Licence checks.** A paper reusing a figure or table under one
  Creative Commons licence can only go to a venue whose licence is
  compatible with it. The venues' licences are already on the map; the
  check needs the licence of each reused item, which BibTeX does not
  carry.
- **Classics in the reading order.** The works a subfield cites most
  include papers from before 2015, which the map holds only as OpenAlex
  ids. Fetching their titles would let the reading order start with them,
  as a topic's reading order does.
- **Fresher facts.** Fees change every year. Rerunning `venues` and
  `build` refreshes them.

To ask for one of these, or anything else, open an issue at
[github.com/iguigova/fieldmap/issues](https://github.com/iguigova/fieldmap/issues).
A pull request is welcome too.

## Licence

MIT. See [LICENSE](LICENSE).

The data is OpenAlex's, under CC0, and the journal records DOAJ's, under
[DOAJ's terms](https://doaj.org/terms/).
