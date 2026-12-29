"""Theology: fifteen journals of theology, biblical studies and religious
studies. Its check names the American Academy of Religion's program units
for 2026: five units on the disciplines these journals publish, and eight
on one tradition or thinker. The units were chosen after a first map of
these journals had been built."""

from fieldmap.fields import Field

FIELD = Field(
    slug="theology",
    name="theology",
    journals={
        "S117099692": "Harvard Theological Review",
        "S185278035": "Modern Theology",
        "S55827047": "Journal of Biblical Literature",
        "S124201077": "Religious Studies",
        "S149275985": "The Journal of Theological Studies",
        "S27349033": "Theological Studies",
        "S70443789": "Scottish Journal of Theology",
        "S126848956": "International Journal of Systematic Theology",
        "S82854390": "Journal for the Study of the New Testament",
        "S8795719": "Vetus Testamentum",
        "S111681200": "New Testament Studies",
        "S202500491": "The Journal of Religion",
        "S173718193": "Journal of the American Academy of Religion",
        "S192930876": "Faith and Philosophy",
        "S93503785": "Journal of Religious Ethics",
    },
    years=(2015, 2025),
    clusters=40,
    named={
        "Philosophy of Religion": ("theism", "atheism", "evil"),
        "Christian Systematic Theology": (
            "trinity",
            "christology",
            "doctrine",
            "dogmatics",
        ),
        "Ethics": ("ethics", "moral", "virtue"),
        "History of Christianity": (
            "christianity",
            "early christian",
            "church",
        ),
        "Sacred Texts, Theory, and Theological Construction": (
            "biblical",
            "bible",
            "scripture",
            "testament",
        ),
    },
    held_out={
        "Augustine and Augustinianisms": ("augustine", "augustinian"),
        "Kierkegaard, Religion, and Culture": ("kierkegaard",),
        "Schleiermacher": ("schleiermacher",),
        "Study of Islam": ("islam", "islamic", "muslim"),
        "Buddhism": ("buddhism", "buddhist"),
        "Jewish Studies": ("jewish", "judaism", "jews"),
        "Catholic Studies": ("catholic", "vatican"),
        "Secularism and Secularity": ("secular", "secularism"),
    },
    held_out_needed=5,
)
