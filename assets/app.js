/* ============================================================
   yzxhha.github.io — 交互脚本（原生 JS，无依赖）
   1. 中英切换（记忆用户选择）
   2. 顶栏导航高亮
   3. 滚动入场动画（渐进增强，脚本失效也不会空白）
   4. 阅读进度条 + 回到顶部
   ============================================================ */

(function () {
    'use strict';

    var root = document.documentElement;
    var langBtn = document.getElementById('langBtn');
    var STORAGE_KEY = 'yzxhha-lang';
    var TITLES = {
        zh: 'yzxhha · 学生开发者 / 开源爱好者',
        en: 'yzxhha · Student Developer & Open Source Enthusiast'
    };

    /* ---------- 1. 语言切换 ---------- */
    function applyLang(lang) {
        root.setAttribute('data-lang', lang);
        root.setAttribute('lang', lang === 'zh' ? 'zh-CN' : 'en');
        document.title = TITLES[lang] || TITLES.zh;
        if (langBtn) {
            langBtn.textContent = lang === 'zh' ? 'EN' : '中文';
            langBtn.setAttribute('aria-label', lang === 'zh' ? 'Switch to English' : '切换到中文');
        }
    }

    function readSavedLang() {
        try {
            var value = localStorage.getItem(STORAGE_KEY);
            return value === 'en' || value === 'zh' ? value : null;
        } catch (error) {
            return null;
        }
    }

    function saveLang(lang) {
        try {
            localStorage.setItem(STORAGE_KEY, lang);
        } catch (error) {
            /* 隐私模式下忽略 */
        }
    }

    var initialLang = readSavedLang();
    applyLang(initialLang || 'zh');

    if (langBtn) {
        langBtn.addEventListener('click', function () {
            var next = root.getAttribute('data-lang') === 'zh' ? 'en' : 'zh';
            applyLang(next);
            saveLang(next);
        });
    }

    /* ---------- 2. 导航高亮 ---------- */
    var navLinks = Array.prototype.slice.call(document.querySelectorAll('.nav a'));
    var sections = navLinks
        .map(function (link) {
            var id = (link.getAttribute('href') || '').replace('#', '');
            return id ? document.getElementById(id) : null;
        })
        .filter(Boolean);

    function markActive(id) {
        navLinks.forEach(function (link) {
            link.classList.toggle('is-active', link.getAttribute('href') === '#' + id);
        });
    }

    if ('IntersectionObserver' in window && sections.length) {
        var spy = new IntersectionObserver(
            function (entries) {
                entries.forEach(function (entry) {
                    if (entry.isIntersecting) {
                        markActive(entry.target.id);
                    }
                });
            },
            { rootMargin: '-45% 0px -50% 0px', threshold: 0 }
        );

        sections.forEach(function (section) {
            spy.observe(section);
        });
    }

    /* ---------- 3. 入场动画 ---------- */
    var revealItems = Array.prototype.slice.call(document.querySelectorAll('.reveal'));
    var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var canReveal = 'IntersectionObserver' in window && revealItems.length > 0 && !reduceMotion;

    if (!canReveal) {
        revealItems.forEach(function (item) {
            item.classList.add('is-visible');
        });
    } else {
        /* 先挂标记再启用隐藏样式，脚本出错也不会留下空白区块 */
        root.classList.add('has-reveal');

        var revealer = new IntersectionObserver(
            function (entries) {
                entries.forEach(function (entry, index) {
                    if (!entry.isIntersecting) {
                        return;
                    }
                    var target = entry.target;
                    window.setTimeout(function () {
                        target.classList.add('is-visible');
                    }, index * 60);
                    revealer.unobserve(target);
                });
            },
            { rootMargin: '0px 0px -8% 0px', threshold: 0.08 }
        );

        revealItems.forEach(function (item) {
            revealer.observe(item);
        });

        /* 兜底：无论观察器是否触发，几秒后内容都必须可见 */
        window.setTimeout(function () {
            revealItems.forEach(function (item) {
                item.classList.add('is-visible');
            });
        }, 2600);
    }

    /* ---------- 4. 阅读进度条 + 回到顶部 ---------- */
    var progressBar = document.getElementById('progressBar');
    var toTop = document.getElementById('toTop');

    if (!progressBar && !toTop) {
        return;
    }

    var ticking = false;

    function paint() {
        ticking = false;
        var doc = document.documentElement;
        var max = doc.scrollHeight - window.innerHeight;

        if (progressBar) {
            var ratio = max > 0 ? Math.min(window.scrollY / max, 1) : 0;
            progressBar.style.width = (ratio * 100).toFixed(2) + '%';
        }

        if (toTop) {
            toTop.classList.toggle('is-shown', window.scrollY > 600);
        }
    }

    function requestPaint() {
        if (ticking) {
            return;
        }
        ticking = true;
        window.requestAnimationFrame(paint);
    }

    window.addEventListener('scroll', requestPaint, { passive: true });
    window.addEventListener('resize', requestPaint);
    paint();

    if (toTop) {
        toTop.addEventListener('click', function () {
            var smooth = !(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
            window.scrollTo({ top: 0, behavior: smooth ? 'smooth' : 'auto' });
        });
    }
})();

/* 页脚版权年份跟随当前年份 */
(function () {
    var nodes = document.querySelectorAll('[data-year]');
    if (!nodes.length) {
        return;
    }
    var year = String(new Date().getFullYear());
    Array.prototype.forEach.call(nodes, function (node) {
        node.textContent = year;
    });
})();
