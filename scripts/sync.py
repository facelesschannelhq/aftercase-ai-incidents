"""Mirror the current Aftercase open data from https://aftercase.io/data/.

Downloads every file listed in the site's SHA256SUMS (except past versions,
which stay on aftercase.io), checks each checksum, and replaces data/ with
the result. Files that fail a checksum stop the sync: nothing is half-updated.
"""
import hashlib, os, shutil, sys, tempfile, urllib.request

BASE = "https://aftercase.io/data/"
UA = {"User-Agent": "aftercase-ai-incidents-mirror (+https://github.com/facelesschannelhq/aftercase-ai-incidents)"}

def get(path: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(BASE + path, headers=UA), timeout=60) as r:
        return r.read()

sums = get("SHA256SUMS").decode()
entries = [l.split("  ", 1) for l in sums.splitlines() if l.strip() and not l.split("  ", 1)[1].startswith("versions/")]
tmp = tempfile.mkdtemp()
for digest, path in entries:
    if ".." in path or path.startswith("/"):
        sys.exit(f"refusing odd path {path}")
    body = get(path)
    if hashlib.sha256(body).hexdigest() != digest:
        sys.exit(f"checksum mismatch: {path}")
    dest = os.path.join(tmp, path)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "wb").write(body)
for extra in ("changelog.json", "datapackage.json", "withdrawn.json"):
    if not os.path.exists(os.path.join(tmp, extra)):
        open(os.path.join(tmp, extra), "wb").write(get(extra))
open(os.path.join(tmp, "SHA256SUMS"), "w").write("".join(f"{d}  {p}\n" for d, p in entries))
shutil.rmtree("data", ignore_errors=True)
shutil.move(tmp, "data")
print(f"mirrored {len(entries)} files")
