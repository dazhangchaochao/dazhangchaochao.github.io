# -*- coding: utf-8 -*-
"""按 ArtStation 主页分类重排：生成 artstation_manifest.json，并从本地补齐 The Contaminated Knights 9 张。"""
import os, json
from PIL import Image

BASE = r"G:\个人作品集"
with open(os.path.join(BASE, "ggac_manifest.json"), encoding="utf-8") as f:
    gg = json.load(f)

all_items = []
for g in gg["groups"]:
    for it in g["items"]:
        all_items.append(dict(it, src=it["src"].replace("\\", "/")))

by_idx = {i: it for i, it in enumerate(all_items)}

# ---- The Contaminated Knights（ArtStation 专辑 15051699 的 9 件作品，顺序与标题一致）----
# 方形缩略图与完整图集由 build_tck_assets.py + 下载转换生成
with open(os.path.join(BASE, "tck_work_images.json"), encoding="utf-8") as _f:
    tck_imgs = json.load(_f)
with open(os.path.join(BASE, "_tck_remote.json"), encoding="utf-8") as _f:
    tck_meta = json.load(_f)
tck_codes = ["98vrPy", "P6zD2n", "AZ3Wbz", "zx2o3m", "4Nwv28", "nJoOLr", "y49yd3", "YGX423", "kNAOdx"]
tck_items = []
for i, code in enumerate(tck_codes):
    tck_items.append({
        "title": tck_meta[code]["title"],
        "src": "assets/ggac/tck3_as_cover.jpg" if code == "zx2o3m" else f"assets/ggac/tck{i}.jpg",
        "imgs": [p for p, _ in tck_imgs[code]],
        "desc": tck_meta[code]["desc"],
        "artUrl": f"https://www.artstation.com/artwork/{code}",
    })

groups = []

# 1) The Contaminated Knights
groups.append({"name": "The Contaminated Knights", "count": len(tck_items), "items": tck_items})
# 2) Twelve Legions | Official TCG Card Art —— 按 ArtStation 专辑 15065943 排列（20 件）
with open(os.path.join(BASE, "tl_projects.json"), encoding="utf-8") as _f:
    g12 = json.load(_f)
groups.append({"name": "Twelve Legions | Official TCG Card Art", "count": len(g12), "items": g12})
# 3) Magic: The Gathering Fan Art —— 按 ArtStation 专辑 15051700 排列（4 件，点入看完整图集与简介）
with open(os.path.join(BASE, "mtg_projects.json"), encoding="utf-8") as _f:
    gmtg = json.load(_f)
groups.append({"name": "Magic: The Gathering Fan Art", "count": len(gmtg), "items": gmtg})
# 4) Fantasy Concept Art —— 按 ArtStation 专辑 14554016 排列（12 件，点入看完整图集与简介）
with open(os.path.join(BASE, "fan_projects.json"), encoding="utf-8") as _f:
    gfan = json.load(_f)
groups.append({"name": "Fantasy Concept Art", "count": len(gfan), "items": gfan})
# 5) 3D Sketches & Studies —— 按 ArtStation 专辑 15173994 排列（7 件，点入看完整图集与简介）
with open(os.path.join(BASE, "sk_projects.json"), encoding="utf-8") as _f:
    g3d = json.load(_f)
groups.append({"name": "3D Sketches & Studies", "count": len(g3d), "items": g3d})
# 6) 二次元 = w33-w37
gani = [by_idx[i] for i in range(33, 38)]
# 6) 二次元 —— 按 ArtStation 专辑 15390762 排列（5 件，YouTube 视频替换为对应 B 站视频）
with open(os.path.join(BASE, "an_projects.json"), encoding="utf-8") as _f:
    gani = json.load(_f)
groups.append({"name": "二次元", "count": len(gani), "items": gani})

# All 放最前；二次元放在第一个分类位置
groups = [next(g for g in groups if g["name"] == "二次元")] + [g for g in groups if g["name"] != "二次元"]
every = []
for g in groups:
    every.extend(g["items"])
groups.insert(0, {"name": "All", "count": len(every), "items": every})

manifest = {"cover": gg.get("cover", "assets/ggac/cover.jpg"),
            "avatar": gg.get("avatar", "assets/ggac/avatar.jpg"),
            "groups": groups}

with open(os.path.join(BASE, "artstation_manifest.json"), "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)

print([(g["name"], g["count"]) for g in groups])