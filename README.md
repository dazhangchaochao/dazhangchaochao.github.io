# 大张超超 · 个人作品集 (Chaochao Portfolio)

主站（自有域名，腾讯云 EdgeOne 加速）：https://chaochao.cloud
备用地址（GitHub Pages）：https://dazhangchaochao.github.io

## 自动部署说明
- 腾讯云 EdgeOne Makers 项目 `chaochao-global` 关联本仓库 `main` 分支，推送更新后会自动构建并部署到 `chaochao.cloud` 和 `www.chaochao.cloud`。
- 请勿在仓库根目录添加 `CNAME` 文件（避免把 GitHub Pages 备用域名跳转走）。

## 目录说明
- `index.html`：生成的完整单页作品集（请勿直接手改，改数据后重新生成）
- `assets/`：网页引用的全部封面、缩略图与作品详情图
- `generate_site.py`：读取 `artstation_manifest.json` 生成 `index.html`
- `build_artstation_manifest.py`：汇总各分类 `*_projects.json` 生成 `artstation_manifest.json`
- `sync_github.py`：从本地主目录同步最新页面与图片并推送 main 分支
