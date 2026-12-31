"""Economics: twelve general and field journals. Its check names five of
the American Economic Association's JEL classification letters
(https://www.aeaweb.org/econlit/jelCodes.php?view=jel), and holds out six
others."""

from fieldmap.fields import Field

FIELD = Field(
    slug="economics",
    name="economics",
    journals={
        "S23254222": "American Economic Review",
        "S203860005": "The Quarterly Journal of Economics",
        "S95323914": "Journal of Political Economy",
        "S95464858": "Econometrica",
        "S88935262": "The Review of Economic Studies",
        "S101209419": "Journal of Development Economics",
        "S199447588": "Journal of Public Economics",
        "S8557221": "Journal of Labor Economics",
        "S6711363": "Journal of Monetary Economics",
        "S198098467": "Journal of International Economics",
        "S166621295": "Journal of Health Economics",
        "S200872515": "Journal of Environmental Economics and Management",
    },
    years=(2015, 2025),
    clusters=40,
    named={
        "J labor": ("labor", "wage", "wages", "employment"),
        "E macroeconomics and monetary": ("monetary", "inflation"),
        "F international": ("trade", "exchange rate", "tariffs", "exports"),
        "G financial": ("asset", "stock", "bank", "banks", "credit"),
        "O development and growth": ("growth", "innovation", "developing"),
    },
    held_out={
        "I health and education": ("health", "education", "schools"),
        "H public": ("tax", "taxes", "taxation"),
        "L industrial organization": (
            "competition",
            "mergers",
            "market power",
        ),
        "Q environmental": ("environmental", "climate", "pollution", "energy"),
        "R urban and housing": ("housing", "urban", "cities"),
        "N economic history": ("historical", "history"),
    },
    held_out_needed=4,
)
