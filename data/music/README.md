# Music corpora downloaded for the music test

Used by `src/music_make.py`, `src/music_run.py` and `src/music_keys.py` (see `MUSIC-PLAN.md` and `MUSIC.md`). Each
download sits in its own folder and is read only as text, with `python -I`, the path passed as an argument.

## gregobase

- What: the GregoBase Corpus, a research copy of GregoBase (a database of Gregorian chant transcriptions in gabc),
  version 0.4, released 22 July 2020.
- URL: https://github.com/bacor/gregobasecorpus/releases/download/v0.4/gregobasecorpus-v0.4.zip
- Downloaded: 26 December 2026, with curl.
- Size: 32,532,498 bytes.
- SHA-256: d417a98471ba7dfdf988c27ced8a6cf3ef95110d82b6f05b11296e935e9b5bf4
- Licence: CC0 1.0 (public domain dedication). The corpus README says: "The GregoBase Corpus is released under a CC0
  license. GregoBase is also released under this license." Every gabc file carries
  `gabc-copyright:CC0-1.0 <http://creativecommons.org/publicdomain/zero/1.0/>`. Licence text:
  https://creativecommons.org/publicdomain/zero/1.0/ . Repository: https://github.com/bacor/gregobasecorpus ;
  GregoBase: https://gregobase.selapa.net/ .
- Unpacked: only `csv/`, `gabc/` and `README.md` (the `html/` folder in the zip was not unpacked). Folder:
  `data/music/gregobase/raw/`.

## How to fetch it again

The corpus itself is not in the public repository (it is large). To rebuild the music test's input:

1. Download https://github.com/bacor/gregobasecorpus/releases/download/v0.4/gregobasecorpus-v0.4.zip (32,532,498
   bytes).
2. Check its SHA-256 is `d417a98471ba7dfdf988c27ced8a6cf3ef95110d82b6f05b11296e935e9b5bf4`.
3. Unpack only `csv/`, `gabc/` and `README.md` into `data/music/gregobase/raw/`.
4. Run `python -I src/music_make.py data/music/gregobase/raw` to write `results/music_texts.json`, then the commands
   at the top of `src/music_run.py` and `src/music_keys.py`.

Nothing else was downloaded. The Cantus corpus (CC BY-NC-SA 4.0) and the Essen collection (licence not stated) were
left out because their licences are not fully open.
