"""Physiology: twelve journals of animal and human physiology. Its check
names the systems the American Physiological Society's American Journal
of Physiology is divided into, and held out, topics of its Journal of
Applied Physiology and its cell and integrative sections."""

from fieldmap.fields import Field

FIELD = Field(
    slug="physiology",
    name="physiology",
    journals={
        "S2090548": "The Journal of Physiology",
        "S87338489": (
            "American Journal of Physiology-Heart and Circulatory Physiology"
        ),
        "S140889577": "Journal of Applied Physiology",
        "S65894173": "Experimental Physiology",
        "S204890612": "Acta Physiologica",
        "S200780590": "American Journal of Physiology-Renal Physiology",
        "S196637695": (
            "American Journal of Physiology-Endocrinology and Metabolism"
        ),
        "S47245711": (
            "American Journal of Physiology-Lung Cellular and Molecular "
            "Physiology"
        ),
        "S59702976": (
            "American Journal of Physiology-Regulatory, Integrative and "
            "Comparative Physiology"
        ),
        "S62704344": "American Journal of Physiology-Cell Physiology",
        "S34136372": (
            "American Journal of Physiology-Gastrointestinal and Liver "
            "Physiology"
        ),
        "S203465302": "Pflügers Archiv - European Journal of Physiology",
    },
    years=(2015, 2025),
    clusters=40,
    named={
        "heart and circulation": ("cardiac", "heart", "vascular", "arterial"),
        "renal": ("kidney", "renal"),
        "lung": ("lung", "pulmonary", "airway"),
        "endocrinology and metabolism": ("insulin", "glucose", "adipose"),
        "gastrointestinal and liver": ("intestinal", "liver", "gut", "colon"),
    },
    held_out={
        "exercise": ("exercise", "training"),
        "hypoxia and altitude": ("hypoxia", "altitude", "hypoxic"),
        "skeletal muscle": ("skeletal muscle", "muscle"),
        "autonomic regulation": ("sympathetic", "autonomic", "baroreflex"),
        "mitochondria": ("mitochondrial", "mitochondria"),
        "pregnancy": ("pregnancy", "placenta", "placental"),
    },
    held_out_needed=4,
)
