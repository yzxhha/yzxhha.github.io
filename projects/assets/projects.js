/* ============================================================
   yzxhha.github.io/projects — 子站脚本（原生 JS，无依赖）
   与主页共用语言偏好：localStorage 的 yzxhha-lang
   ============================================================ */

(function () {
    'use strict';

    var root = document.documentElement;
    var btn = document.getElementById('langBtn');
    var KEY = 'yzxhha-lang';
    var titles = {
        zh: root.getAttribute('data-title-zh'),
        en: root.getAttribute('data-title-en')
    };

    function apply(lang) {
        root.setAttribute('data-lang', lang);
        root.setAttribute('lang', lang === 'zh' ? 'zh-CN' : 'en');
        if (titles[lang]) {
            document.title = titles[lang];
        }
        if (btn) {
            btn.textContent = lang === 'zh' ? 'EN' : '中文';
            btn.setAttribute('aria-label', lang === 'zh' ? 'Switch to English' : '切换到中文');
        }
    }

    var saved = null;
    try {
        saved = localStorage.getItem(KEY);
    } catch (error) {
        saved = null;
    }

    apply(saved === 'en' ? 'en' : 'zh');

    if (btn) {
        btn.addEventListener('click', function () {
            var next = root.getAttribute('data-lang') === 'zh' ? 'en' : 'zh';
            apply(next);
            try {
                localStorage.setItem(KEY, next);
            } catch (error) {
                /* 隐私模式下忽略 */
            }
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
