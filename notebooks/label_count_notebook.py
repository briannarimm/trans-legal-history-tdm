# Label counts for one TDM Studio dataset.
# Type these cells into a new notebook in the Workbench, one cell at a time.
# The code reads article text to test for labels. It never prints or saves text.
# Changed 2026-12-13 to agree with the Workbench version: Python standard library
# (xml.etree, html, re) in place of bs4 and lxml, because the Workbench is offline.

# %% Cell 1 - setup
import csv
import html
import os
import re
import xml.etree.ElementTree as ET

import pandas as pd   # used only in Cell 7 to aggregate

DATASET = "legal-core-voices"   # the dataset folder name in data/
CORPUS = "/home/ec2-user/SageMaker/data/" + DATASET + "/"
HITS = "/home/ec2-user/SageMaker/legal_core_hits.csv"   # one row per document; stays in the Workbench

files = sorted(f for f in os.listdir(CORPUS) if f.endswith(".xml"))
print(len(files), "documents")

# %% Cell 2 - look at the structure of one document (metadata values only)
root = ET.parse(CORPUS + files[0]).getroot()
for el in root.iter():
    val = (el.text or "").strip()
    if val:
        shown = val if len(val) <= 80 else "[" + str(len(val)) + " characters]"
        print(el.tag, "=", shown)

# %% Cell 3 - tag names (from the Workbench dataset) and the document reader
TAGS = {
    "goid": "GOID",                     # the ProQuest document ID
    "date": "NumericDate",              # YYYY-MM-DD
    "pub": "SortTitle",                 # publication title
    "pub_id": "MpubId",                 # publication ID
    "province": "Province",             # state or province of the publisher
    "country": "Country",               # country of the publisher
    "source_type": "SourceRollupType",  # source type, for example Newspapers
    "doctype": "mstar",                 # document type
}
TEXT_TAGS = ["Text", "HiddenText", "AbsText"]   # full text; then full-page OCR; then the abstract
TAG_RE = re.compile(r"<[^>]+>")


def first(root, tag):
    el = root.find(".//" + tag)
    return el.text.strip() if el is not None and el.text else None


def read_doc(path):
    root = ET.parse(path).getroot()
    raw = ""
    for tag in TEXT_TAGS:
        el = root.find(".//" + tag)
        if el is not None:
            raw = "".join(el.itertext())
            if raw.strip():
                break
    text = TAG_RE.sub(" ", html.unescape(raw))   # the text is escaped HTML
    text = re.sub(r"\s+", " ", text)
    meta = {name: first(root, tag) for name, tag in TAGS.items()}
    return meta, text


# %% Cell 4 - the label patterns (label map, final)
I = re.IGNORECASE
PATTERNS = {
    "sex_change": re.compile(r"\bsex[- ]change\b|\bchanged sex\b|\bsex conversion\b", I),
    "impersonator": re.compile(r"\b(?:fe)?male impersonators?\b", I),
    "transvestite": re.compile(r"\btransvestites?\b", I),
    "jorgensen": re.compile(r"\bChristine Jorgensen\b", I),
    "transsexual": re.compile(r"\btranssexual(?:s|ism|ity)?\b", I),
    "sex_reassignment": re.compile(r"\bsex[- ]reassignment\b", I),
    "gender_dysphoria": re.compile(r"\bgender dysphoria\b", I),
    "gid": re.compile(r"\bgender identity disorder\b", I),
    "transgender": re.compile(r"\btransgenders?\b", I),
    "transgendered": re.compile(r"\btransgendered\b", I),
    "transgenderism": re.compile(r"\btransgenderism\b", I),
    "gender_identity": re.compile(r"\bgender identity\b(?! disorder)", I),
    "gender_expression": re.compile(r"\bgender expression\b", I),
    "umbrella": re.compile(r"\b(?:GLBT|LGBT)"),   # case-sensitive; also matches LGBTQ
    "trans_noun": re.compile(r"\btrans (?:wom[ae]n|m[ae]n)\b", I),
    "cisgender": re.compile(r"\bcisgender(?:ed)?\b", I),
    "nonbinary": re.compile(r"\bnon[- ]?binary\b", I),
    "gender_nonconforming": re.compile(r"\bgender[- ]non[- ]?conforming\b", I),
    "bathroom_bill": re.compile(r"\bbathroom bills?\b", I),
    "preferred_pronouns": re.compile(r"\bpreferred pronouns?\b", I),
    "gender_affirming_care": re.compile(r"\bgender[- ]affirming care\b", I),
    "biological_sex": re.compile(r"\bbiological (?:sex|males?)\b", I),
    "gender_ideology": re.compile(r"\bgender ideology\b", I),
    "detransition": re.compile(r"\bdetransition\w*", I),
    "sex_based_rights": re.compile(r"\bsex[- ]based rights\b", I),
    "gender_critical": re.compile(r"\bgender[- ]critical\b", I),   # added 2026-12-12
}
LABELS = list(PATTERNS)
NOT_IN_DENOMINATOR = ["umbrella", "jorgensen"]
CORE = [name for name in LABELS if name not in NOT_IN_DENOMINATOR]

# %% Cell 5 - test every document for every label (text is not kept)
fields = list(TAGS) + ["chars"] + LABELS
with open(HITS, "w", newline="") as out:
    writer = csv.DictWriter(out, fieldnames=fields)
    writer.writeheader()
    for i, name in enumerate(files, 1):
        try:
            meta, text = read_doc(CORPUS + name)
        except ET.ParseError:
            print("parse error:", name)
            continue
        hits = {label: int(bool(rx.search(text))) for label, rx in PATTERNS.items()}
        writer.writerow({**meta, "chars": len(text), **hits})
        if i % 5000 == 0:
            print(i, "of", len(files))
print("saved", HITS)

# %% Cell 6 - checks before counting
df = pd.read_csv(HITS, dtype={"goid": str, "date": str, "pub_id": str})
print(df.shape)
print(df[list(TAGS)].isna().mean())           # a column near 1.0 means a wrong tag name
print((df["chars"] == 0).mean(), "share of documents with no text")
print(df[LABELS].sum().sort_values(ascending=False))

# %% Cell 7 - aggregate to counts by year and publication
df["year"] = df["date"].str[:4]
df["any_label"] = df[CORE].max(axis=1)
group = df.groupby(["year", "pub"])
counts = group[LABELS].sum()
counts["n_docs"] = group.size()
counts["n_any_label"] = group["any_label"].sum()
counts = counts.reset_index()

OUT = "legal_core_label_counts.csv"
counts.to_csv(OUT, index=False)
print(counts.shape, round(os.path.getsize(OUT) / 1e6, 3), "MB")

# %% Cell 8 - export
# Export only the counts file: no text, no titles, no document IDs.
# Do not export legal_core_hits.csv. It has one row per document with document IDs.
# Follow the export steps in "TDM Studio Manual.ipynb" (Getting Started folder).
# Check the size against the export quota first.
