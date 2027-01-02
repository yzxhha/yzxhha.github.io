#!/usr/bin/env node
/* ============================================================
   build.js — 构建期从 GitHub API 拉公开仓库，生成 projects.json
   零依赖：只用 Node 内置 https 模块。
   Cloudflare Pages 构建时会自动执行（package.json 的 prebuild）。
   需要提高限额时，在 Pages 环境变量里配置 GITHUB_TOKEN 即可。
   ============================================================ */

'use strict';

const fs = require('fs');
const path = require('path');
const https = require('https');

const USER = 'yzxhha';
const OUT = path.join(__dirname, 'projects.json');
const TOKEN = (process.env.GITHUB_TOKEN || process.env.GH_TOKEN || '').trim();

/* 语言颜色（与 GitHub 官方色板一致，用于卡片上的小圆点） */
const LANG_COLORS = {
    Python: '#3572A5',
    JavaScript: '#f1e05a',
    TypeScript: '#3178c6',
    HTML: '#e34c26',
    CSS: '#563d7c',
    C: '#555555',
    'C++': '#f34b7d',
    Kotlin: '#A97BFF',
    Java: '#b07219',
    Rust: '#dea584',
    Shell: '#89e051'
};

/* 站点展示顺序：重点项目优先，其它按推送时间排在后面 */
const PRIORITY = [
    'douya-html-studio',
    'douya-sdr-suite',
    'douya-freq-log',
    'esp32-sdr-console',
    'Fully-automatic-Python-packaging-tool',
    'Drosophila-brain-cells-AI'
];

function get(url) {
    return new Promise((resolve, reject) => {
        const headers = {
            'User-Agent': 'yzxhha-site-build',
            Accept: 'application/vnd.github+json'
        };
        if (TOKEN) headers.Authorization = 'Bearer ' + TOKEN;

        const req = https.get(url, { headers }, (res) => {
            let body = '';
            res.on('data', (chunk) => (body += chunk));
            res.on('end', () => {
                if (res.statusCode !== 200) {
                    return reject(new Error('GitHub API ' + res.statusCode + ': ' + body.slice(0, 120)));
                }
                try {
                    resolve(JSON.parse(body));
                } catch (err) {
                    reject(err);
                }
            });
        });

        req.on('error', reject);
        req.setTimeout(15000, () => req.destroy(new Error('timeout')));
    });
}

function titleize(name) {
    return name
        .replace(/^Fully-automatic-/i, '')
        .replace(/-/g, ' ')
        .trim();
}

async function main() {
    let repos;
    try {
        repos = await get(`https://api.github.com/users/${USER}/repos?per_page=100&sort=pushed`);
    } catch (err) {
        console.warn('[build.js] 拉取 GitHub 失败，保留已有 projects.json：', err.message);
        if (fs.existsSync(OUT)) {
            console.log('[build.js] 现有文件继续使用：', OUT);
            return;
        }
        fs.writeFileSync(OUT, JSON.stringify({ updatedAt: null, projects: [] }, null, 2));
        return;
    }

    const list = repos
        .filter((repo) => !repo.fork && !repo.archived)
        .map((repo) => ({
            name: repo.name,
            title: titleize(repo.name),
            desc: repo.description || '',
            stars: repo.stargazers_count,
            issues: repo.open_issues_count,
            lang: repo.language || '',
            langColor: LANG_COLORS[repo.language] || '#8b949e',
            updated: repo.pushed_at,
            url: repo.html_url,
            homepage: repo.homepage || ''
        }))
        .sort((a, b) => {
            const ia = PRIORITY.indexOf(a.name);
            const ib = PRIORITY.indexOf(b.name);
            if (ia !== -1 || ib !== -1) {
                return (ia === -1 ? 99 : ia) - (ib === -1 ? 99 : ib);
            }
            return new Date(b.updated) - new Date(a.updated);
        });

    const payload = {
        updatedAt: new Date().toISOString(),
        owner: USER,
        count: list.length,
        projects: list
    };

    fs.writeFileSync(OUT, JSON.stringify(payload, null, 2) + '\n', 'utf8');
    console.log('[build.js] 写出 ' + list.length + ' 个仓库到 ' + OUT);
}

main().catch((err) => {
    console.warn('[build.js] 未预期错误，保留旧数据：', err && err.message);
});
