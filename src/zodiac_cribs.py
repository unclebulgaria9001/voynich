"""Zodiac crib test: the FROZEN crib lists (names a 15th-century scribe might write for each sign).

Fixed on 26 December 2026, before any crib search was run on any real page. Written from general knowledge of the
standard names; see ZODIAC-PLAN.md "The crib lists" for sources and caveats. Do not change after the plan is published.

For every sign and language there are up to three kinds of name:
  sign   - the sign's own name (at most 2 spellings)
  month  - the month the later hand wrote beside that sign (Aries = April, Taurus = May, ... Pisces = March),
           in that language (at most 2 spellings). For Hebrew the month tied to the sign in Hebrew tradition
           (Nisan = Aries ... Adar = Pisces), which is the same one-step-later pairing.
  planet - the sign's traditional ruling planet (Ptolemy's scheme: Mars rules Aries and Scorpio, Venus Taurus and
           Libra, Mercury Gemini and Virgo, the Moon Cancer, the Sun Leo, Jupiter Sagittarius and Pisces, Saturn
           Capricorn and Aquarius), one spelling.
The element (fire, earth, air, water) is NOT used: each element is shared by three signs, so it adds length to every
list but almost nothing that points to one sign.
"""
import unicodedata

SIGNS = ("aries", "taurus", "gemini", "cancer", "leo", "virgo",
         "libra", "scorpio", "sagittarius", "capricorn", "aquarius", "pisces")

# The open zodiac pages and the sign each shows (from the drawings and the later hand's month names, as described
# on voynich.nu, https://www.voynich.nu/q11/index.html ). Two pages show Aries.
OPEN_PAGES = {"f70v2": "pisces", "f70v1": "aries", "f71r": "aries", "f71v": "taurus",
              "f73r": "scorpio", "f73v": "sagittarius"}

# Ruling planet twins: two signs share a planet. In the shuffle, a page is never given its own sign or its twin.
PLANET_TWIN = {"aries": "scorpio", "scorpio": "aries", "taurus": "libra", "libra": "taurus",
               "gemini": "virgo", "virgo": "gemini", "sagittarius": "pisces", "pisces": "sagittarius",
               "capricorn": "aquarius", "aquarius": "capricorn", "cancer": None, "leo": None}

PLANET_OF = {"aries": "mars", "scorpio": "mars", "taurus": "venus", "libra": "venus", "gemini": "mercury",
             "virgo": "mercury", "cancer": "moon", "leo": "sun", "sagittarius": "jupiter", "pisces": "jupiter",
             "capricorn": "saturn", "aquarius": "saturn"}

# language -> {"sign": {sign: [..]}, "month": {sign: [..]}, "planet": {planet: [..]}}
CRIBS = {
    "latin": {
        "sign": {"aries": ["aries"], "taurus": ["taurus"], "gemini": ["gemini"], "cancer": ["cancer"],
                 "leo": ["leo"], "virgo": ["virgo"], "libra": ["libra"], "scorpio": ["scorpio", "scorpius"],
                 "sagittarius": ["sagittarius", "arcitenens"], "capricorn": ["capricornus"],
                 "aquarius": ["aquarius"], "pisces": ["pisces"]},
        "month": {"aries": ["aprilis"], "taurus": ["maius"], "gemini": ["iunius"], "cancer": ["iulius"],
                  "leo": ["augustus"], "virgo": ["september"], "libra": ["october"], "scorpio": ["nouember"],
                  "sagittarius": ["december"], "capricorn": ["ianuarius"], "aquarius": ["februarius"],
                  "pisces": ["martius"]},
        "planet": {"mars": ["mars"], "venus": ["venus"], "mercury": ["mercurius"], "moon": ["luna"],
                   "sun": ["sol"], "jupiter": ["iupiter"], "saturn": ["saturnus"]},
    },
    "italian": {
        "sign": {"aries": ["ariete", "montone"], "taurus": ["toro"], "gemini": ["gemelli"], "cancer": ["cancro"],
                 "leo": ["leone"], "virgo": ["vergine"], "libra": ["libra", "bilancia"],
                 "scorpio": ["scorpione"], "sagittarius": ["sagittario"], "capricorn": ["capricorno"],
                 "aquarius": ["aquario"], "pisces": ["pesci"]},
        "month": {"aries": ["aprile"], "taurus": ["maggio"], "gemini": ["giugno"], "cancer": ["luglio"],
                  "leo": ["agosto"], "virgo": ["settembre"], "libra": ["ottobre"], "scorpio": ["novembre"],
                  "sagittarius": ["dicembre"], "capricorn": ["gennaio"], "aquarius": ["febbraio"],
                  "pisces": ["marzo"]},
        "planet": {"mars": ["marte"], "venus": ["venere"], "mercury": ["mercurio"], "moon": ["luna"],
                   "sun": ["sole"], "jupiter": ["giove"], "saturn": ["saturno"]},
    },
    "german": {
        "sign": {"aries": ["widder"], "taurus": ["stier"], "gemini": ["zwilling"], "cancer": ["krebs"],
                 "leo": ["lewe", "lowe"], "virgo": ["iungfrau"], "libra": ["wage"], "scorpio": ["scorpion"],
                 "sagittarius": ["schutze"], "capricorn": ["steinbock"], "aquarius": ["wassermann"],
                 "pisces": ["fische", "visch"]},
        "month": {"aries": ["april", "ostermonat"], "taurus": ["meie", "mai"], "gemini": ["brachmonat"],
                  "cancer": ["hewmonat"], "leo": ["augstmonat"], "virgo": ["herbstmonat"],
                  "libra": ["weinmonat"], "scorpio": ["wintermonat"], "sagittarius": ["christmonat"],
                  "capricorn": ["jenner"], "aquarius": ["hornung"], "pisces": ["merz", "lenzmonat"]},
        "planet": {"mars": ["mars"], "venus": ["venus"], "mercury": ["mercurius"], "moon": ["mane"],
                   "sun": ["sunne"], "jupiter": ["iupiter"], "saturn": ["saturnus"]},
    },
    "occitan_catalan": {
        "sign": {"aries": ["aries", "moton"], "taurus": ["taur", "taure"], "gemini": ["bessons", "gemeus"],
                 "cancer": ["cranc"], "leo": ["leo", "leon"], "virgo": ["verge"], "libra": ["balansa", "libra"],
                 "scorpio": ["escorpio", "escorpi"], "sagittarius": ["sagitari"], "capricorn": ["capricorn"],
                 "aquarius": ["aquari"], "pisces": ["peisses", "peixos"]},
        "month": {"aries": ["abril"], "taurus": ["mai", "maig"], "gemini": ["junh", "juny"],
                  "cancer": ["julh", "juliol"], "leo": ["agost"], "virgo": ["setembre"],
                  "libra": ["octobre", "octubre"], "scorpio": ["novembre"], "sagittarius": ["decembre", "desembre"],
                  "capricorn": ["genier", "gener"], "aquarius": ["febrier", "febrer"], "pisces": ["mars", "marc"]},
        "planet": {"mars": ["mart"], "venus": ["venus"], "mercury": ["mercuri"], "moon": ["luna"],
                   "sun": ["solelh"], "jupiter": ["jupiter"], "saturn": ["saturn"]},
    },
    "french": {
        "sign": {"aries": ["mouton", "belier"], "taurus": ["taureau", "tor"], "gemini": ["gemeaux"],
                 "cancer": ["cancer", "escrevisse"], "leo": ["lion"], "virgo": ["vierge"], "libra": ["balance"],
                 "scorpio": ["scorpion"], "sagittarius": ["sagittaire"], "capricorn": ["capricorne"],
                 "aquarius": ["verseau"], "pisces": ["poissons"]},
        "month": {"aries": ["avril"], "taurus": ["may", "mai"], "gemini": ["juin"], "cancer": ["juillet"],
                  "leo": ["aoust"], "virgo": ["septembre"], "libra": ["octobre"], "scorpio": ["novembre"],
                  "sagittarius": ["decembre"], "capricorn": ["janvier"], "aquarius": ["fevrier"],
                  "pisces": ["mars"]},
        "planet": {"mars": ["mars"], "venus": ["venus"], "mercury": ["mercure"], "moon": ["lune"],
                   "sun": ["soleil"], "jupiter": ["jupiter"], "saturn": ["saturne"]},
    },
    "spanish": {
        "sign": {"aries": ["aries", "carnero"], "taurus": ["tauro", "toro"], "gemini": ["geminis"],
                 "cancer": ["cancer", "cangrejo"], "leo": ["leon"], "virgo": ["virgo"], "libra": ["libra"],
                 "scorpio": ["escorpion"], "sagittarius": ["sagitario"], "capricorn": ["capricornio"],
                 "aquarius": ["acuario"], "pisces": ["piscis"]},
        "month": {"aries": ["abril"], "taurus": ["mayo"], "gemini": ["junio"], "cancer": ["julio"],
                  "leo": ["agosto"], "virgo": ["setiembre"], "libra": ["octubre"], "scorpio": ["noviembre"],
                  "sagittarius": ["diciembre"], "capricorn": ["enero"], "aquarius": ["febrero"],
                  "pisces": ["marzo"]},
        "planet": {"mars": ["marte"], "venus": ["venus"], "mercury": ["mercurio"], "moon": ["luna"],
                   "sun": ["sol"], "jupiter": ["jupiter"], "saturn": ["saturno"]},
    },
    # Romanised forms written from general knowledge (no reliable list on disk). The book's scribe, if writing
    # Hebrew or Arabic, would not have written these Latin-letter forms; the test asks only whether a sign-for-letter
    # code of these spellings fits. Family b (vowels dropped) is the closest to how both scripts are written.
    "hebrew": {
        "sign": {"aries": ["taleh"], "taurus": ["shor"], "gemini": ["teomim"], "cancer": ["sartan"],
                 "leo": ["aryeh"], "virgo": ["betulah"], "libra": ["moznayim"], "scorpio": ["akrav"],
                 "sagittarius": ["keshet"], "capricorn": ["gedi"], "aquarius": ["deli"], "pisces": ["dagim"]},
        "month": {"aries": ["nisan"], "taurus": ["iyar"], "gemini": ["sivan"], "cancer": ["tammuz"],
                  "leo": ["av"], "virgo": ["elul"], "libra": ["tishri"], "scorpio": ["heshvan"],
                  "sagittarius": ["kislev"], "capricorn": ["tevet"], "aquarius": ["shevat"], "pisces": ["adar"]},
        "planet": {"mars": ["maadim"], "venus": ["nogah"], "mercury": ["kokhav"], "moon": ["levanah"],
                   "sun": ["shemesh"], "jupiter": ["tzedek"], "saturn": ["shabbetai"]},
    },
    "arabic": {
        "sign": {"aries": ["hamal", "alhamal"], "taurus": ["thawr", "althawr"], "gemini": ["jawza", "aljawza"],
                 "cancer": ["saratan", "alsaratan"], "leo": ["asad", "alasad"], "virgo": ["sunbula", "alsunbula"],
                 "libra": ["mizan", "almizan"], "scorpio": ["aqrab", "alaqrab"], "sagittarius": ["qaws", "alqaws"],
                 "capricorn": ["jady", "aljady"], "aquarius": ["dalw", "aldalw"], "pisces": ["hut", "alhut"]},
        # Syriac month names as used in Arabic, paired by the later hand's months (Aries = April = nisan).
        "month": {"aries": ["nisan"], "taurus": ["ayyar"], "gemini": ["haziran"], "cancer": ["tammuz"],
                  "leo": ["ab"], "virgo": ["aylul"], "libra": ["tishrin"], "scorpio": ["tishrin"],
                  "sagittarius": ["kanun"], "capricorn": ["kanun"], "aquarius": ["shubat"], "pisces": ["adhar"]},
        "planet": {"mars": ["mirrikh", "almirrikh"], "venus": ["zuhara", "alzuhara"], "mercury": ["utarid"],
                   "moon": ["qamar", "alqamar"], "sun": ["shams", "alshams"], "jupiter": ["mushtari", "almushtari"],
                   "saturn": ["zuhal"]},
    },
}

LANGUAGES = tuple(CRIBS)
VOWELS = set("aeiouy")
MIN_LETTERS = 4         # families a and c: names shorter than this are dropped (they match too many words)
MIN_SKELETON = 3        # family b: the consonant skeleton must have at least this many letters
MAX_LETTERS = 12        # longer than any real word unit, so nothing is lost

# Family c: the search may merge ONE of these letter classes (several letters written with one sign).
MERGE_CLASSES = (("i", "y"), ("e", "i"), ("o", "u"), ("c", "k", "q"), ("s", "z"), ("b", "p"), ("d", "t"),
                 ("m", "n"))


def norm(name, merge_ij_uv=True):
    """Lower case, accents off, letters only, j -> i and v -> u (the usual medieval Latin-script habit)."""
    s = unicodedata.normalize("NFKD", name.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("ß", "ss")
    if merge_ij_uv:
        s = s.replace("j", "i").replace("v", "u")
    return "".join(c for c in s if "a" <= c <= "z")


def skeleton(name):
    """Family b: the consonants only. j and v count as consonants here, then are written as i and u."""
    s = "".join(c for c in norm(name, merge_ij_uv=False) if c not in VOWELS)
    return s.replace("j", "i").replace("v", "u")


def raw_names(lang, sign):
    """All names for one sign in one language: (kind, normalised name), duplicates removed, order kept."""
    c = CRIBS[lang]
    out = [("sign", n) for n in c["sign"][sign]]
    out += [("month", n) for n in c["month"][sign]]
    out += [("planet", n) for n in c["planet"][PLANET_OF[sign]]]
    seen, res = set(), []
    for kind, n in out:
        if norm(n) not in seen:
            seen.add(norm(n))
            res.append((kind, n))
    return res


def family_names(lang, sign, family, merge=None):
    """The letter strings searched for, under one family. merge: one class from MERGE_CLASSES (family c)."""
    res = []
    for _kind, n in raw_names(lang, sign):
        if family == "b":
            s = skeleton(n)
            if len(s) < MIN_SKELETON or len(s) > MAX_LETTERS:
                continue
        else:
            s = norm(n)
            if family == "c":
                rep = merge[0]
                s = "".join(rep if c in merge else c for c in s)
            if len(s) < MIN_LETTERS or len(s) > MAX_LETTERS:
                continue
        if s not in res:
            res.append(s)
    return res


def table():
    """Names per sign, language and family (family c before merging), for the plan file."""
    out = {}
    for lang in LANGUAGES:
        out[lang] = {}
        for sign in SIGNS:
            out[lang][sign] = {"all": [norm(n) for _k, n in raw_names(lang, sign)],
                               "a": family_names(lang, sign, "a"), "b": family_names(lang, sign, "b")}
    return out
