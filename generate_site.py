# -*- coding: utf-8 -*-
"""按 ArtStation 作品集版式生成单文件 index.html。"""
import json, html, os

BASE = r"G:\个人作品集"
with open(os.path.join(BASE, "artstation_manifest.json"), encoding="utf-8") as f:
    data = json.load(f)

groups = data["groups"]
all_group = next((g for g in groups if g["name"] == "All"), None)
total = all_group["count"] if all_group else sum(g["count"] for g in groups)

def esc(s):
    return html.escape(str(s), quote=True)

# 所有图片路径都直接写进静态 HTML 的 <img src>，保证发布打包时全部带上
group_json = []
tiles = []
tabs = []
panels = []
proj_panels = []
for gi, g in enumerate([x for x in groups if x["name"] != "All"]):
    items = g["items"]
    cover = items[0]
    thumbs = items[1:4]
    side = "".join(
        f'<div class="thumb"><img src="{esc(t["src"])}" alt="{esc(t["title"])}"></div>'
        for t in thumbs
    )
    tiles.append(f"""
      <article class="tile" data-group="{gi}">
        <div class="tile-body">
          <div class="cover"><img src="{esc(cover["src"])}" alt="{esc(cover["title"])}"></div>
          <div class="thumbs">{side}</div>
        </div>
        <div class="tile-meta">
          <span class="tile-title">{esc(g["name"])}</span>
          <span class="tile-count">{g["count"]}</span>
        </div>
      </article>""")
    group_json.append({"name": g["name"], "items": [{"title": it["title"]} for it in items]})

    # 分类专辑面板
    tabs.append(f'<button data-i="{gi}">{esc(g["name"])}</button>')
    cards = []
    for i, it in enumerate(items):
        cards.append(f"""
        <div class="a-card" data-i="{i}">
          <img class="a-img" src="{esc(it["src"])}" alt="{esc(it["title"])}" loading="lazy">
          <div class="a-overlay">
            <img class="a-ava" src="{esc(data['avatar'])}" alt="">
            <div class="a-info">
              <div class="a-title">{esc(it["title"])}</div>
              <div class="a-author">大张超超</div>
            </div>
          </div>
        </div>""")
    panels.append(f'<div class="album-panel" data-gi="{gi}">{"".join(cards)}\n    </div>')

    # 每件作品的详情面板：竖排展示该作品全部完整图片 + 标题简介
    for i, it in enumerate(items):
        full_imgs = it.get("imgs") or [it["src"]]
        imgs_html = "\n".join(
            f'        <img class="p-img" src="{esc(src)}" alt="{esc(it["title"])}" loading="lazy">'
            for src in full_imgs
        )
        desc_html = "".join(f"<p>{esc(par)}</p>" for par in (it.get("desc") or "").split("\n") if par.strip())
        link_html = ""
        video_html = ""
        bili = it.get("bili")
        if bili and bili.get("bvid"):
            bv = esc(bili["bvid"])
            vt = esc(bili.get("title") or "Bilibili 视频")
            burl = "https://www.bilibili.com/video/" + bili["bvid"] + "/"
            video_html = f"""
          <div class="p-video-wrap">
            <div class="p-video-box">
              <iframe src="https://player.bilibili.com/player.html?isOutside=true&amp;bvid={bv}&amp;autoplay=0" scrolling="no" frameborder="0" allowfullscreen="true" loading="lazy" title="{vt}"></iframe>
            </div>
            <div class="p-video-bar">
              <span class="p-video-tag">Bilibili · 绘画过程</span>
              <a class="p-video-link" href="{burl}" target="_blank" rel="noopener noreferrer">▶ {vt}</a>
            </div>
          </div>"""
        proj_panels.append(f"""
      <div class="proj-panel" data-gi="{gi}" data-ii="{i}">
        <div class="p-main">
          {imgs_html}
          {video_html}
          <div class="p-info">
            <h3>{esc(it["title"])}</h3>
            <div class="p-desc">{desc_html}</div>
            <div class="p-meta">
              <img class="p-ava" src="{esc(data['avatar'])}" alt="">
              <div>
                <div class="p-name">大张超超</div>
                <div class="p-role">Freelance Designer · 插画 / 概念设计</div>
              </div>
              {link_html}
            </div>
          </div>
        </div>
      </div>""")

tiles_html = "\n".join(tiles)
tabs_html = "\n    ".join(tabs)
panels_html = "\n    ".join(panels)
proj_html = "\n".join(proj_panels)
groups_js = json.dumps(group_json, ensure_ascii=False)

HTML = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>大张超超 · Portfolio</title>
<style>
  :root {{
    --bg:#181818; --bar:#101010; --panel:#222; --card:#262626; --line:#303030;
    --text:#eeeeee; --muted:#9a9a9a; --accent:#00b9e6;
  }}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ background:var(--bg); color:var(--text);
    font-family:"Noto Sans SC","Segoe UI",system-ui,-apple-system,sans-serif; }}
  a {{ color:inherit; text-decoration:none; }}
  img {{ display:block; }}

  /* 顶栏 */
  .topbar {{ background:var(--bar); display:flex; align-items:center; gap:26px;
    padding:14px 28px; position:sticky; top:0; z-index:20; }}
  .brand {{ font-weight:800; font-size:19px; letter-spacing:.5px; }}
  .brand span {{ color:var(--accent); }}
  .topbar nav {{ display:flex; gap:20px; font-size:14px; color:var(--muted); }}
  .topbar nav a:hover {{ color:var(--text); }}
  .topbar .spacer {{ flex:1; }}
  .topbar .mail {{ font-size:13px; color:var(--muted); }}

  /* 横幅 */
  .banner {{ height:250px; overflow:hidden; }}
  .banner img {{ width:100%; height:100%; object-fit:cover; object-position:center 35%; }}

  .wrap {{ max-width:1500px; margin:0 auto; padding:0 26px 110px; }}

  /* 资料行 */
  .profile {{ display:flex; align-items:center; gap:16px; margin:26px 0 8px; }}
  .avatar {{ width:64px; height:64px; border-radius:50%; overflow:hidden;
    border:2px solid var(--line); flex:none; }}
  .avatar img {{ width:100%; height:100%; object-fit:cover; }}
  .profile h1 {{ font-size:24px; font-weight:800; }}
  .profile p {{ color:var(--muted); font-size:14px; margin-top:4px; }}

  /* 作品墙标题行 */
  .head-row {{ display:flex; align-items:baseline; gap:14px; margin:22px 0 18px; }}
  .head-row h2 {{ font-size:28px; font-weight:800; }}
  .head-row .num {{ color:var(--muted); font-size:15px; }}

  /* 作品墙 */
  .grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(300px,1fr)); gap:26px 18px; }}
  .tile {{ cursor:pointer; }}
  .tile-body {{ display:flex; gap:5px; height:210px; }}
  .cover {{ flex:1; border-radius:6px; overflow:hidden; background:var(--card); }}
  .cover img {{ width:100%; height:100%; object-fit:cover; transition:transform .25s ease; }}
  .tile:hover .cover img {{ transform:scale(1.04); }}
  .thumbs {{ width:84px; display:flex; flex-direction:column; gap:5px; flex:none; }}
  .thumb {{ flex:1; min-height:0; border-radius:6px; overflow:hidden; background:var(--card); }}
  .thumb img {{ width:100%; height:100%; object-fit:cover; }}
  .tile-meta {{ display:flex; justify-content:space-between; align-items:center;
    margin-top:9px; padding-right:2px; }}
  .tile-title {{ font-size:15px; }}
  .tile-count {{ color:var(--muted); font-size:14px; }}

  /* 视图 */
  .view {{ display:none; }}
  .view.active {{ display:block; }}

  /* 专辑页（仿 ArtStation album） */
  .btn-back {{ margin-left:auto; align-self:center; background:var(--panel); border:1px solid var(--line);
    color:#fff; border-radius:18px; padding:7px 16px; font-size:14px; cursor:pointer; white-space:nowrap; }}
  .btn-back:hover {{ background:#2c2c2c; }}
  .album-tabs {{ display:flex; flex-wrap:wrap; gap:6px 28px; margin:0 0 20px; }}
  .album-tabs button {{ background:none; border:0; color:#c5c5c5; font:inherit; font-size:16px; font-weight:600;
    padding:0 0 10px; border-bottom:3px solid transparent; cursor:pointer; white-space:nowrap; }}
  .album-tabs button:hover {{ color:#fff; }}
  .album-tabs button.active {{ color:#fff; border-bottom-color:var(--accent); }}
  .album-grid {{ margin:0 -2px; }}
  .album-panel {{ display:none; grid-template-columns:repeat(4,1fr); }}
  .album-panel.active {{ display:grid; }}
  .a-card {{ position:relative; padding:2px; cursor:zoom-in; }}
  .a-img {{ width:100%; height:auto; aspect-ratio:1/1; object-fit:cover; border-radius:4px; background:var(--card); }}
  .a-overlay {{ position:absolute; inset:2px; border-radius:4px; padding:16px 8px;
    display:flex; align-items:flex-end;
    background:linear-gradient(179.28deg, rgba(0,0,0,0) 16.08%, rgba(0,0,0,.8) 99.14%);
    opacity:0; transition:opacity .22s ease; pointer-events:none; }}
  .a-card:hover .a-overlay {{ opacity:1; }}
  .a-ava {{ width:40px; height:40px; border-radius:50%; object-fit:cover; flex:none; }}
  .a-info {{ margin-left:12px; min-width:0; }}
  .a-title {{ font-size:14px; font-weight:700; line-height:1.2; color:#fff;
    display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical; overflow:hidden; }}
  .a-author {{ font-size:12px; color:#e6e6ea; margin-top:3px; }}

  /* 作品详情页（仿 ArtStation project 页面：多图竖排 + 标题简介） */
  .proj-head {{ display:flex; align-items:center; gap:14px; flex-wrap:wrap; margin:22px 0 16px; }}
  .proj-head h2 {{ font-size:22px; font-weight:800; min-width:0; }}
  .proj-nav {{ margin-left:auto; display:flex; align-items:center; gap:10px; }}
  .proj-nav button {{ background:var(--panel); border:1px solid var(--line); color:#fff; border-radius:18px;
    padding:7px 16px; font-size:14px; cursor:pointer; }}
  .proj-nav button:hover:not(:disabled) {{ background:#2c2c2c; }}
  .proj-nav button:disabled {{ opacity:.35; cursor:default; }}
  .proj-count {{ color:var(--muted); font-size:14px; min-width:48px; text-align:center; }}
  .proj-panel {{ display:none; }}
  .proj-panel.active {{ display:block; }}
  .p-main {{ max-width:1100px; margin:0 auto; background:#141414; border:1px solid #232323; border-radius:6px;
    overflow:hidden; padding-bottom:36px; }}
  .p-img {{ width:100%; height:auto; cursor:zoom-in; background:#111; }}
  .p-video-wrap {{ padding:20px 32px 4px; background:#141414; }}
  .p-video-box {{ position:relative; width:100%; padding-top:56.25%; background:#000; border-radius:4px; overflow:hidden; }}
  .p-video-box iframe {{ position:absolute; left:0; top:0; width:100%; height:100%; border:0; }}
  .p-video-bar {{ display:flex; flex-wrap:wrap; align-items:center; gap:8px 14px; padding:12px 0 8px; font-size:14px; }}
  .p-video-tag {{ color:var(--muted); font-size:12px; border:1px solid #3a3a3a; border-radius:3px; padding:2px 7px; }}
  .p-video-link {{ color:var(--accent); }}
  .p-video-link:hover {{ text-decoration:underline; }}
  .p-info {{ padding:28px 32px 0; }}
  .p-info h3 {{ font-size:24px; font-weight:800; margin-bottom:14px; }}
  .p-desc {{ color:#cfcfcf; font-size:15px; line-height:1.75; }}
  .p-desc p {{ margin-bottom:10px; }}
  .p-meta {{ display:flex; align-items:center; gap:12px; margin-top:24px; padding-top:20px; border-top:1px solid #262626; }}
  .p-ava {{ width:44px; height:44px; border-radius:50%; object-fit:cover; flex:none; }}
  .p-name {{ font-size:15px; font-weight:700; }}
  .p-role {{ font-size:13px; color:var(--muted); margin-top:2px; }}
  .p-aslink {{ margin-left:auto; color:var(--accent); font-size:14px; }}
  .p-aslink:hover {{ text-decoration:underline; }}

  .about {{ max-width:860px; margin:6px 0 30px; }}
  .about .row {{ display:flex; align-items:flex-start; gap:20px; padding:14px 0; border-bottom:1px solid var(--line); font-size:15px; }}
  .about .label {{ width:200px; color:var(--muted); flex:none; }}
  .about .val {{ flex:1; min-width:0; line-height:1.7; overflow-wrap:break-word; }}
  .about .links {{ display:flex; flex-wrap:wrap; gap:16px; }}
  .about .links a {{ color:var(--accent); }}

  /* 底部胶囊标签 */
  .dock {{ position:fixed; left:50%; bottom:26px; transform:translateX(-50%);
    background:#f2f2f2; border-radius:26px; padding:5px; display:flex; gap:2px;
    box-shadow:0 8px 28px rgba(0,0,0,.45); z-index:30; }}
  .dock button {{ border:0; background:transparent; color:#1a1a1a; font-size:14px;
    padding:9px 22px; border-radius:20px; cursor:pointer; font-weight:600; }}
  .dock button.active {{ background:#161616; color:#fff; }}

  /* 单图放大灯箱 */
  .lightbox {{ position:fixed; inset:0; background:rgba(0,0,0,.95); z-index:50; display:none;
    align-items:center; justify-content:center; padding:30px; cursor:zoom-out; }}
  .lightbox.open {{ display:flex; }}
  .lightbox img {{ max-width:100%; max-height:100%; object-fit:contain; }}

  @media (max-width:1100px) {{
    .album-panel {{ grid-template-columns:repeat(3,1fr); }}
  }}
  @media (max-width:640px) {{
    .banner {{ height:150px; }}
    .topbar nav {{ display:none; }}
    .topbar .mail {{ display:none; }}
    .tile-body {{ height:170px; }}
    .thumbs {{ width:64px; }}
    .dock button {{ padding:9px 16px; }}
    .album-tabs {{ gap:4px 18px; }}
    .album-tabs button {{ font-size:14px; }}
    .album-panel {{ grid-template-columns:repeat(2,1fr); }}
    .proj-head {{ gap:8px 10px; }}
    .proj-head h2 {{ font-size:18px; flex:1 1 100%; order:3; margin:4px 0 2px; min-width:0; overflow-wrap:break-word; }}
    .proj-head .btn-back {{ font-size:13px; padding:7px 12px; }}
    .proj-nav {{ gap:6px; flex-wrap:nowrap; flex-shrink:0; }}
    .proj-nav button {{ padding:7px 10px; font-size:13px; white-space:nowrap; }}
    .proj-count {{ font-size:12px; }}
    .p-info {{ padding:20px 18px 0; }}
    .p-video-wrap {{ padding:14px 14px 2px; }}
    .p-video-link {{ display:inline-block; background:var(--accent); color:#101010; font-weight:700; font-size:13px; padding:9px 13px; border-radius:6px; margin-top:4px; }}
    .wrap {{ padding-left:18px; padding-right:18px; }}
    .about .row {{ flex-direction:column; gap:4px; padding:12px 0; }}
    .about .label {{ width:auto; font-size:13px; }}
    .p-meta {{ flex-wrap:wrap; }}
    .p-aslink {{ margin-left:0; }}
  }}
</style>
</head>
<body>

<header class="topbar">
  <a class="brand" href="#portfolio">大张超超<span>.</span></a>
  <nav>
    <a href="#portfolio" data-nav="portfolio">Portfolio</a>
    <a href="#about" data-nav="about">About</a>
  </nav>
  <div class="spacer"></div>
  <span class="mail">hosheazhang1@gmail.com</span>
</header>

<div class="banner"><img src="{data['cover']}" alt="banner"></div>

<main class="wrap">
  <div class="profile">
    <div class="avatar"><img src="{data['avatar']}" alt="avatar"></div>
    <div>
      <h1>大张超超</h1>
      <p>Freelance Designer · 插画 / 概念设计</p>
    </div>
  </div>

  <section id="portfolio" class="view active">
    <div class="head-row"><h2>Portfolio</h2><span class="num">{total} artworks</span></div>
    <div class="grid">{tiles_html}
    </div>
  </section>

  <section id="album" class="view">
    <div class="head-row">
      <h2>Portfolio</h2><span class="num" id="albumNum"></span>
      <button class="btn-back" id="albumBack">← 返回分类</button>
    </div>
    <div class="album-tabs" id="albumTabs">
    {tabs_html}
    </div>
    <div class="album-grid" id="albumGrid">
    {panels_html}
    </div>
  </section>

  <section id="project" class="view">
    <div class="proj-head">
      <button class="btn-back" style="margin-left:0" id="projBack">← 返回专辑</button>
      <h2 id="projTitle"></h2>
      <div class="proj-nav">
        <button id="projPrev">‹ 上一件</button>
        <span class="proj-count" id="projCount"></span>
        <button id="projNext">下一件 ›</button>
      </div>
    </div>
    <div id="projWrap">
    {proj_html}
    </div>
    <div class="proj-head" style="justify-content:center">
      <div class="proj-nav" style="margin-left:0">
        <button id="projPrev2">‹ 上一件</button>
        <button id="projNext2">下一件 ›</button>
      </div>
    </div>
  </section>

  <section id="about" class="view">
    <div class="head-row"><h2>About</h2></div>
    <div class="about">
      <div class="row"><div class="label">职业身份</div><div class="val">Freelance Designer</div></div>
      <div class="row"><div class="label">项目经历</div><div class="val">参与过各类卡牌，宣传图以及游戏与影视的相关美术绘制</div></div>
      <div class="row"><div class="label">擅长方向</div><div class="val">TCG,3D辅助绘图,ColorKey</div></div>
      <div class="row"><div class="label">引擎与协作</div><div class="val">了解 Unity 引擎，会使用 UE5（美术方向）；具备良好的沟通能力，情绪稳定</div></div>
      <div class="row"><div class="label">常用软件</div><div class="val">Photoshop / 3DCoat / Blender / Unreal Engine 5</div></div>
      <div class="row"><div class="label">学历</div><div class="val">本科</div></div>
      <div class="row"><div class="label">联系邮箱</div><div class="val"><a href="mailto:hosheazhang1@gmail.com" style="color:var(--accent);text-decoration:underline;text-underline-offset:3px">hosheazhang1@gmail.com</a></div></div>
      <div class="row"><div class="label">相关链接</div><div class="val links">
        <a href="https://www.ggac.com/user-center/home/work/list?uid=2982" target="_blank" rel="noopener">G站主页</a>
        <a href="https://www.xiaohongshu.com/user/profile/60fe5213000000000100b29d" target="_blank" rel="noopener">小红书</a>
        <a href="https://space.bilibili.com/32444352" target="_blank" rel="noopener">bilibili</a>
        <a href="https://www.artstation.com/hoshea" target="_blank" rel="noopener">ArtStation</a>
      </div></div>
    </div>
  </section>
</main>

<nav class="dock" id="dock">
  <button class="active" data-tab="portfolio">Portfolio</button>
  <button data-tab="about">About</button>
</nav>

<div class="lightbox" id="lightbox"><img id="lightboxImg" src="{data['avatar']}" alt=""></div>

<script>
  const GROUPS = {groups_js};

  /* 标签切换 */
  const dockBtns = [...document.querySelectorAll("#dock button")];
  const views = [...document.querySelectorAll(".view")];
  function show(name) {{
    const tab = (name === "album" || name === "project") ? "portfolio" : name;
    dockBtns.forEach(b => b.classList.toggle("active", b.dataset.tab === tab));
    views.forEach(v => v.classList.toggle("active", v.id === name));
    if (name !== "project" && typeof unloadPanelVideos === "function") unloadPanelVideos(null);
    window.scrollTo({{ top: 0, behavior: "smooth" }});
  }}
  dockBtns.forEach(b => b.addEventListener("click", () => show(b.dataset.tab)));
  document.querySelectorAll(".topbar nav a").forEach(a => {{
    a.addEventListener("click", e => {{ e.preventDefault(); show(a.dataset.nav); }});
  }});

  /* 专辑页 */
  const albumTabs = [...document.querySelectorAll("#albumTabs button")];
  const albumPanels = [...document.querySelectorAll(".album-panel")];
  const albumNum = document.getElementById("albumNum");
  let cur = 0, curItem = 0;

  function openAlbum(gi) {{
    cur = gi;
    albumTabs.forEach(b => b.classList.toggle("active", Number(b.dataset.i) === gi));
    albumPanels.forEach(p => p.classList.toggle("active", Number(p.dataset.gi) === gi));
    albumNum.textContent = GROUPS[gi].items.length + " artworks";
    show("album");
  }}

  albumTabs.forEach(b => {{
    b.addEventListener("click", () => {{
      const gi = Number(b.dataset.i);
      if (gi === cur) return;
      openAlbum(gi);
    }});
  }});
  document.getElementById("albumGrid").addEventListener("click", e => {{
    const card = e.target.closest(".a-card");
    if (!card) return;
    const panel = card.closest(".album-panel");
    openProject(Number(panel.dataset.gi), Number(card.dataset.i));
  }});

  document.querySelectorAll(".tile").forEach(tile => {{
    tile.addEventListener("click", () => openAlbum(Number(tile.dataset.group)));
  }});
  document.getElementById("albumBack").addEventListener("click", () => show("portfolio"));

  /* 作品详情页（完整图集） */
  const projPanels = [...document.querySelectorAll(".proj-panel")];
  const projTitle = document.getElementById("projTitle");
  const projCount = document.getElementById("projCount");
  const lightbox = document.getElementById("lightbox");
  const lightboxImg = document.getElementById("lightboxImg");

  let videoTimer = null, prefetchTimer = null;
  function unloadPanelVideos(except) {{
    projPanels.forEach(p => {{
      if (p === except) return;
      p.querySelectorAll(".p-video-box iframe").forEach(f => {{
        const curSrc = f.getAttribute("src");
        if (curSrc && curSrc !== "about:blank") {{
          f.setAttribute("data-bsrc", curSrc);
          f.removeAttribute("src");
        }}
      }});
    }});
  }}
  unloadPanelVideos(null);

  function openProject(gi, ii) {{
    cur = gi;
    curItem = ii;
    const list = GROUPS[gi].items;
    let activePanel = null;
    projPanels.forEach(p => {{
      const on = Number(p.dataset.gi) === gi && Number(p.dataset.ii) === ii;
      p.classList.toggle("active", on);
      if (on) activePanel = p;
    }});
    projTitle.textContent = list[ii].title;
    projCount.textContent = (ii + 1) + " / " + list.length;
    const dis = list.length <= 1;
    ["projPrev", "projPrev2"].forEach(id => document.getElementById(id).disabled = dis || ii === 0);
    ["projNext", "projNext2"].forEach(id => document.getElementById(id).disabled = dis || ii === list.length - 1);
    show("project");

    // 图片优先立即并发加载，视频延迟启动让出带宽；返回列表即卸载播放器停止后台缓冲
    clearTimeout(videoTimer);
    clearTimeout(prefetchTimer);
    unloadPanelVideos(activePanel);
    if (activePanel) {{
      activePanel.querySelectorAll("img.p-img").forEach(im => {{ im.loading = "eager"; }});
      videoTimer = setTimeout(() => {{
        if (!activePanel.classList.contains("active")) return;
        activePanel.querySelectorAll(".p-video-box iframe").forEach(f => {{
          const bs = f.getAttribute("data-bsrc") || f.getAttribute("src");
          if (bs) {{ f.loading = "eager"; f.setAttribute("src", bs); }}
        }});
      }}, 1200);
      prefetchTimer = setTimeout(() => {{
        if (!activePanel.classList.contains("active")) return;
        [ii + 1, ii + 2, ii - 1].forEach(idx => {{
          const target = projPanels.find(p => Number(p.dataset.gi) === gi && Number(p.dataset.ii) === idx);
          if (target) target.querySelectorAll("img.p-img").forEach(im => {{
            const pre = new Image();
            pre.src = im.getAttribute("src");
          }});
        }});
      }}, 1800);
    }}
  }}
  document.getElementById("projBack").addEventListener("click", () => openAlbum(cur));
  ["projPrev", "projPrev2"].forEach(id =>
    document.getElementById(id).addEventListener("click", () => {{ if (curItem > 0) openProject(cur, curItem - 1); }}));
  ["projNext", "projNext2"].forEach(id =>
    document.getElementById(id).addEventListener("click", () => {{
      if (curItem < GROUPS[cur].items.length - 1) openProject(cur, curItem + 1);
    }}));

  /* 点击图片放大查看 */
  document.getElementById("projWrap").addEventListener("click", e => {{
    if (e.target.classList && e.target.classList.contains("p-img")) {{
      lightboxImg.src = e.target.getAttribute("src");
      lightbox.classList.add("open");
    }}
  }});
  lightbox.addEventListener("click", () => lightbox.classList.remove("open"));

  document.addEventListener("keydown", e => {{
    if (lightbox.classList.contains("open")) {{
      if (e.key === "Escape") lightbox.classList.remove("open");
      return;
    }}
    if (document.getElementById("project").classList.contains("active")) {{
      if (e.key === "Escape") openAlbum(cur);
      else if (e.key === "ArrowLeft" && curItem > 0) openProject(cur, curItem - 1);
      else if (e.key === "ArrowRight" && curItem < GROUPS[cur].items.length - 1) openProject(cur, curItem + 1);
    }} else if (e.key === "Escape" && document.getElementById("album").classList.contains("active")) {{
      show("portfolio");
    }}
  }});
</script>
</body>
</html>"""

with open(os.path.join(BASE, "index.html"), "w", encoding="utf-8") as f:
    f.write(HTML)
print("ArtStation-layout index.html written:", total, "artworks,", len(group_json), "visible groups")