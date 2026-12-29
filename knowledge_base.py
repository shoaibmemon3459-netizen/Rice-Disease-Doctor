"""Rice disease and pest knowledge base for the Paddy Doctor classes.

Covers the 10 classes of the Kaggle competition and the 13 classes of the
full Paddy Doctor release (14 distinct labels in total).

No pesticide doses are given on purpose: approved products and rates differ
between countries. Confirm any chemical control with a local extension officer.

"IRRI" links under keyserver.lucidcentral.org are copies of IRRI Rice
Knowledge Bank fact sheets.
"""

_IRRI = "https://keyserver.lucidcentral.org/key-server/data/0e090d01-0209-460e-810c-0d060708030c/media/Html/"
_TNAU = "https://agritech.tnau.ac.in/crop_protection/rice/"
_PHILRICE = "https://dbmp.philrice.gov.ph/CPD/Stemborer/"

_STEM_BORER_SOURCES = [
    _IRRI + "Stem_borer.htm",
    _PHILRICE + "Stemborers.html",
]

_STEM_BORER_SIGNS = (
    "Stem borer caterpillars feed inside the tillers. In the vegetative stage "
    "the central shoot dries up ('dead heart'). At the reproductive stage the "
    "panicle turns white with empty grains ('whitehead'). Affected shoots pull "
    "out easily and may show tiny holes and insect droppings."
)

_STEM_BORER_MANAGEMENT = [
    "Plant at the recommended time, together with neighbouring farms.",
    "Use resistant varieties and change varieties every two to four seasons.",
    "Apply fertilizer properly; high nitrogen favours stem borers.",
    "Protect natural enemies and avoid insecticide in the first 40 days after planting.",
    "Do not spray once whiteheads have appeared; it is too late for that damage.",
    "After harvest, cut low, remove stubble and volunteer rice, then plough and flood.",
]


def _stem_borer(intro):
    return {
        "description": f"{intro} {_STEM_BORER_SIGNS}",
        "management": _STEM_BORER_MANAGEMENT,
        "sources": _STEM_BORER_SOURCES,
    }


disease_info = {
    "normal": {
        "description": (
            "No disease or pest damage from the trained classes was detected. "
            "This does not rule out other problems, such as nutrient deficiency "
            "or diseases the model was not trained on."
        ),
        "management": [
            "Keep checking the crop regularly.",
            "Monitor soil nutrients and apply only the fertilizer required.",
        ],
        "sources": [_IRRI + "Brown_spot.htm"],
    },

    "bacterial_leaf_blight": {
        "description": (
            "Bacterial disease (Xanthomonas oryzae pv. oryzae). Water-soaked to "
            "yellowish stripes start on the blade or leaf tip and widen with wavy "
            "margins; leaves may wilt and roll. Seedling wilt is called 'kresek'. "
            "Milky bacterial ooze may be seen on young lesions in the early morning."
        ),
        "management": [
            "Grow resistant varieties (the most effective measure).",
            "Remove weed hosts, infected straw, ratoons and volunteer seedlings; plough under stubble.",
            "Keep good drainage, and keep nursery water shallow.",
            "Avoid excess nitrogen and use proper plant spacing.",
            "Do not rely on copper, antibiotics or other chemicals; they have not proven highly effective.",
        ],
        "sources": [
            "https://dbmp.philrice.gov.ph/CPD/Stemborer/PDF%20files/Bacterial%20Leaf%20Blight%20fact%20sheet.pdf",
            _IRRI + "Bacterial_blight.htm",
        ],
    },

    "bacterial_leaf_streak": {
        "description": (
            "Bacterial disease (Xanthomonas oryzae pv. oryzicola) favoured by heat "
            "and humidity. Narrow water-soaked streaks between the leaf veins turn "
            "light brown to yellowish grey and look translucent against light. "
            "Mature plants usually recover with little yield loss."
        ),
        "management": [
            "Plant resistant varieties.",
            "Treat seed with hot water.",
            "If infection is severe at heading, ask a local expert about a copper-based spray.",
        ],
        "sources": [_IRRI + "Leaf_streak.htm"],
    },

    "bacterial_panicle_blight": {
        "description": (
            "Bacterial disease (mainly Burkholderia glumae), mostly seed-borne and "
            "favoured by hot nights and long dew periods. Grains turn white to light "
            "grey with a dark-brown margin, later straw-coloured, while panicle "
            "branches stay green at first. Badly affected panicles stay upright "
            "because the grains are empty."
        ),
        "management": [
            "Choose partially resistant varieties where available.",
            "Plant early so that heading avoids the hottest period.",
            "Avoid high nitrogen rates and excessive seeding rates.",
            "Do not expect sprays to cure it; copper products were not effective in field tests in Arkansas, USA.",
        ],
        "sources": ["https://www.uaex.uada.edu/publications/pdf/FSA-7580.pdf"],
    },

    "blast": {
        "description": (
            "Fungal disease (Magnaporthe oryzae). Leaf spots start white to "
            "grey-green with dark borders, then become spindle or diamond shaped "
            "with grey centres and reddish-brown edges. It can also attack the "
            "collar, nodes, neck and panicle."
        ),
        "management": [
            "Plant resistant varieties (the primary control).",
            "Sow early, when possible, after the rainy season begins.",
            "Split nitrogen into two or more applications and avoid excess fertilizer.",
            "Keep the field flooded as often as possible.",
        ],
        "sources": [_IRRI + "Blast_(Leaf_and_Collar).htm"],
    },

    "brown_spot": {
        "description": (
            "Fungal disease (Bipolaris oryzae). Round to oval brown spots, often "
            "with a grey centre and reddish margin, can kill whole leaves and "
            "discolour grain. It is seed-borne and linked to poor soil fertility."
        ),
        "management": [
            "Improve soil fertility first: test soil nutrients and apply what is required.",
            "On silicon-deficient soil, apply calcium silicate slag before planting.",
            "Use clean seed; ask a local expert about fungicide seed treatment.",
            "Remove weeds, volunteer rice and infected crop debris.",
        ],
        "sources": [_IRRI + "Brown_spot.htm"],
    },

    "downy_mildew": {
        "description": (
            "Caused by Sclerophthora macrospora; usually a minor disease of rice, "
            "favoured by cool, humid weather. Leaves show white to yellow spots and "
            "may twist. Panicles may fail to emerge fully, stay green and form no grain."
        ),
        "management": [
            "Special treatment is usually not needed; keep monitoring.",
            "Rotate with non-grass crops and till to destroy plant debris.",
            "Avoid bringing in infected plant material or contaminated water.",
            "Avoid late planting and use proper nitrogen rates.",
        ],
        "sources": [
            "https://www.dpi.nsw.gov.au/__data/assets/pdf_file/0003/504525/Rice-field-guide-pests-diseases-weeds-southern-nsw.pdf",
            "https://ipmdata.ipmcenters.org/source_report.cfm?template=pest&pesttypeid=2&sourceid=2478&sectionid=7&view=yes",
        ],
    },

    "tungro": {
        "description": (
            "Viral disease caused by two viruses spread by leafhoppers, mainly the "
            "green leafhopper. Leaves turn yellow to orange-yellow, plants are "
            "stunted with fewer tillers, and grains are empty or partly filled. "
            "An infected plant cannot be cured."
        ),
        "management": [
            "Grow tungro-resistant or leafhopper-resistant varieties.",
            "Plant at the same time as neighbouring farms, avoiding leafhopper peaks.",
            "Plough infected stubble immediately after harvest.",
            "Do not rely on insecticides; they often fail to stop the spread.",
        ],
        "sources": [_IRRI + "Tungro.htm", _IRRI + "Green_leafhopper.htm"],
    },

    "hispa": {
        "description": (
            "Insect pest (rice hispa beetle, Dicladispa armigera). Adults scrape the "
            "leaf, leaving white parallel streaks; grubs tunnel inside and make "
            "blisters near leaf tips. Badly damaged leaves turn whitish and wither."
        ),
        "management": [
            "Avoid over-fertilizing; in severe outbreaks, nitrogen top-dressing may be skipped.",
            "Collect adults repeatedly with a sweep net and destroy them.",
            "Remove grassy weeds in and around the field.",
            "Protect natural enemies such as small wasps and reduviid bugs.",
        ],
        "sources": [
            _TNAU + "crop_prot_crop_insectpest%20_cereals_paddy_m9.html",
            _IRRI + "Hispa.htm",
        ],
    },

    "dead_heart": {
        "description": (
            "This is a damage symptom, not a separate disease. " + _STEM_BORER_SIGNS
            + " Check by pulling the tiller: seedlings wilted by bacterial blight "
            "(kresek) do not pull out easily."
        ),
        "management": _STEM_BORER_MANAGEMENT,
        "sources": _STEM_BORER_SOURCES + [_IRRI + "Bacterial_blight.htm"],
    },

    "leaf_roller": {
        "description": (
            "Insect pest (rice leaf folder / leaf roller, mainly Cnaphalocrocis "
            "medinalis). Caterpillars fold the leaf lengthwise and feed inside, "
            "leaving white or transparent streaks. Heavy attack makes the field "
            "look scorched."
        ),
        "management": [
            "Avoid excess nitrogen and very dense planting.",
            "Keep bunds clean and remove grassy weeds.",
            "Protect spiders, frogs, dragonflies and parasitic wasps.",
            "Trichogramma chilonis egg parasitoids can be released for biological control.",
            "Consider insecticide only past about 10% leaf damage (vegetative) or 5% flag leaf damage (flowering).",
        ],
        "sources": [
            _TNAU + "crop_prot_crop_insectpest%20_cereals_paddy_m5.html",
            "https://doi.org/10.1079/pwkb.20147800010",
        ],
    },

    "yellow_stem_borer": _stem_borer(
        "Insect pest: yellow stem borer (Scirpophaga incertulas)."
    ),

    "white_stem_borer": _stem_borer(
        "Insect pest: white stem borer (IRRI lists it as Scirpophaga innotata)."
    ),

    "black_stem_borer": _stem_borer(
        "Insect pest labelled 'black stem borer' in Paddy Doctor. The dataset paper "
        "gives no scientific name, so this is general stem borer guidance; have an "
        "expert identify the insect."
    ),
}

# Alternative spelling used by some label files
disease_info["healthy"] = disease_info["normal"]


if __name__ == "__main__":
    # Run "python knowledge_base.py" to check it against your model's classes
    import json
    from pathlib import Path

    names = json.loads((Path(__file__).parent / "class_names.json").read_text())
    missing = [n for n in names if n.lower() not in disease_info]
    print("Missing classes:", missing or "none")
