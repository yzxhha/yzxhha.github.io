# yzxhha.github.io

个人主页，托管于 GitHub Pages：<https://yzxhha.github.io>

零依赖静态站点：没有构建步骤、没有 npm、没有框架，改完直接 push 即可上线。

## 结构

```
.
├── index.html           # 首页（中文 / English 可切换）
├── 404.html             # 404 页面
├── assets/
│   ├── style.css        # 全站样式（变量 → 布局 → 组件 → 响应式）
│   ├── app.js           # 语言切换、导航高亮、入场动画
│   └── favicon.svg      # 站点图标
├── robots.txt
└── .nojekyll            # 跳过 Jekyll 处理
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
- **加项目**：复制一个 `<article class="card project">` 区块，改标题、描述、标签和链接。
- **发布**：`git commit` 后 push 到 `main`，GitHub Pages 会自动重新构建，通常 1 分钟内生效。

## 联系

- 邮箱：wangminghan8888@outlook.com
- GitHub：[@yzxhha](https://github.com/yzxhha)
- 哔哩哔哩：[一只小晗晗啊](https://space.bilibili.com/3632319273371997)
- 抖音：一只小晗晗a

---

Personal homepage hosted with GitHub Pages: <https://yzxhha.github.io>
