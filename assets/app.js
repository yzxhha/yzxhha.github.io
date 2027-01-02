/* ============================================================
   yzxhha.dpdns.org — 交互脚本 v8（原生 JS，零依赖）
   1. 中英切换（记忆用户选择，按页面切换标题）
   2. 多页面导航高亮（按 location.pathname 判定当前页）
   3. 滚动入场动画（渐进增强）
   4. 顶栏毛玻璃 / 滚动阴影 + 阅读进度条 + 回到顶部
   5. 数据条数字滚动（IntersectionObserver）
   6. 春节皮肤切换 + 除夕倒计时（本地时间基准 UTC+8）
   7. 封面貌略图骨架屏 + 灯箱
   8. 鼠标跟随粒子拖尾（Canvas，粒子上限 30）
   9. GitHub 项目自动同步（fetch projects.json，失败回退静态卡片）
  10. 联系页表单（原生 fetch + 加载态 + 成功/失败提示）
   ============================================================ */

(function () {
    'use strict';

    var root = document.documentElement;
    var body = document.body;

    /* ==========================================================
       1. 中英切换
       ========================================================== */
    var langBtn = document.getElementById('langBtn');
    var STORAGE_KEY = 'yzxhha-lang';
    var DEFAULT_TITLES = {
        zh: 'yzxhha · 学生开发者 / 开源爱好者',
        en: 'yzxhha · Student Developer & Open Source Enthusiast'
    };

    function pageTitle(lang) {
        var attr = lang === 'zh' ? 'data-title-zh' : 'data-title-en';
        return body.getAttribute(attr) || DEFAULT_TITLES[lang] || DEFAULT_TITLES.zh;
    }

    function applyLang(lang) {
        root.setAttribute('data-lang', lang);
        root.setAttribute('lang', lang === 'zh' ? 'zh-CN' : 'en');
        document.title = pageTitle(lang);
        if (langBtn) {
            langBtn.textContent = lang === 'zh' ? 'EN' : '中文';
            langBtn.setAttribute('aria-label', lang === 'zh' ? 'Switch to English' : '切换到中文');
        }
    }

    function readSaved(key) {
        try { return localStorage.getItem(key); } catch (e) { return null; }
    }

    function save(key, value) {
        try { localStorage.setItem(key, value); } catch (e) { /* 隐私模式忽略 */ }
    }

    var savedLang = readSaved(STORAGE_KEY);
    applyLang(savedLang === 'en' ? 'en' : 'zh');

    if (langBtn) {
        langBtn.addEventListener('click', function () {
            var next = root.getAttribute('data-lang') === 'zh' ? 'en' : 'zh';
            applyLang(next);
            save(STORAGE_KEY, next);
        });
    }

    /* ==========================================================
       2. 导航高亮：多页面结构下按 pathname 判定
       ========================================================== */
    var navLinks = Array.prototype.slice.call(document.querySelectorAll('.nav a[href]'));
    var here = location.pathname
        .replace(/\/index\.html$/, '/')
        .replace(/\.html$/, '');

    navLinks.forEach(function (link) {
        var href = link.getAttribute('href');
        if (!href || href.charAt(0) === '#') { return; }
        var target = href.split('#')[0].replace(/^\.\//, '/');
        if (target.charAt(0) !== '/') { target = '/' + target; }
        target = target.replace(/\/index\.html$/, '/').replace(/\.html$/, '');
        var isIndex = target === '/';
        var active = isIndex ? (here === '/' || here === '/index.html') : (here === target);
        link.classList.toggle('is-active', active);
        if (active) { link.setAttribute('aria-current', 'page'); }
    });

    /* ==========================================================
       3. 滚动入场动画
       ========================================================== */
    var revealItems = Array.prototype.slice.call(document.querySelectorAll('.reveal'));
    var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var canReveal = 'IntersectionObserver' in window && revealItems.length > 0 && !reduceMotion;

    if (!canReveal) {
        revealItems.forEach(function (item) { item.classList.add('is-visible'); });
    } else {
        root.classList.add('has-reveal');
        var revealer = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry, index) {
                if (!entry.isIntersecting) { return; }
                var target = entry.target;
                window.setTimeout(function () { target.classList.add('is-visible'); }, index * 60);
                revealer.unobserve(target);
            });
        }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });

        revealItems.forEach(function (item) { revealer.observe(item); });

        /* 兜底：几秒后内容必须可见 */
        window.setTimeout(function () {
            revealItems.forEach(function (item) { item.classList.add('is-visible'); });
        }, 2600);
    }

    /* ==========================================================
       4. 顶栏阴影 + 进度条 + 回到顶部
       ========================================================== */
    var header = document.querySelector('.site-header');
    var progressBar = document.getElementById('progressBar');
    var toTop = document.getElementById('toTop');
    var ticking = false;

    function paint() {
        ticking = false;
        var doc = document.documentElement;
        var max = doc.scrollHeight - window.innerHeight;

        if (header) { header.classList.toggle('is-stuck', window.scrollY > 8); }
        if (progressBar) {
            var ratio = max > 0 ? Math.min(window.scrollY / max, 1) : 0;
            progressBar.style.width = (ratio * 100).toFixed(2) + '%';
        }
        if (toTop) { toTop.classList.toggle('is-shown', window.scrollY > 600); }
    }

    function requestPaint() {
        if (ticking) { return; }
        ticking = true;
        window.requestAnimationFrame(paint);
    }

    window.addEventListener('scroll', requestPaint, { passive: true });
    window.addEventListener('resize', requestPaint);
    paint();

    if (toTop) {
        toTop.addEventListener('click', function () {
            window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
        });
    }

    /* ==========================================================
       5. 数据条数字滚动
       ========================================================== */
    var counters = Array.prototype.slice.call(document.querySelectorAll('[data-count]'));

    function runCounter(node) {
        var target = parseInt(node.getAttribute('data-count'), 10) || 0;
        var duration = 900;
        var start = null;

        function step(ts) {
            if (!start) { start = ts; }
            var p = Math.min((ts - start) / duration, 1);
            var eased = 1 - Math.pow(1 - p, 3); /* ease-out */
            node.textContent = String(Math.round(target * eased));
            if (p < 1) { window.requestAnimationFrame(step); }
        }

        if (reduceMotion) { node.textContent = String(target); return; }
        window.requestAnimationFrame(step);
    }

    if (counters.length) {
        if (!('IntersectionObserver' in window)) {
            counters.forEach(function (n) { n.textContent = n.getAttribute('data-count'); });
        } else {
            counters.forEach(function (n) { n.textContent = '0'; });
            var counterObserver = new IntersectionObserver(function (entries) {
                entries.forEach(function (entry) {
                    if (!entry.isIntersecting) { return; }
                    runCounter(entry.target);
                    counterObserver.unobserve(entry.target);
                });
            }, { threshold: 0.4 });
            counters.forEach(function (n) { counterObserver.observe(n); });
        }
    }

    /* ==========================================================
       6. 春节皮肤 + 除夕倒计时
       ========================================================== */
    var SEASON_KEY = 'yzxhha-season';
    var seasonBtn = document.getElementById('seasonBtn');
    var SPRING_IMG = './assets/spring-bg.jpg';

    function setSeason(on, persist) {
        body.classList.toggle('spring', on);
        if (seasonBtn) {
            seasonBtn.setAttribute('aria-pressed', on ? 'true' : 'false');
            var txt = seasonBtn.querySelector('.sb-text');
            if (txt) { txt.textContent = on ? '官方模式' : '春节模式'; }
        }
        if (persist !== false) { save(SEASON_KEY, on ? '1' : '0'); }

        /* 本地背景图缺失时启用纯 CSS 条纹兜底 */
        if (on && !body.classList.contains('no-bg-image')) {
            var probe = new Image();
            probe.onerror = function () { body.classList.add('no-bg-image'); };
            probe.src = SPRING_IMG;
        }
    }

    setSeason(readSaved(SEASON_KEY) === '1', false);

    if (seasonBtn) {
        seasonBtn.addEventListener('click', function () {
            setSeason(!body.classList.contains('spring'), true);
            if (body.classList.contains('spring')) { startCountdown(); }
        });
    }

    /* 除夕倒计时：2027-02-06 00:00:00 (UTC+8) */
    var TARGET = new Date('2027-02-06T00:00:00+08:00').getTime();
    var cdBox = document.getElementById('countdown');
    var cdD = document.getElementById('cdD');
    var cdH = document.getElementById('cdH');
    var cdM = document.getElementById('cdM');
    var cdS = document.getElementById('cdS');
    var cdTimer = null;

    function pad(n) { return (n < 10 ? '0' : '') + n; }

    function tickCountdown() {
        var diff = TARGET - Date.now();
        if (diff <= 0) {
            if (cdBox) { cdBox.classList.add('is-over'); }
            if (cdTimer) { window.clearInterval(cdTimer); cdTimer = null; }
            return;
        }
        var sec = Math.floor(diff / 1000);
        var d = Math.floor(sec / 86400);
        var h = Math.floor((sec % 86400) / 3600);
        var m = Math.floor((sec % 3600) / 60);
        var s = sec % 60;
        if (cdD) { cdD.textContent = pad(d); }
        if (cdH) { cdH.textContent = pad(h); }
        if (cdM) { cdM.textContent = pad(m); }
        if (cdS) { cdS.textContent = pad(s); }
    }

    function startCountdown() {
        if (!cdBox || !cdD) { return; }
        tickCountdown();
        if (!cdTimer) { cdTimer = window.setInterval(tickCountdown, 1000); }
    }

    startCountdown(); /* 只要页面上有倒计时面板就先把数字算好，隐藏状态也无副作用 */

    /* ==========================================================
       7. 封面缩略图：骨架屏 → 加载完成淡入；点击开灯箱
       ========================================================== */
    var preview = document.getElementById('coverPreview');

    if (preview) {
        var previewImg = preview.querySelector('img');
        if (previewImg) {
            var markReady = function () {
                preview.classList.add('is-ready');
            };
            if (previewImg.complete && previewImg.naturalWidth > 0) { markReady(); }
            previewImg.addEventListener('load', markReady);
            previewImg.addEventListener('error', function () {
                preview.classList.add('is-ready', 'is-broken');
            });
        }

        var lightbox = document.getElementById('lightbox');
        var openLightbox = function () {
            if (!lightbox) { return; }
            lightbox.hidden = false;
            body.style.overflow = 'hidden';
        };
        var closeLightbox = function () {
            if (!lightbox) { return; }
            lightbox.hidden = true;
            body.style.overflow = '';
        };

        preview.addEventListener('click', openLightbox);
        preview.addEventListener('keydown', function (e) {
            if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); openLightbox(); }
        });
        if (lightbox) {
            lightbox.addEventListener('click', function (e) {
                if (e.target === lightbox || e.target.classList.contains('lightbox-close')) { closeLightbox(); }
            });
            document.addEventListener('keydown', function (e) {
                if (e.key === 'Escape') { closeLightbox(); }
            });
        }
    }

    /* ==========================================================
       8. 鼠标跟随粒子拖尾（Canvas）
       ========================================================== */
    (function particles() {
        if (!document.createElement('canvas').getContext) { return; }
        if (reduceMotion) { return; }
        if (window.matchMedia && window.matchMedia('(pointer: coarse)').matches) { return; } /* 触屏不画，省电 */

        var canvas = document.createElement('canvas');
        canvas.setAttribute('aria-hidden', 'true');
        canvas.style.cssText = 'position:fixed;inset:0;width:100%;height:100%;z-index:9999;pointer-events:none;';
        document.body.appendChild(canvas);

        var ctx = canvas.getContext('2d');
        var MAX = 30;
        var particles = [];
        var dpr = Math.min(window.devicePixelRatio || 1, 2);

        function resize() {
            canvas.width = Math.floor(window.innerWidth * dpr);
            canvas.height = Math.floor(window.innerHeight * dpr);
            ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        }

        resize();
        window.addEventListener('resize', resize);

        function pickColor() {
            var spring = body.classList.contains('spring');
            if (spring) {
                return Math.random() < 0.5 ? '#EACD76' : '#FF2121';
            }
            return '#0969da';
        }

        function spawn(x, y) {
            if (particles.length >= MAX) { particles.shift(); }
            particles.push({
                x: x,
                y: y,
                vx: (Math.random() - 0.5) * 1.1,
                vy: (Math.random() - 0.5) * 0.9 - 0.3,
                life: 1,
                decay: 0.016 + Math.random() * 0.014,
                r: 1.4 + Math.random() * 1.8,
                color: pickColor()
            });
        }

        var last = { x: 0, y: 0 };

        window.addEventListener('pointermove', function (e) {
            var dx = e.clientX - last.x;
            var dy = e.clientY - last.y;
            if (dx * dx + dy * dy < 26) { return; } /* 抖动过滤 */
            last.x = e.clientX;
            last.y = e.clientY;
            spawn(e.clientX, e.clientY);
        }, { passive: true });

        function loop() {
            ctx.clearRect(0, 0, window.innerWidth, window.innerHeight);

            for (var i = particles.length - 1; i >= 0; i--) {
                var p = particles[i];
                p.vy += 0.028; /* 重力 */
                p.vx *= 0.985;
                p.x += p.vx;
                p.y += p.vy;
                p.life -= p.decay;

                if (p.life <= 0) { particles.splice(i, 1); continue; }

                ctx.globalAlpha = Math.max(p.life, 0) * 0.9;
                ctx.fillStyle = p.color;
                ctx.beginPath();
                ctx.arc(p.x, p.y, p.r * p.life, 0, Math.PI * 2);
                ctx.fill();
            }

            ctx.globalAlpha = 1;
            window.requestAnimationFrame(loop);
        }

        window.requestAnimationFrame(loop);
    })();

    /* ==========================================================
       9. GitHub 项目自动同步（build.js 生成 projects.json）
       ========================================================== */
    (function syncProjects() {
        var host = document.getElementById('ghRepos');
        if (!host) { return; }

        /* fetch 失败时的静态兜底数据（与 projects.json 同结构） */
        var FALLBACK = [
            { name: 'douya-html-studio', desc: '可视化 HTML 编辑器，34 种模块', stars: 0, lang: 'Python', langColor: '#3572A5' },
            { name: 'douya-sdr-suite', desc: '跨平台 SDR 套件，32 款内置设备', stars: 0, lang: 'C', langColor: '#555555' },
            { name: 'douya-esp32-console', desc: 'ESP32 掌上终端固件与控制台', stars: 0, lang: 'C++', langColor: '#f34b7d' }
        ];

        function fmtDate(iso) {
            if (!iso) { return '—'; }
            var d = new Date(iso);
            if (isNaN(d.getTime())) { return '—'; }
            return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2);
        }

        function render(list) {
            host.innerHTML = '';
            list.forEach(function (repo) {
                var row = document.createElement('a');
                row.className = 'gh-repo';
                row.href = repo.url || ('https://github.com/yzxhha/' + repo.name);
                row.target = '_blank';
                row.rel = 'noopener';

                var dot = document.createElement('span');
                dot.className = 'lang-dot';
                if (repo.langColor) { dot.style.background = repo.langColor; }

                var name = document.createElement('b');
                name.textContent = repo.name;

                var desc = document.createElement('span');
                desc.className = 'gh-desc';
                desc.textContent = repo.desc || '';

                var meta = document.createElement('span');
                meta.className = 'gh-meta';
                meta.textContent = '★ ' + (repo.stars || 0) + ' · ' + fmtDate(repo.updated);

                row.appendChild(dot);
                row.appendChild(name);
                row.appendChild(desc);
                row.appendChild(meta);
                host.appendChild(row);
            });
        }

        fetch('projects.json', { cache: 'no-store' })
            .then(function (res) {
                if (!res.ok) { throw new Error('HTTP ' + res.status); }
                return res.json();
            })
            .then(function (data) {
                var list = Array.isArray(data) ? data : (data && data.projects) || [];
                render(list.length ? list : FALLBACK);
                var stamp = document.getElementById('ghStamp');
                if (stamp) { stamp.textContent = '已同步 GitHub · ' + fmtDate(new Date().toISOString()) + (data.updatedAt ? ' · 数据时间 ' + fmtDate(data.updatedAt) : ''); }
            })
            .catch(function () {
                render(FALLBACK);
                var stamp = document.getElementById('ghStamp');
                if (stamp) { stamp.textContent = '未能读取 projects.json，已回退为站点内置静态卡片'; }
            });
    })();

    /* ==========================================================
       10. 联系页表单（/api/contact）
       ========================================================== */
    (function contactForm() {
        var form = document.getElementById('contactForm');
        if (!form) { return; }

        var status = document.getElementById('formStatus');
        var submit = form.querySelector('button[type="submit"]');

        function say(msg, kind) {
            if (!status) { return; }
            status.textContent = msg;
            status.className = 'form-status' + (kind ? ' is-' + kind : '');
        }

        form.addEventListener('submit', function (e) {
            e.preventDefault();

            var data = {
                name: (form.elements.name || {}).value || '',
                contact: (form.elements.contact || {}).value || '',
                message: (form.elements.message || {}).value || ''
            };

            if (!data.contact.trim() || !data.message.trim()) {
                say('请填写联系方式与留言内容。', 'err');
                return;
            }

            if (submit) { submit.setAttribute('data-loading', 'true'); }
            say('正在发送…', '');

            fetch('/api/contact', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            })
                .then(function (res) {
                    if (!res.ok) { throw new Error('HTTP ' + res.status); }
                    return res.json().catch(function () { return {}; });
                })
                .then(function () {
                    say('已收到，我会尽快回复。', 'ok');
                    form.reset();
                })
                .catch(function () {
                    /* 静态站点没有后端时的兜底：给出可用的联系方式 */
                    say('站内表单通道暂不可用，请改用 GitHub 或邮件联系。', 'err');
                })
                .then(function () {
                    if (submit) { submit.setAttribute('data-loading', 'false'); }
                });
        });
    })();

    /* ==========================================================
       11. 页脚年份
       ========================================================== */
    var yearNodes = document.querySelectorAll('[data-year]');
    if (yearNodes.length) {
        var year = String(new Date().getFullYear());
        Array.prototype.forEach.call(yearNodes, function (node) { node.textContent = year; });
    }
})();
