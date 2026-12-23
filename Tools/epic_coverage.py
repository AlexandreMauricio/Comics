"""Which whole Epics can be read with the omnibuses (and other big books) of each line.

The user reads classic lines one whole Epic at a time, so a book only counts as
readable when every main-series issue of the Epic is in hand.
Usage: python Tools/epic_coverage.py   (compares main-series numbers only, not annuals)
"""
import glob, io, os, re

LINES = {"Iron Man": ["Iron Man"], "Thor": ["Thor"], "Daredevil": ["Daredevil"],
         "Spider-Man": ["Amazing Spider-Man"], "Doctor Strange": ["Doctor Strange"],
         "X-Men": ["X-Men", "Uncanny X-Men"], "Other Series": ["Fantastic Four"]}
HAVE = {"owned", "covered"}

def prop(t, k):
    m = re.search(rf'(?m)^{k}:[ \t]*"?([^"\r\n]*)', t)
    return m.group(1).replace("\xa0", " ").strip() if m else ""

def nums(s, names):
    out = set()
    for part in s.split(";"):
        part = part.strip()
        for n in names:
            m = re.match(rf"(?:The )?{re.escape(n)}(?: \([^)]*\))? #(.*)", part)
            if m:
                body = re.sub(r"\d+\.\d+(\s*[-–]\s*\d+\.\d+)?", "", re.split(r",?\s*(?:Annual|[A-Z][a-z])", m.group(1))[0])
                for a, b in re.findall(r"(\d+)(?:\s*[-–]\s*(\d+))?", body):
                    out |= set(range(int(a), int(b or a) + 1))
    return out

def short(s):
    s = sorted(s); r = []
    for n in s:
        if r and n == r[-1][1] + 1: r[-1][1] = n
        else: r.append([n, n])
    return ", ".join(f"#{a}" if a == b else f"#{a}-{b}" for a, b in r)

for folder, names in LINES.items():
    epics, books = [], []
    for f in glob.glob(f"Books/{folder}/*.md"):
        t = io.open(f, encoding="utf-8").read(); b = os.path.basename(f)[:-3]
        n = nums(prop(t, "issues"), names)
        if not n: continue
        row = (b, n, prop(t, "status"), prop(t, "read"), prop(t, "cart"))
        if re.match(r"\w+ Epic \d+", b): epics.append(row)
        elif re.search(r"Omnibus|Brick|Masterworks|Armor Wars|Dragon Seed", b): books.append(row)
    if not books: continue
    print(f"\n== {folder}")
    for b, n, st, rd, ca in sorted(books, key=lambda x: min(x[1])):
        print(f"  {b} [{st}{' ' + ca if ca else ''}] {short(n)}")
    for b, n, st, rd, ca in sorted(epics, key=lambda x: min(x[1])):
        if rd == "true" or st in {"owned", "incoming"}: continue
        use = [x for x in books if x[1] & n]
        if not use: continue
        left = n - set().union(*(x[1] for x in use))
        print(f"  -> {b} {short(n)}: {' + '.join(x[0] for x in use)}: " + ("WHOLE" if not left else "missing " + short(left)))
