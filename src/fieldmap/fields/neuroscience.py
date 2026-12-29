"""Neuroscience: ten general neuroscience journals. Its check names topics
of the Society for Neuroscience's 2026 abstract themes: five themes named,
and eight topics from the others held out."""

from fieldmap.fields import Field

FIELD = Field(
    slug="neuroscience",
    name="neuroscience",
    journals={
        "S5555990": "Journal of Neuroscience",
        "S45757444": "Neuron",
        "S2298632": "Nature Neuroscience",
        "S117898428": "Cerebral Cortex",
        "S103225281": "NeuroImage",
        "S142952003": "Journal of Neurophysiology",
        "S171130801": "European Journal of Neuroscience",
        "S118357697": "Brain",
        "S4210172947": "eNeuro",
        "S123144817": "Journal of Cognitive Neuroscience",
    },
    years=(2015, 2025),
    clusters=40,
    named={
        "Development": ("neurogenesis", "developmental", "development"),
        "Neural Excitability, Synapses, and Glia": (
            "synaptic",
            "synapses",
            "plasticity",
            "glial",
        ),
        "Neural Aging and Degeneration": (
            "alzheimer",
            "parkinson",
            "neurodegeneration",
            "dementia",
        ),
        "Sensory Systems": ("visual", "auditory", "somatosensory"),
        "Motor Systems": (
            "motor",
            "cerebellum",
            "cerebellar",
            "basal ganglia",
        ),
    },
    held_out={
        "Somatosensation – Pain and Itch": ("pain", "itch", "nociceptive"),
        "Biological Rhythms and Sleep": ("sleep", "circadian"),
        "Reward and Appetitive Learning and Memory": ("reward", "dopamine"),
        "Fear and Aversive Learning and Memory": ("fear", "aversive"),
        "Long-Term Memory": ("memory", "hippocampus", "hippocampal"),
        "Attention": ("attention", "attentional"),
        "Epilepsy": ("epilepsy", "seizure", "seizures"),
        "Language": ("language", "speech"),
    },
    held_out_needed=6,
)
