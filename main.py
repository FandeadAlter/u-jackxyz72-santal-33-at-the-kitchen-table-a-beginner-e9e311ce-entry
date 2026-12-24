import os
import re

ENTRY = """Santal 33 at the Kitchen Table (100 g, ~18% EDP)
Inspired by its notes, not a clone; need a 0.1 g scale, amber bottle, gloves.
82.0 g perfumer's alcohol
6.5 g sandalwood accord/oil
3.0 g cedarwood oil
2.5 g ambrox accord (pre-dissolved)
2.0 g papyrus accord
1.2 g iris accord
1.0 g violet accord
1.0 g cardamom oil
0.8 g leather accord
Total: 100.0 g
1) Half the alcohol in the bottle. Add ambrox, leather, sandalwood, cedar, papyrus; swirl 1 minute. Add iris, violet, cardamom; swirl. Top up with alcohol, cap, shake 30 seconds.
2) Macerate 4 weeks in a dark cupboard: shake daily in week 1, then weekly. Sniff a strip at weeks 2 and 4; if cloudy, chill overnight and coffee-filter. Rest 48 hours before wearing.
Expect cardamom spark, violet-iris powder, dry sandalwood-cedar-papyrus over warm leather-ambrox.
Safety: flammable, external use only. Patch-test a drop inside the elbow, wait 24 hours; do not use if red, itchy or burning, or on broken skin/face. Check IFRA/allergen limits."""


def check():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    grams = [
        float(m.group(1))
        for line in ENTRY.splitlines()
        if (m := re.match(r"^(\d+\.\d) g ", line)) and not line.startswith("Total")
    ]
    assert abs(sum(grams) - 100.0) < 1e-9, (grams, sum(grams))
    for note in ("sandalwood", "cardamom", "iris", "violet",
                 "ambrox", "leather", "papyrus", "cedar"):
        assert note in ENTRY.lower(), note
    assert "Patch-test" in ENTRY and "24 hours" in ENTRY
    return len(ENTRY), sum(grams)


def main():
    check()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
