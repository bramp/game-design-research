(function () {
  const root = document.documentElement;
  const saved = localStorage.getItem('gdr-theme');
  if (saved === 'dark' || saved === 'light') {
    root.setAttribute('data-theme', saved);
  } else if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
    root.setAttribute('data-theme', 'dark');
  } else {
    root.setAttribute('data-theme', 'light');
  }

  function currentMermaidTheme() {
    return root.getAttribute('data-theme') === 'dark' ? 'dark' : 'default';
  }

  async function renderMermaidDiagrams() {
    if (!window.__mermaid) return;
    const nodes = document.querySelectorAll('pre.mermaid');
    if (!nodes.length) return;
    window.__mermaid.initialize({ startOnLoad: false, theme: currentMermaidTheme(), securityLevel: 'strict' });
    nodes.forEach((el) => {
      const src = el.getAttribute('data-mermaid-src');
      if (src !== null) {
        el.removeAttribute('data-processed');
        el.textContent = src;
      }
    });
    try { await window.__mermaid.run({ nodes }); } catch (err) { console.warn('Mermaid render error:', err); }
  }
  window.__rerenderMermaid = renderMermaidDiagrams;

  const themeBtn = document.getElementById('theme-toggle');
  const syncThemeUI = () => {
    const isDark = root.getAttribute('data-theme') === 'dark';
    if (!themeBtn) return;
    const lbl = themeBtn.querySelector('.btn-label');
    const iconSun = themeBtn.querySelector('.icon-sun');
    const iconMoon = themeBtn.querySelector('.icon-moon');
    if (lbl) lbl.textContent = isDark ? 'Light' : 'Dark';
    if (iconSun) iconSun.style.display = isDark ? '' : 'none';
    if (iconMoon) iconMoon.style.display = isDark ? 'none' : '';
    themeBtn.setAttribute('aria-label', isDark ? 'Switch to light theme' : 'Switch to dark theme');
  };
  syncThemeUI();
  if (themeBtn) {
    themeBtn.addEventListener('click', () => {
      const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      localStorage.setItem('gdr-theme', next);
      syncThemeUI();
      renderMermaidDiagrams();
      if (window.__rerenderScorecard) window.__rerenderScorecard();
    });
  }
  if (window.matchMedia) {
    const mq = window.matchMedia('(prefers-color-scheme: dark)');
    const onSchemeChange = (e) => {
      if (localStorage.getItem('gdr-theme')) return;
      root.setAttribute('data-theme', e.matches ? 'dark' : 'light');
      syncThemeUI();
      renderMermaidDiagrams();
      if (window.__rerenderScorecard) window.__rerenderScorecard();
    };
    if (mq.addEventListener) mq.addEventListener('change', onSchemeChange);
  }

  // Mobile sidebar drawer + backdrop + aria-expanded
  const menuBtn = document.getElementById('menu-toggle');
  const sidebar = document.getElementById('sidebar');
  const sidebarBackdrop = document.getElementById('sidebar-backdrop');
  const setSidebarOpen = (open) => {
    if (!sidebar) return;
    sidebar.classList.toggle('open', open);
    if (sidebarBackdrop) sidebarBackdrop.classList.toggle('open', open);
    if (menuBtn) menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
  };
  if (menuBtn && sidebar) {
    menuBtn.addEventListener('click', () => setSidebarOpen(!sidebar.classList.contains('open')));
    if (sidebarBackdrop) sidebarBackdrop.addEventListener('click', () => setSidebarOpen(false));
    document.addEventListener('click', (e) => {
      if (sidebar.classList.contains('open') && !sidebar.contains(e.target) && !menuBtn.contains(e.target)) {
        setSidebarOpen(false);
      }
    });
    sidebar.addEventListener('click', (e) => {
      if (e.target.closest('a') && window.innerWidth <= 860) setSidebarOpen(false);
    });
  }

  // Scroll progress bar
  const bar = document.getElementById('progress-bar');
  if (bar) {
    const updateBar = () => {
      const doc = document.documentElement;
      const max = doc.scrollHeight - doc.clientHeight;
      bar.style.width = max > 0 ? Math.min(100, (window.scrollY / max) * 100) + '%' : '0%';
    };
    window.addEventListener('scroll', updateBar, { passive: true });
    updateBar();
  }

  // Scrollspy for right-rail TOC
  const tocLinks = Array.from(document.querySelectorAll('.toc-list a'));
  if (tocLinks.length && 'IntersectionObserver' in window) {
    const map = new Map();
    tocLinks.forEach((a) => {
      const id = a.getAttribute('href').slice(1);
      const target = document.getElementById(id);
      if (target) map.set(target, a);
    });
    const obs = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) {
          tocLinks.forEach((l) => l.classList.remove('active'));
          const active = map.get(en.target);
          if (active) active.classList.add('active');
        }
      });
    }, { rootMargin: '-72px 0px -70% 0px' });
    map.forEach((_, el) => obs.observe(el));
  }

  // Click-to-zoom screenshot lightbox (supports figures, hero image & hero button)
  const lightbox = document.getElementById('lightbox');
  const lbImg = document.getElementById('lightbox-img');
  const lbCap = document.getElementById('lightbox-cap');
  const openLightboxFor = (img) => {
    if (!lightbox || !lbImg || !lbCap || !img) return;
    lbImg.src = img.currentSrc || img.src;
    lbImg.alt = img.alt || '';
    const dataCap = img.getAttribute('data-caption');
    const fig = img.closest('figure');
    const figCap = fig ? fig.querySelector('figcaption') : null;
    lbCap.textContent = dataCap || (figCap ? figCap.textContent : img.alt);
    lightbox.classList.add('open');
  };
  if (lightbox && lbImg && lbCap) {
    document.addEventListener('click', (e) => {
      const heroBtn = e.target.closest('[data-zoom-hero]');
      if (heroBtn) {
        const hero = heroBtn.closest('.chapter-hero, .topic-hero');
        const img = hero ? hero.querySelector('img.zoomable') : null;
        if (img) openLightboxFor(img);
        return;
      }
      const img = e.target.closest('img.zoomable');
      if (img) {
        openLightboxFor(img);
      } else if (e.target === lightbox || e.target === lbImg) {
        lightbox.classList.remove('open');
      }
    });
  }

  // Client-side full-text search
  const searchBackdrop = document.getElementById('search-backdrop');
  const searchOpen = document.getElementById('search-open');
  const searchClose = document.getElementById('search-close');
  const searchInput = document.getElementById('search-input');
  const searchResults = document.getElementById('search-results');
  const searchUrl = document.body.getAttribute('data-search-index');
  const siteBase = document.body.getAttribute('data-site-base') || './';
  let searchDocs = null;

  async function loadSearch() {
    if (searchDocs || !searchUrl) return searchDocs || [];
    try {
      const res = await fetch(searchUrl);
      searchDocs = await res.json();
    } catch {
      searchDocs = [];
    }
    return searchDocs;
  }

  function openSearch() {
    if (!searchBackdrop) return;
    setSidebarOpen(false);
    searchBackdrop.classList.add('open');
    loadSearch();
    if (searchInput) setTimeout(() => searchInput.focus(), 20);
  }
  function closeSearch() {
    if (searchBackdrop) searchBackdrop.classList.remove('open');
  }
  if (searchOpen) searchOpen.addEventListener('click', openSearch);
  if (searchClose) searchClose.addEventListener('click', closeSearch);
  if (searchBackdrop) {
    searchBackdrop.addEventListener('click', (e) => {
      if (e.target === searchBackdrop) closeSearch();
    });
  }
  document.addEventListener('keydown', (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      openSearch();
    } else if (e.key === '/' && document.activeElement.tagName !== 'INPUT' && document.activeElement.tagName !== 'TEXTAREA') {
      e.preventDefault();
      openSearch();
    } else if (e.key === 'Escape') {
      closeSearch();
      setSidebarOpen(false);
      if (lightbox) lightbox.classList.remove('open');
    }
  });

  if (searchInput && searchResults) {
    let timer = null;
    searchInput.addEventListener('input', () => {
      clearTimeout(timer);
      timer = setTimeout(async () => {
        const q = searchInput.value.trim().toLowerCase();
        if (q.length < 2) {
          searchResults.innerHTML = '<div class="search-empty">Type at least 2 characters to search across chapters.</div>';
          return;
        }
        const docs = await loadSearch();
        const terms = q.split(/\s+/).filter(Boolean);
        const hits = [];
        for (const doc of docs) {
          const hayTitle = doc.title.toLowerCase();
          const hayBody = doc.body.toLowerCase();
          let score = 0;
          let firstPos = -1;
          let ok = true;
          for (const t of terms) {
            const tp = hayTitle.indexOf(t);
            const bp = hayBody.indexOf(t);
            if (tp === -1 && bp === -1) { ok = false; break; }
            if (tp !== -1) score += 8;
            if (bp !== -1) {
              score += 2;
              if (firstPos === -1 || bp < firstPos) firstPos = bp;
            }
          }
          if (!ok) continue;
          const start = Math.max(0, firstPos - 55);
          const snip = (start > 0 ? '…' : '') + doc.body.slice(start, start + 190) + (start + 190 < doc.body.length ? '…' : '');
          hits.push({ score, title: doc.title, url: siteBase + doc.url, snip, part: doc.part });
        }
        hits.sort((a, b) => b.score - a.score);
        if (!hits.length) {
          searchResults.innerHTML = '<div class="search-empty">No matches found.</div>';
          return;
        }
        searchResults.innerHTML = hits.slice(0, 24).map((h) => {
          const esc = (str) => str.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
          return `<a class="search-item" href="${esc(h.url)}"><div class="search-item-title">${esc(h.title)}</div><div class="search-item-snip">${esc(h.part)} — ${esc(h.snip)}</div></a>`;
        }).join('');
      }, 90);
    });
  }

  // Copy raw Markdown twin to clipboard with in-memory cache and accessible status feedback
  const mdTextCache = new Map();
  const copyTimers = new WeakMap();
  let lastCopyMessage = '';

  function fetchMdText(url) {
    if (mdTextCache.has(url)) return Promise.resolve(mdTextCache.get(url));
    return fetch(url)
      .then((res) => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        return res.text();
      })
      .then((text) => {
        mdTextCache.set(url, text);
        return text;
      });
  }

  function reportCopy(button, ok) {
    const tip = button.nextElementSibling;
    clearTimeout(copyTimers.get(button));
    button.removeAttribute('data-copied');
    button.removeAttribute('data-failed');
    let message = ok ? 'Copied' : 'Copy failed';
    if (message === lastCopyMessage) message += '\u00A0';
    lastCopyMessage = message;
    if (tip) tip.textContent = '';
    void button.offsetWidth;
    button.setAttribute(ok ? 'data-copied' : 'data-failed', '');
    if (tip) requestAnimationFrame(() => { tip.textContent = message; });
    copyTimers.set(button, setTimeout(() => {
      button.removeAttribute('data-copied');
      button.removeAttribute('data-failed');
      if (tip) tip.textContent = '';
    }, 2000));
  }

  async function copyMdFromUrl(button, url) {
    try {
      if (mdTextCache.has(url)) {
        await navigator.clipboard.writeText(mdTextCache.get(url));
        reportCopy(button, true);
        return;
      }
      if (navigator.clipboard && navigator.clipboard.write && typeof ClipboardItem !== 'undefined') {
        try {
          const item = new ClipboardItem({
            'text/plain': fetchMdText(url).then((text) => new Blob([text], { type: 'text/plain' })),
          });
          await navigator.clipboard.write([item]);
          reportCopy(button, true);
          return;
        } catch {
          // Fall through to plain fetch + writeText if ClipboardItem promise fails
        }
      }
      const text = await fetchMdText(url);
      await navigator.clipboard.writeText(text);
      reportCopy(button, true);
    } catch {
      reportCopy(button, false);
    }
  }

  document.addEventListener('click', (e) => {
    const btn = e.target.closest('button[data-copy-md]');
    if (!btn) return;
    const url = btn.getAttribute('data-copy-md');
    if (url) copyMdFromUrl(btn, url);
  });

  // KaTeX render strictly inside .math-inline / .math-display
  window.addEventListener('load', () => {
    if (window.renderMathInElement) {
      document.querySelectorAll('.math-inline, .math-display').forEach((el) => {
        window.renderMathInElement(el, {
          delimiters: [
            { left: '\\[', right: '\\]', display: true },
            { left: '\\(', right: '\\)', display: false },
          ],
          throwOnError: false,
        });
      });
    }
  });
})();
