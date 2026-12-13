"""Shared helpers for TDM Studio Research Assistant result files.

Standard library only, so the scripts run in any Python 3.8+ environment.
"""
import csv
import re

csv.field_size_limit(10**9)

US_STATE_CODES = set(
    "AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE "
    "NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY DC".split()
)
US_STATE_NAMES = {
    s.lower()
    for s in (
        "Alabama|Alaska|Arizona|Arkansas|California|Colorado|Connecticut|Delaware|Florida|"
        "Georgia|Hawaii|Idaho|Illinois|Indiana|Iowa|Kansas|Kentucky|Louisiana|Maine|Maryland|"
        "Massachusetts|Michigan|Minnesota|Mississippi|Missouri|Montana|Nebraska|Nevada|"
        "New Hampshire|New Jersey|New Mexico|New York|North Carolina|North Dakota|Ohio|"
        "Oklahoma|Oregon|Pennsylvania|Rhode Island|South Carolina|South Dakota|Tennessee|"
        "Texas|Utah|Vermont|Virginia|Washington|West Virginia|Wisconsin|Wyoming|"
        "District of Columbia"
    ).split("|")
}

# Titles that are almost never real articles.
NOISE_TITLE = re.compile(
    r"no title|classified ad|display ad|^corrections?\b|corrections (&amp;|&|and) clarifications|"
    r"^index\b|^letters to the editor|^obituar|\bto-do list\b|^calendar\b|^news summary\b|"
    r"^table of contents|^masthead|^inside\b|^briefs?$|^digest$",
    re.I,
)

FIELD_PAIR = re.compile(r"\s*([A-Za-z]{1,12})\s*=\s*([A-Za-z]{1,6})\s*")


def read_rows(path):
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        return list(csv.DictReader(f))


def parse_analysis(raw):
    """Turn the free-text Analysis cell into (code, fields, ok).

    Handles three shapes:
      "Yes" / "No." / "P"            -> code "YES" / "NO" / "P", no fields
      "R=L;C=M;S=N;F=CIV;V=Y;P=F"    -> code = value of R, fields = dict
      anything else                   -> code "UNPARSED"
    """
    text = (raw or "").strip()
    text = text.strip("`\"' \t\r\n")
    text = re.sub(r"[.\s]+$", "", text)
    if not text:
        return "MISSING", {}, False
    if "=" in text:
        fields = {}
        for part in re.split(r"[;|,\n]+", text):
            m = FIELD_PAIR.fullmatch(part)
            if m:
                fields[m.group(1).upper()] = m.group(2).upper()
        if fields:
            return fields.get("R", "UNPARSED"), fields, "R" in fields
        return "UNPARSED", {}, False
    if re.fullmatch(r"[A-Za-z]{1,8}", text):
        return text.upper(), {}, True
    return "UNPARSED", {}, False


def year_of(date_text):
    m = re.match(r"(\d{4})", date_text or "")
    return int(m.group(1)) if m else None


def is_us(row):
    prov = (row.get("Publisher Province") or "").strip()
    return prov.upper() in US_STATE_CODES or prov.lower() in US_STATE_NAMES


def dup_key(row):
    return ((row.get("Title") or "").strip().lower(), (row.get("Date") or "").strip())


def is_noise(row):
    return bool(NOISE_TITLE.search(row.get("Title") or ""))


def enrich(rows):
    """Add code, fields, year and the three flags to each row (in place)."""
    seen = {}
    for r in rows:
        code, fields, ok = parse_analysis(r.get("Analysis"))
        r["code"] = code
        r["_fields"] = fields
        r["parsed_ok"] = int(ok)
        r["year"] = year_of(r.get("Date"))
        r["is_us"] = int(is_us(r))
        r["is_noise"] = int(is_noise(r))
        k = dup_key(r)
        r["is_dup"] = int(k in seen)
        seen.setdefault(k, []).append(r)
        r["keep"] = int(r["is_us"] and not r["is_dup"] and not r["is_noise"] and ok)
    return rows, seen


def pct(a, b):
    return "n/a" if not b else f"{100 * a / b:.1f}%"
