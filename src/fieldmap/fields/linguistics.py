"""Linguistics: twelve journals of theoretical, experimental and social
linguistics. Its check names the subfields by structure studied in
Wikipedia's Outline of linguistics
(https://en.wikipedia.org/wiki/Outline_of_linguistics), and holds out six of
its subfields by nonlinguistic factors studied."""

from fieldmap.fields import Field

FIELD = Field(
    slug="linguistics",
    name="linguistics",
    journals={
        "S176347361": "Language",
        "S8506441": "Linguistic Inquiry",
        "S36887808": "Natural Language & Linguistic Theory",
        "S61363356": "Journal of Linguistics",
        "S105737376": "Lingua",
        "S53787413": "Journal of Memory and Language",
        "S42504509": "Journal of Phonetics",
        "S23261261": "Phonology",
        "S81528758": "Journal of Sociolinguistics",
        "S121997567": "Language Variation and Change",
        "S186034587": "Journal of Pragmatics",
        "S31497010": "Journal of Child Language",
    },
    years=(2015, 2025),
    clusters=40,
    named={
        "phonetics and phonology": (
            "phonetic",
            "phonological",
            "vowel",
            "vowels",
            "stress",
        ),
        "morphology": ("morphology", "morphological", "affix"),
        "syntax": ("syntax", "syntactic", "clause", "clauses"),
        "semantics": ("semantics", "semantic", "meaning"),
        "pragmatics": ("pragmatic", "pragmatics", "discourse", "politeness"),
    },
    held_out={
        "sociolinguistics": ("sociolinguistic", "variation", "dialect"),
        "psycholinguistics": ("processing", "reading", "priming"),
        "developmental": ("acquisition", "child", "children"),
        "historical": ("historical", "diachronic"),
        "computational": ("computational", "model", "models"),
        "neurolinguistics": ("brain", "erp", "n400"),
    },
    held_out_needed=4,
)
