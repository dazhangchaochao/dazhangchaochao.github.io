import os, re, shutil

root = r"G:\个人作品集"
dist = os.path.join(root, "_dist")
if os.path.exists(dist):
    shutil.rmtree(dist)
os.makedirs(dist)

html = open(os.path.join(root, "index.html"), encoding="utf-8").read()
refs = set(re.findall(r'(?:src|href)="([^"]+)"', html))
refs |= set(re.findall(r"url\(\s*['\"]([^'\")]+)['\"]\s*\)", html))
local = sorted({r for r in refs if not r.startswith(("http:", "https:", "data:", "#", "mailto:"))})
missing = [r for r in local if not os.path.exists(os.path.join(root, r))]
print("local refs:", len(local), "missing:", missing)

for r in local:
    dst = os.path.join(dist, r)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(os.path.join(root, r), dst)
shutil.copy2(os.path.join(root, "index.html"), os.path.join(dist, "index.html"))

total = sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(dist) for f in fs)
print("dist total MB: %.2f" % (total / 1024 / 1024))
