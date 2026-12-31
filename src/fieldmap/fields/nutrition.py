"""Nutrition: ten journals of human nutrition. Its check names five of the
American Society for Nutrition's Research Interest Sections
(https://nutrition.org/research-interest-sections/), and holds out six
others."""

from fieldmap.fields import Field

FIELD = Field(
    slug="nutrition",
    name="nutrition",
    journals={
        "S71285955": "American Journal of Clinical Nutrition",
        "S88153332": "Journal of Nutrition",
        "S4218381": "British Journal of Nutrition",
        "S110785341": "Nutrients",
        "S102860386": "Clinical Nutrition",
        "S4210183135": "European Journal of Nutrition",
        "S115427279": "Public Health Nutrition",
        "S548917": "The Journal of Nutritional Biochemistry",
        "S27638457": "Molecular Nutrition & Food Research",
        "S2491932416": "Advances in Nutrition",
    },
    years=(2015, 2025),
    clusters=40,
    named={
        "obesity": ("obesity", "adiposity", "bmi"),
        "energy and macronutrient metabolism": (
            "protein",
            "fat",
            "carbohydrate",
            "energy",
        ),
        "maternal, perinatal and pediatric": (
            "infant",
            "infants",
            "pregnancy",
            "maternal",
            "children",
        ),
        "vitamins and minerals": ("vitamin", "iron", "zinc", "calcium"),
        "nutritional epidemiology": ("cohort", "dietary patterns"),
    },
    held_out={
        "aging and chronic disease": ("older adults", "aging", "sarcopenia"),
        "diet and cancer": ("cancer",),
        "nutritional microbiology": ("microbiota", "gut"),
        "immunology and inflammation": ("inflammation", "inflammatory"),
        "sports nutrition": ("exercise", "athletes"),
        "dietary bioactive components": (
            "polyphenols",
            "flavonoids",
            "carotenoids",
        ),
    },
    held_out_needed=4,
)
