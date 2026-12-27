# 大张超超 · 个人作品集 (Chaochao Portfolio)

线上地址：
- GitHub Pages：https://dazhangchaochao.github.io
- 豆包托管：https://dcneave3zgyl.doubao.link/app/app_17mpw6y7x1g

## 目录说明
- `index.html`：生成的完整单页作品集（请勿直接手改，改数据后重新生成）
- `assets/`：网页引用的全部封面、缩略图与作品详情图
- `generate_site.py`：读取 `artstation_manifest.json` 生成 `index.html`
- `build_artstation_manifest.py`：汇总各分类 `*_projects.json` 生成 `artstation_manifest.json`
- `stage_dist.py`：把网页及其引用的本地文件复制到干净的 `_dist` 目录用于发布
- 各分类数据：`tl_projects.json`、`mtg_projects.json`、`fan_projects.json`、`sk_projects.json`、`an_projects.json`、`tck_work_images.json` 等
