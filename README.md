# 大张超超 · 个人作品集 (Chaochao Portfolio)

主站（GitHub Pages）：https://dazhangchaochao.github.io

## 目录说明
- `index.html`：生成的完整单页作品集（请勿直接手改，改数据后重新生成）
- `assets/`：网页引用的全部封面、缩略图与作品详情图
- `CNAME`：绑定自定义域名后由 GitHub Pages 使用（绑定域名时生成）
- `generate_site.py`：读取 `artstation_manifest.json` 生成 `index.html`
- `build_artstation_manifest.py`：汇总各分类 `*_projects.json` 生成 `artstation_manifest.json`
- `stage_dist.py`：打包干净发布目录（备用）
