"""Unit tests for part1_lib (step P1-05). Run: python scripts/part1/test_part1_lib.py

Plain asserts, standard library only, so the same file runs in TDM Studio.
Each case: a sentence, the label counts it must give, and the marker counts it
must give. Labels and markers not listed must be 0.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import part1_lib as P  # noqa: E402


def find_lists():
    for base in [HERE.parent.parent / "docs" / "part1", HERE, P.TDM_ROOT / "part1"]:
        if (base / "label-map.csv").exists():
            return base / "label-map.csv", base / "marker-dictionary.csv"
    raise SystemExit("label-map.csv not found")


CASES = [
    # 1-5: basic labels and spelling variants
    ("The court heard a transsexual plaintiff.", {"transsexual": 1}, {}),
    ("Two transexuals and one transsexualism claim.", {"transexual": 1, "transsexual": 1}, {}),
    ("She was a transgender woman; they were transgendered.", {"transgender": 1, "transgendered": 1}, {"trans_woman": 1}),
    ("Transvestites were arrested under the ordinance.", {"transvestite": 1}, {}),
    ("A cross-dresser and cross dressing in old ordinances.", {"cross_dress": 2}, {}),
    # 6-8: gender identity against gender identity disorder
    ("The statute protects gender identity.", {"gender_identity": 1}, {}),
    ("A diagnosis of gender identity disorder.", {"gid": 1}, {}),
    ("Gender dysphoria is the current term.", {"gender_dysphoria": 1}, {}),
    # 9-10: case rule for the umbrella term
    ("The LGBTQ center and the GLBT caucus.", {"umbrella": 2}, {}),
    ("an lgbt group in lower case", {}, {}),
    # 11-12: trans nouns and the query gap trans people
    ("Trans women and trans men testified.", {"trans_noun": 2}, {"trans_woman": 1, "trans_man": 1}),
    ("The bill affects trans people and trans students.", {"trans_people": 2}, {}),
    # 13-15: restrictive vocabulary and markers near a label
    ("The law defines biological sex; a biological male who is transgender.",
     {"biological_sex": 2, "transgender": 1}, {"biological_sexed_noun": 1}),
    ("He was born male, the transgender plaintiff said.", {"transgender": 1}, {"born_sex": 1}),
    ("A so-called transgender athlete.", {"transgender": 1}, {"so_called": 1}),
    # 16: quoted label
    ('The paper wrote "transsexual" in quotation marks.', {"transsexual": 1}, {"quoted_label": 1}),
    # 17: marker far from any label does not count
    ("He was born male. " + "word " * 40 + "Much later the transgender question arose.",
     {"transgender": 1}, {}),
    # 18: HTML is removed and entities are unescaped
    ("<p>Gender&nbsp;identity and <b>transgender</b> rights</p>", {"gender_identity": 1, "transgender": 1}, {}),
    # 19: no false hit on similar words
    ("A transaction about sex discrimination in transportation.", {}, {}),
    # 20: newer labels
    ("Gender-affirming care, nonbinary and gender critical groups; detransitioners.",
     {"gender_affirming_care": 1, "nonbinary": 1, "gender_critical": 1, "detransition": 1}, {}),
]


def main():
    lm, mk = find_lists()
    c = P.Counter(lm, mk)
    failed = 0
    for i, (text, want_l, want_m) in enumerate(CASES, start=1):
        res = c.count(text)
        got_l = {k: v for k, v in res["labels"].items() if v}
        got_m = {k: v for k, v in res["markers"].items() if v}
        ok = got_l == want_l and got_m == want_m
        if not ok:
            failed += 1
            print(f"FAIL {i}: {text[:60]!r}\n  labels want {want_l} got {got_l}\n  markers want {want_m} got {got_m}")
    # clean_text and the export check
    assert P.clean_text("a&amp;b <i>c</i>\n d") == "a&b c d"
    assert P.clean_text("trans-\nsexual", dehyphenate=True) == "transsexual"
    n = len(CASES)
    print(f"{n - failed} of {n} cases pass (label map {c.label_map_version}, markers {c.marker_version}, lib {P.LIB_VERSION})")
    assert failed == 0, f"{failed} cases fail"


if __name__ == "__main__":
    main()
