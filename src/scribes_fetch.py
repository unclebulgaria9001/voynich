"""SCRIBES: fetch the outside transcriptions (XML and text only, never page images).

    python -I src/scribes_fetch.py zip  <url of a .zip>  <new empty folder>  [name filter]
    python -I src/scribes_fetch.py gh   <owner/repo>  <branch>  <new empty folder>  [path prefix]
    python -I src/scribes_fetch.py get  <url>  <new empty folder>

zip: reads only the zip's table of contents and the XML / text entries, by HTTP range requests, so the page
     images inside the same zip are never downloaded.
gh:  lists a GitHub repository's files (one call to the public tree listing) and fetches only .xml / .md / .txt /
     .cff / .yml files from raw.githubusercontent.com.
Nothing downloaded is ever run. User-Agent: cipher-research/1.0. No personal data is sent.
"""
import io
import json
import sys
import urllib.request
import zipfile
from pathlib import Path

UA = {"User-Agent": "cipher-research/1.0"}
KEEP = (".xml", ".md", ".txt", ".cff", ".yml", ".yaml", ".json", ".tei", ".csv")


def _get(url, rng=None):
    h = dict(UA)
    if rng:
        h["Range"] = f"bytes={rng[0]}-{rng[1]}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=120) as r:
        return r.read(), r.headers


class RemoteFile(io.RawIOBase):
    """A read-only, seekable view of a remote file, fetched in pieces by HTTP range requests."""

    def __init__(self, url):
        self.url = url
        req = urllib.request.Request(url, headers=UA, method="HEAD")
        with urllib.request.urlopen(req, timeout=120) as r:
            self.url = r.geturl()
            self.size = int(r.headers["Content-Length"])
        self.pos = 0
        self.cache = {}
        self.fetched = 0

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else self.pos + off if whence == 1 else self.size + off
        return self.pos

    def readinto(self, b):
        n = min(len(b), self.size - self.pos)
        if n <= 0:
            return 0
        data, _ = _get(self.url, (self.pos, self.pos + n - 1))
        data = data[:n]
        b[:len(data)] = data
        self.pos += len(data)
        self.fetched += len(data)
        return len(data)


def new_folder(path):
    p = Path(path)
    if p.exists() and any(p.iterdir()):
        sys.exit(f"refusing: {p} is not empty")
    p.mkdir(parents=True, exist_ok=True)
    return p


def safe_target(root, name):
    t = (root / name.lstrip("/\\")).resolve()
    if root.resolve() not in t.parents:
        raise ValueError(f"unsafe path in archive: {name}")
    return t


def cmd_zip(url, out, filt=None):
    root = new_folder(out)
    rf = RemoteFile(url)
    zf = zipfile.ZipFile(io.BufferedReader(rf, buffer_size=1 << 20))
    if filt and filt.startswith("="):      # one named document (e.g. a guideline PDF), any extension
        names = [i for i in zf.infolist() if i.filename == filt[1:]]
    else:
        names = [i for i in zf.infolist() if i.filename.lower().endswith(KEEP) and not i.is_dir()
                 and (filt is None or filt in i.filename)]
    total = sum(i.file_size for i in names)
    print(f"zip {rf.size/1e6:.1f} MB, {len(zf.infolist())} entries, keeping {len(names)} ({total/1e6:.1f} MB)")
    for i in names:
        t = safe_target(root, i.filename)
        t.parent.mkdir(parents=True, exist_ok=True)
        t.write_bytes(zf.read(i))
    print(f"bytes fetched: {rf.fetched/1e6:.1f} MB")


def cmd_gh(repo, branch, out, prefix=""):
    root = new_folder(out)
    data, _ = _get(f"https://api.github.com/repos/{repo}/git/trees/{branch}?recursive=1")
    tree = json.loads(data)
    files = [t for t in tree["tree"] if t["type"] == "blob" and t["path"].lower().endswith(KEEP)
             and t["path"].startswith(prefix)]
    print(f"{repo}: {len(tree['tree'])} entries, fetching {len(files)} "
          f"({sum(t.get('size', 0) for t in files)/1e6:.1f} MB); truncated={tree.get('truncated')}")
    for t in files:
        dest = safe_target(root, t["path"])
        dest.parent.mkdir(parents=True, exist_ok=True)
        raw, _ = _get(f"https://raw.githubusercontent.com/{repo}/{branch}/" +
                      urllib.request.quote(t["path"]))
        dest.write_bytes(raw)


def cmd_get(url, out):
    root = new_folder(out)
    data, _ = _get(url)
    name = url.rstrip("/").split("/")[-1] or "index"
    if name == "content":
        name = url.rstrip("/").split("/")[-2]
    (root / name).write_bytes(data)
    print(f"{name}: {len(data)/1e6:.2f} MB")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "zip":
        cmd_zip(a[1], a[2], a[3] if len(a) > 3 else None)
    elif a[0] == "gh":
        cmd_gh(a[1], a[2], a[3], a[4] if len(a) > 4 else "")
    elif a[0] == "get":
        cmd_get(a[1], a[2])
