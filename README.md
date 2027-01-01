# yzxhha.dpdns.org

个人主页，托管于 Cloudflare Pages：<https://yzxhha.dpdns.org>

零依赖静态站点：没有构建步骤、没有 npm、没有框架，改完直接 push 即可上线。

## 结构

```
.
├── index.html              # 首页（中文 / English 可切换）
├── 404.html                # 404 页面（同样支持中英切换、带项目快捷入口）
├── manifest.json           # Web App Manifest（手机可「添加到主屏幕」）
├── sitemap.xml             # 给搜索引擎的站点地图
├── robots.txt              # 允许抓取 + 指向 sitemap
├── assets/
│   ├── style.css           # 全站样式（变量 → 布局 → 组件 → 动画 → 响应式）
│   ├── app.js              # 语言切换、导航高亮、入场动画、进度条、回到顶部
│   ├── favicon.svg         # 站点图标
│   ├── apple-touch-icon.png
│   ├── icon-512.png
│   ├── og.png              # 社交分享图（1200 × 630）
│   └── _gen_images.py      # 重新生成 og.png / 图标的脚本（Pillow）
└── .nojekyll               # 跳过 Jekyll 处理
```

## 本地预览

直接双击 `index.html` 即可；或者起一个静态服务：

```bash
python -m http.server 8000
# 打开 http://localhost:8000
```

## 修改指引

- **改内容**：编辑 `index.html`，中英文本分别放在 `class="zh"` 与 `class="en"` 的标签里。
- **改配色 / 间距**：编辑 `assets/style.css` 顶部 `:root` 里的变量。
- **加项目**：复制一个 `<article class="card project reveal">` 区块，改封面配色（`tone-blue` / `tone-purple` / `tone-teal` / `tone-amber` / `tone-slate` / `tone-ghost`）、标题、描述、标签和链接。
- **更新记录**：在 `#log` 的 `<ol class="timeline">` 顶部加一条 `<li>`，写日期、标题和一句话。
- **换分享图**：改 `assets/_gen_images.py` 里的文字，运行 `python3 assets/_gen_images.py` 重新生成 `og.png`、`apple-touch-icon.png`、`icon-512.png`。
- **改了样式或脚本**：顺手把 HTML 里的 `?v=4` 改成新版本号，避免访问者拿到旧缓存。
- **发布**：`git commit` 后 push 到 `main`，GitHub Pages 会自动重新构建，通常 1 分钟内生效。

## 联系

- 邮箱：wangminghan8888@outlook.com
- GitHub：[@yzxhha](https://github.com/yzxhha)
- 哔哩哔哩：[一只小晗晗啊](https://space.bilibili.com/3632319273371997)
- 抖音：一只小晗晗a

---

Personal homepage hosted on Cloudflare Pages: <https://yzxhha.dpdns.org>
