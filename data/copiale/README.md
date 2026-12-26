# Copiale cipher: downloaded files

Downloaded on 2026-12-26 (17:25 UTC) with curl, for one test of the project's workflow on a real cipher whose answer
is known (write-up: [COPIALE.md](../../COPIALE.md)). The project owner approved the download.

The solvers' old Uppsala page (https://stp.lingfil.uu.se/~bea/copiale/) did not answer on that day (connection timed
out on ports 80 and 443). The same files are now published on the Stockholm University project page, where one of the
solvers now works: https://www.su.se/english/research/research-catalogue/research-projects/d/decipherment-of-historical-manuscripts/the-copiale-cipher

The files themselves are not in this public repository (see "Terms of use" below). Fetch them yourself with the
steps under "Fetch the files yourself".

| File in `raw/` | What it is | URL | Size (bytes) | SHA-256 |
|---|---|---|---|---|
| `copiale-transcription.txt` | The cipher, typed: one ASCII code a sign, spaces between signs, lines split by blank lines, "## PAGE n" markers (August 2011 transcription) | https://www.su.se/download/18.4347052c19c47d1ff802df4/1771944422949/copiale-transcription%20(1).txt | 242,736 | 10a1d03ae1c85bf06ef1aa7c7ace604bb45e0011263b80b9a4b2333ec0c9f537 |
| `copiale-deciphered.txt` | The solvers' German plaintext | https://www.su.se/download/18.4347052c19c47d1ff802df0/1771943955387/copiale-deciphered.txt | 89,504 | 7ed027ae9af45893e68ed3054528e77f92ff97fd4b039930d34b8bc42cb6c4c2 |

Nothing else was downloaded (no English translation, no page images, no papers).

## Terms of use

The project page states no licence or terms of use for these files. They are published openly by the solvers for
research. To be safe: keep them on this computer, do not republish them, and quote at most a line or two in any
write-up. The manuscript itself is 18th century and out of copyright; the transcription and the German text are the
solvers' work: credit Kevin Knight, Beata Megyesi and Christiane Schaefer, "The Copiale Cipher", Proceedings of the
4th Workshop on Building and Using Comparable Corpora (BUCC), ACL 2011, https://aclanthology.org/W11-1202.pdf

## Fetch the files yourself

From the top folder of this repository, with curl and Python 3:

```
mkdir -p data/copiale/raw
curl -L -o data/copiale/raw/copiale-transcription.txt "https://www.su.se/download/18.4347052c19c47d1ff802df4/1771944422949/copiale-transcription%20(1).txt"
curl -L -o data/copiale/raw/copiale-deciphered.txt "https://www.su.se/download/18.4347052c19c47d1ff802df0/1771943955387/copiale-deciphered.txt"
python -I -c "import hashlib,sys; [print(hashlib.sha256(open(f,'rb').read()).hexdigest(), f) for f in sys.argv[1:]]" data/copiale/raw/copiale-transcription.txt data/copiale/raw/copiale-deciphered.txt
```

Check that the sizes and SHA-256 checksums match the table above. If the university moves the files, the project page
link above is the place to look; a file with a different checksum may be a different version, and the numbers in
COPIALE.md may not come out the same.

Then rebuild the working files (the held-back pages come out the same because the seed is fixed):

```
python -I src/copiale_load.py convert data/copiale/raw/copiale-transcription.txt data/copiale/copiale.txt
python -I src/copiale_load.py setaside data/copiale/copiale.txt
```

The blind pass also needs the second-half comparison shelf in `data/shelf2/`, which `src/any_shelf2.py` builds (see
[BENCH-RUN.md](../../BENCH-RUN.md)). The run commands for each step are at the top of each `src/copiale_*.py` file.

## How they are used

- `src/copiale_load.py` turns the transcription into the loader format (`data/copiale/copiale.txt`) and holds back
  25% of the pages (seed 2011, `data/any/copiale.split.json`).
- The deciphered file is read only after the blind pass and the attempt were written down, by `src/copiale_unseal.py`.
- Both are untrusted downloads: read only with `python -I`, paths passed as arguments.
