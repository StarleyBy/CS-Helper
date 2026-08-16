/* ============================================================
   CS HELPER — app.js
   Auth, routing, manifest loading, content rendering
   ============================================================ */

'use strict';

// ── CONFIG ───────────────────────────────────────────────
const AUTH = {
  admin: { password: '456755', role: 'admin' },
  user:  { password: '0455',   role: 'user'  }
};
const MANIFEST_URL = './app-manifest.yml';

// Base URL — directory where index.html lives
function getBaseUrl() {
  const path = window.location.pathname;
  // If path ends with a filename (e.g. /index.html), strip it
  const dir = path.substring(0, path.lastIndexOf('/') + 1);
  return window.location.origin + dir;
}
const BASE_URL = getBaseUrl();

function resolvePath(file) {
  const normalized = file.replace(/\\/g, '/');
  if (normalized.startsWith('http')) return normalized;
  // If it's already an absolute path relative to domain, return it
  if (normalized.startsWith('/')) return window.location.origin + normalized;
  
  // Resolve relative to BASE_URL
  return new URL(normalized, BASE_URL).href;
}

// ── STATE ────────────────────────────────────────────────
const State = {
  role: null,          // 'admin' | 'user'
  theme: 'dark',
  manifest: null,
  currentItem: null,
  activeTab: 'quick',  // 'quick' | 'calcs' | 'library' | 'icd'
  pinnedItems: [],     // Array of pinned item IDs
  recentViews: [],     // Array of recent item IDs
  searchIndex: []      // Flattened array for Spotlight search
};

// ── DOM REFS ─────────────────────────────────────────────
const $ = id => document.getElementById(id);

// ── THEME MANAGER ────────────────────────────────────────
const THEMES = ['light', 'dark', 'oled', 'system'];
const THEME_ICONS = { light: '☀️', dark: '🌙', oled: '🖤', system: '💻' };
const THEME_LABELS = { light: 'Light', dark: 'Dark', oled: 'OLED Pitch Black', system: 'Auto (System)' };

function initTheme() {
  const saved = localStorage.getItem('cs_theme') || localStorage.getItem('pmr-theme') || 'dark';
  setTheme(saved);

  if (window.matchMedia) {
    window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => {
      if (State.themeMode === 'system') {
        applyResolvedTheme('system');
      }
    });
  }
}

function setTheme(t) {
  if (!THEMES.includes(t)) t = 'dark';
  State.themeMode = t;
  localStorage.setItem('cs_theme', t);
  localStorage.setItem('pmr-theme', t);
  applyResolvedTheme(t);
}

function resolveTheme(t) {
  if (t === 'system') {
    return (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) ? 'dark' : 'light';
  }
  return t;
}

function applyResolvedTheme(t) {
  const activeTheme = resolveTheme(t);
  State.theme = activeTheme;
  document.documentElement.setAttribute('data-theme', activeTheme);
  
  const toggleBtn = $('theme-toggle');
  if (toggleBtn) {
    toggleBtn.textContent = THEME_ICONS[t] || '🌙';
    toggleBtn.title = `Theme: ${THEME_LABELS[t] || t} (Click to cycle themes)`;
  }

  updateIframeTheme(activeTheme);
}

function toggleTheme() {
  const currentIndex = THEMES.indexOf(State.themeMode || 'dark');
  const nextTheme = THEMES[(currentIndex + 1) % THEMES.length];
  setTheme(nextTheme);
  triggerHaptic(10);
}

function updateIframeTheme(activeTheme) {
  const frame = $('calc-frame');
  if (!frame) return;
  try {
    const doc = frame.contentWindow ? frame.contentWindow.document : null;
    if (doc && doc.documentElement) {
      doc.documentElement.setAttribute('data-theme', activeTheme);
    }
  } catch(e) {}
}

// ── AUTH ─────────────────────────────────────────────────
function initAuth() {
  const saved = sessionStorage.getItem('pmr-role');
  if (saved && AUTH[saved]) {
    State.role = saved;
    showApp();
  } else {
    $('login-screen').style.display = 'flex';
  }
}

function tryLogin() {
  const pw = $('login-pw').value.trim();
  let matched = null;
  for (const [role, cfg] of Object.entries(AUTH)) {
    if (cfg.password === pw) { matched = role; break; }
  }
  if (matched) {
    State.role = matched;
    sessionStorage.setItem('pmr-role', matched);
    $('login-screen').style.display = 'none';
    showApp();
  } else {
    $('login-error').textContent = 'Incorrect password';
    $('login-pw').value = '';
    $('login-pw').focus();
  }
}

function logout() {
  sessionStorage.removeItem('pmr-role');
  location.reload();
}

// ── APP INIT ─────────────────────────────────────────────
async function showApp() {
  // Update user indicator
  $('user-role-label').textContent = State.role === 'admin' ? 'Admin' : 'User';
  $('user-dot').style.background = State.role === 'admin' ? '#f5a623' : '#4caf50';

  // Admin-only elements
  document.querySelectorAll('.admin-only').forEach(el => {
    el.style.display = State.role === 'admin' ? '' : 'none';
  });

  // Load manifest
  try {
    const response = await fetch(MANIFEST_URL + '?v=' + Date.now());
    if (!response.ok) throw new Error(`HTTP ${response.status} while fetching manifest`);
    const text = await response.text();
    
    // Check if js-yaml library is loaded
    const yamlLib = window.jsyaml || window.jsYaml;
    if (!yamlLib) {
      throw new Error('js-yaml library not found.');
    }
    
    try {
      State.manifest = yamlLib.load(text);
    } catch (yamlErr) {
      throw new Error(`YAML Parse Error: ${yamlErr.message}`);
    }

    if (!State.manifest || !State.manifest.sections) {
      throw new Error('Invalid manifest: "sections" field missing');
    }

    buildNav();
    buildSearchIndex();
    initPinnedItems();
    initCommandPalette();
    initBottomDock();
    
    // Deep linking support
    const urlParams = new URLSearchParams(window.location.search);
    const sectionId = urlParams.get('section');
    const itemId = urlParams.get('item');

    if (sectionId && itemId) {
      openItemById(sectionId, itemId, false);
    } else if (sectionId) {
      openSection(sectionId, false);
    } else {
      showHome(false);
    }
  } catch(e) {
    console.error('Manifest load failed', e);
    $('content-area').innerHTML = `
      <div style="padding:20px; text-align:center;">
        <p class="empty-msg">Failed to load app manifest.</p>
        <p style="color:var(--text-muted); font-size:14px; margin-top:10px;">${e.message}</p>
        <button class="footer-btn" style="margin-top:20px; padding:8px 16px; background:var(--accent); border-radius:4px;" onclick="location.reload()">Retry</button>
      </div>
    `;
  }
}

// ── NAV BUILD ────────────────────────────────────────────
function buildNav(filter = '') {
  const nav = $('sidebar-nav');
  nav.innerHTML = '';
  const fl = filter.toLowerCase();

  for (const section of State.manifest.sections) {
    const items = section.items.filter(item => {
      if (State.role !== 'admin' && !item.visible) return false;
      if (!fl) return true;
      return item.title.toLowerCase().includes(fl) ||
             (item.tags || []).some(t => t.includes(fl));
    });
    if (!items.length) continue;

    const sec = document.createElement('div');
    sec.className = 'nav-section';
    sec.innerHTML = `
      <div class="nav-section-header" data-id="${section.id}">
        <span class="nav-section-icon">${section.icon}</span>
        <span>${section.title}</span>
        <span class="nav-section-chevron">▾</span>
      </div>
      <div class="nav-items"></div>
    `;
    const container = sec.querySelector('.nav-items');
    items.forEach(item => {
      const el = document.createElement('div');
      el.className = 'nav-item' + (!item.visible ? ' admin-only' : '');
      el.dataset.itemId = item.id;
      el.dataset.sectionId = section.id;
      el.innerHTML = `
        <span class="nav-item-type"></span>
        <span>${item.title}</span>
        ${!item.visible ? '<span style="margin-left:auto;font-size:10px;opacity:0.5">hidden</span>' : ''}
      `;
      el.addEventListener('click', () => openItem(section, item));
      container.appendChild(el);
    });

    sec.querySelector('.nav-section-header').addEventListener('click', () => {
      sec.classList.toggle('collapsed');
    });

    nav.appendChild(sec);
  }
}

// ── HAPTIC & PIN HELPER FUNCTIONS ────────────────────────
function triggerHaptic(duration = 10) {
  if ('vibrate' in navigator) {
    try { navigator.vibrate(duration); } catch(e) {}
  }
}

function initPinnedItems() {
  const saved = localStorage.getItem('pmr-pinned-items');
  if (saved) {
    try {
      State.pinnedItems = JSON.parse(saved);
    } catch(e) {
      State.pinnedItems = ['heparin', 'insulin-bb', 'cha2ds2-vasc', 'acls2025'];
    }
  } else {
    State.pinnedItems = ['heparin', 'insulin-bb', 'cha2ds2-vasc', 'acls2025'];
    savePinnedItems();
  }
  
  const savedRecent = localStorage.getItem('pmr-recent-views');
  if (savedRecent) {
    try { State.recentViews = JSON.parse(savedRecent); } catch(e) {}
  }
}

function savePinnedItems() {
  try {
    localStorage.setItem('pmr-pinned-items', JSON.stringify(State.pinnedItems));
  } catch(e) {}
}

function recordRecentView(itemId) {
  if (!itemId) return;
  State.recentViews = State.recentViews.filter(id => id !== itemId);
  State.recentViews.unshift(itemId);
  if (State.recentViews.length > 5) State.recentViews.pop();
  try {
    localStorage.setItem('pmr-recent-views', JSON.stringify(State.recentViews));
  } catch(e) {}
}

function isPinned(itemId) {
  return State.pinnedItems.includes(itemId);
}

function togglePin(itemId, event) {
  if (event) event.stopPropagation();
  triggerHaptic(15);
  if (isPinned(itemId)) {
    State.pinnedItems = State.pinnedItems.filter(id => id !== itemId);
  } else {
    if (State.pinnedItems.length >= 8) {
      alert('Maximum 8 items can be pinned to Fast Desk. Please unpin an item first.');
      return;
    }
    State.pinnedItems.push(itemId);
  }
  savePinnedItems();
  
  // Re-render if on quick desk
  if (State.activeTab === 'quick' && !State.currentItem) {
    renderQuickDesk();
  } else {
    document.querySelectorAll(`[data-pin-item="${itemId}"]`).forEach(btn => {
      btn.textContent = isPinned(itemId) ? '📌' : '📍';
      btn.title = isPinned(itemId) ? 'Unpin from Fast Desk' : 'Pin to Fast Desk';
    });
  }
}

function bindCardLongPress(element, itemId) {
  let touchTimer = null;
  let startX = 0;
  let startY = 0;

  element.addEventListener('touchstart', (e) => {
    if (e.touches.length !== 1) return;
    startX = e.touches[0].clientX;
    startY = e.touches[0].clientY;
    
    touchTimer = setTimeout(() => {
      triggerHaptic(20);
      togglePin(itemId);
    }, 500);
  }, { passive: true });

  element.addEventListener('touchmove', (e) => {
    if (!touchTimer) return;
    const moveX = e.touches[0].clientX;
    const moveY = e.touches[0].clientY;
    // Cancel long press if finger moved > 10px (fixes ISSUE-01 false triggers on scroll)
    if (Math.abs(moveX - startX) > 10 || Math.abs(moveY - startY) > 10) {
      clearTimeout(touchTimer);
      touchTimer = null;
    }
  }, { passive: true });

  element.addEventListener('touchend', () => {
    if (touchTimer) {
      clearTimeout(touchTimer);
      touchTimer = null;
    }
  });

  element.addEventListener('touchcancel', () => {
    if (touchTimer) {
      clearTimeout(touchTimer);
      touchTimer = null;
    }
  });

  // Desktop right-click contextmenu support
  element.addEventListener('contextmenu', (e) => {
    e.preventDefault();
    togglePin(itemId, e);
  });
}

// ── COMMAND PALETTE / SPOTLIGHT SEARCH ───────────────────
function buildSearchIndex() {
  if (!State.manifest || !State.manifest.sections) return;
  State.searchIndex = [];
  
  for (const section of State.manifest.sections) {
    for (const item of section.items) {
      if (State.role !== 'admin' && !item.visible) continue;
      State.searchIndex.push({
        id: item.id,
        sectionId: section.id,
        sectionTitle: section.title,
        sectionIcon: section.icon,
        title: item.title,
        type: item.type,
        file: item.file,
        tags: item.tags || [],
        searchText: `${item.title} ${section.title} ${item.type} ${(item.tags || []).join(' ')}`.toLowerCase()
      });
    }
  }
}

let cmdSelectedIndex = 0;
let cmdFilteredResults = [];

function initCommandPalette() {
  const overlay = $('cmdOverlay');
  const input = $('cmdInput');
  const searchBtn = $('cmdSearchBtn');
  const escBtn = $('cmdEscBtn');

  if (searchBtn) {
    searchBtn.addEventListener('click', () => {
      triggerHaptic(10);
      openCommandPalette();
    });
  }

  if (escBtn) {
    escBtn.addEventListener('click', closeCommandPalette);
  }

  if (overlay) {
    overlay.addEventListener('click', (e) => {
      if (e.target === overlay) closeCommandPalette();
    });
  }

  if (input) {
    input.addEventListener('input', () => {
      renderCommandResults(input.value.trim());
    });

    input.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowDown') {
        e.preventDefault();
        if (cmdFilteredResults.length) {
          cmdSelectedIndex = (cmdSelectedIndex + 1) % cmdFilteredResults.length;
          updateCommandSelection();
        }
      } else if (e.key === 'ArrowUp') {
        e.preventDefault();
        if (cmdFilteredResults.length) {
          cmdSelectedIndex = (cmdSelectedIndex - 1 + cmdFilteredResults.length) % cmdFilteredResults.length;
          updateCommandSelection();
        }
      } else if (e.key === 'Enter') {
        e.preventDefault();
        if (cmdFilteredResults[cmdSelectedIndex]) {
          const item = cmdFilteredResults[cmdSelectedIndex];
          openItemById(item.sectionId, item.id);
          closeCommandPalette();
        }
      } else if (e.key === 'Escape') {
        closeCommandPalette();
      }
    });
  }

  // Global hotkeys (Cmd/Ctrl + K, 1-4 for tabs, ESC)
  document.addEventListener('keydown', (e) => {
    const activeEl = document.activeElement;
    const isInput = activeEl && ['INPUT', 'TEXTAREA', 'SELECT'].includes(activeEl.tagName);

    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      toggleCommandPalette();
      return;
    }

    if (e.key === 'Escape' && overlay && overlay.classList.contains('open')) {
      closeCommandPalette();
      return;
    }

    if (!isInput && (!overlay || !overlay.classList.contains('open'))) {
      if (['1', '2', '3', '4'].includes(e.key)) {
        e.preventDefault();
        const tabMap = { '1': 'quick', '2': 'calcs', '3': 'library', '4': 'icd' };
        switchDockTab(tabMap[e.key]);
      }
    }
  });
}

function toggleCommandPalette() {
  const overlay = $('cmdOverlay');
  if (overlay && overlay.classList.contains('open')) {
    closeCommandPalette();
  } else {
    openCommandPalette();
  }
}

function openCommandPalette() {
  const overlay = $('cmdOverlay');
  const input = $('cmdInput');
  if (!overlay || !input) return;
  overlay.classList.add('open');
  overlay.setAttribute('aria-hidden', 'false');
  document.body.classList.add('modal-open');
  input.value = '';
  cmdSelectedIndex = 0;
  renderCommandResults('');
  setTimeout(() => input.focus(), 50);
}

function closeCommandPalette() {
  const overlay = $('cmdOverlay');
  if (!overlay) return;
  overlay.classList.remove('open');
  overlay.setAttribute('aria-hidden', 'true');
  document.body.classList.remove('modal-open');
}

function renderCommandResults(query) {
  const container = $('cmdResults');
  if (!container) return;
  const q = query.toLowerCase().trim();
  cmdSelectedIndex = 0;

  if (!q) {
    let recentItems = [];
    if (State.recentViews && State.recentViews.length) {
      recentItems = State.searchIndex.filter(i => State.recentViews.includes(i.id));
    }
    const pinnedItems = State.searchIndex.filter(i => State.pinnedItems.includes(i.id));
    
    cmdFilteredResults = [...recentItems, ...pinnedItems.filter(i => !recentItems.some(r => r.id === i.id))];

    if (!cmdFilteredResults.length) {
      cmdFilteredResults = State.searchIndex.slice(0, 6);
    }

    let html = '<div class="cmd-result-group-title">⚡ Quick Access & Recent</div>';
    html += cmdFilteredResults.map((item, idx) => `
      <div class="cmd-item ${idx === 0 ? 'selected' : ''}" data-idx="${idx}" onclick="openItemById('${item.sectionId}', '${item.id}'); closeCommandPalette();">
        <span class="cmd-item-icon">${item.sectionIcon}</span>
        <div class="cmd-item-info">
          <div class="cmd-item-title">${item.title}</div>
          <div class="cmd-item-tags">${item.sectionTitle}</div>
        </div>
        <span class="cmd-item-badge type-${item.type}">${item.type}</span>
      </div>
    `).join('');
    
    container.innerHTML = html;
    bindCmdItemClicks();
    return;
  }

  // Fast filter (< 50ms)
  cmdFilteredResults = State.searchIndex.filter(item => {
    return item.searchText.includes(q);
  });

  if (!cmdFilteredResults.length) {
    container.innerHTML = `<div class="cmd-empty-msg">No medical resources found for "${query}"</div>`;
    return;
  }

  let html = cmdFilteredResults.map((item, idx) => `
    <div class="cmd-item ${idx === 0 ? 'selected' : ''}" data-idx="${idx}" onclick="openItemById('${item.sectionId}', '${item.id}'); closeCommandPalette();">
      <span class="cmd-item-icon">${item.sectionIcon}</span>
      <div class="cmd-item-info">
        <div class="cmd-item-title">${highlight(item.title, q)}</div>
        <div class="cmd-item-tags">${item.sectionTitle} · ${(item.tags || []).map(t => '#' + t).join(' ')}</div>
      </div>
      <span class="cmd-item-badge type-${item.type}">${item.type}</span>
    </div>
  `).join('');

  container.innerHTML = html;
  bindCmdItemClicks();
}

function bindCmdItemClicks() {
  document.querySelectorAll('.cmd-item').forEach((el, idx) => {
    el.addEventListener('mouseenter', () => {
      cmdSelectedIndex = idx;
      updateCommandSelection();
    });
  });
}

function updateCommandSelection() {
  const items = document.querySelectorAll('.cmd-item');
  items.forEach((el, idx) => {
    if (idx === cmdSelectedIndex) {
      el.classList.add('selected');
      el.scrollIntoView({ block: 'nearest' });
    } else {
      el.classList.remove('selected');
    }
  });
}

// ── BOTTOM DOCK NAVIGATION ───────────────────────────────
function initBottomDock() {
  const dock = $('bottom-dock');
  if (!dock) return;

  dock.querySelectorAll('.dock-item').forEach(btn => {
    btn.addEventListener('click', () => {
      const tab = btn.dataset.tab;
      if (tab) switchDockTab(tab);
    });
  });

  // Swipe gesture navigation on #content-area
  const contentArea = $('content-area');
  if (!contentArea) return;

  let touchStartX = 0;
  let touchStartY = 0;

  contentArea.addEventListener('touchstart', (e) => {
    if (e.touches.length !== 1) return;
    touchStartX = e.touches[0].clientX;
    touchStartY = e.touches[0].clientY;
  }, { passive: true });

  contentArea.addEventListener('touchend', (e) => {
    if (!touchStartX || !touchStartY) return;
    const touchEndX = e.changedTouches[0].clientX;
    const touchEndY = e.changedTouches[0].clientY;
    const dx = touchEndX - touchStartX;
    const dy = touchEndY - touchStartY;

    // Edge check: ignore if touch started near screen edges (< 20px) to allow native browser navigation
    if (touchStartX < 20 || touchStartX > window.innerWidth - 20) return;

    if (Math.abs(dx) > 70 && Math.abs(dx) > 2 * Math.abs(dy)) {
      const tabs = ['quick', 'calcs', 'library', 'icd'];
      const currentIndex = tabs.indexOf(State.activeTab);
      if (dx < 0 && currentIndex < tabs.length - 1) {
        switchDockTab(tabs[currentIndex + 1]);
      } else if (dx > 0 && currentIndex > 0) {
        switchDockTab(tabs[currentIndex - 1]);
      }
    }
    touchStartX = 0;
    touchStartY = 0;
  }, { passive: true });
}

function switchDockTab(tabId) {
  triggerHaptic(10);
  State.activeTab = tabId;
  updateDockUI(tabId);

  if (tabId === 'quick') {
    showHome();
  } else if (tabId === 'calcs') {
    renderCombinedHub(['calculators', 'scales'], 'Calculators & Scales');
  } else if (tabId === 'library') {
    renderCombinedHub(['references', 'protocols', 'cheatsheets'], 'Clinical Library');
  } else if (tabId === 'icd') {
    openSection('icd');
  }
}

function updateDockUI(tabId) {
  document.querySelectorAll('.dock-item').forEach(btn => {
    btn.classList.toggle('active', btn.dataset.tab === tabId);
  });
}

// ── QUICK DESK / PINNED CARDS RENDER ──────────────────────
function renderQuickDesk() {
  if (!State.manifest) return;
  State.activeTab = 'quick';
  State.currentItem = null;
  updateDockUI('quick');

  const area = $('content-area');
  const now = new Date();
  const hour = now.getHours();
  const greeting = hour < 12 ? 'Good morning' : hour < 18 ? 'Good afternoon' : 'Good evening';

  const pinnedList = [];
  for (const pId of State.pinnedItems) {
    for (const section of State.manifest.sections) {
      const item = section.items.find(i => i.id === pId);
      if (item && (State.role === 'admin' || item.visible)) {
        pinnedList.push({ item, section });
        break;
      }
    }
  }

  let pinnedHtml = '';
  if (pinnedList.length) {
    pinnedHtml = pinnedList.map(({ item, section }) => `
      <div class="card-pinned" data-item-id="${item.id}" onclick="openItemById('${section.id}', '${item.id}')">
        <div class="card-pinned-top">
          <div class="card-pinned-title">${item.title}</div>
          <button class="pin-btn" data-pin-item="${item.id}" onclick="togglePin('${item.id}', event)" title="Unpin from Fast Desk">📌</button>
        </div>
        <div class="card-pinned-bottom">
          <span class="page-type-badge type-${item.type}">${item.type}</span>
          <span class="pinned-hint">Long press / Right click to unpin</span>
        </div>
      </div>
    `).join('');
  } else {
    pinnedHtml = `
      <div class="pinned-empty-msg" style="grid-column: 1/-1; text-align:center; padding: 30px 16px; background:var(--bg-panel); border:1px dashed var(--border); border-radius:12px;">
        <p style="font-size:15px; font-weight:600; margin-bottom:6px;">No Emergency Cards Pinned Yet</p>
        <p style="font-size:13px; color:var(--text-muted); margin-bottom:14px;">Long press any calculator or protocol to pin it here for 1-tap access.</p>
      </div>
    `;
  }

  let categoryCards = '';
  for (const section of State.manifest.sections) {
    const visibleItems = section.items.filter(i => State.role === 'admin' || i.visible);
    if (!visibleItems.length) continue;
    categoryCards += `
      <div class="home-card" onclick="openSection('${section.id}')">
        <div class="home-card-icon">${section.icon}</div>
        <div class="home-card-title">${section.title}</div>
        <div class="home-card-count">${visibleItems.length} item${visibleItems.length !== 1 ? 's' : ''}</div>
      </div>
    `;
  }

  area.innerHTML = `
    <div id="quick-desk">
      <div class="quick-desk-header">
        <div>
          <div class="quick-desk-title">⚡ Fast Desk <span style="font-size:12px; font-weight:normal; opacity:0.6;">(Pinned Essentials)</span></div>
          <div class="quick-desk-subtitle">${greeting} · Emergency ICU & Cardiac Surgery Workspace</div>
        </div>
      </div>

      <div class="pinned-grid">${pinnedHtml}</div>

      <div style="margin: 28px 0 14px; font-size:16px; font-weight:600; color:var(--text);">All Categories</div>
      <div class="home-grid">${categoryCards}</div>
    </div>
  `;

  document.querySelectorAll('.card-pinned').forEach(card => {
    const itemId = card.dataset.itemId;
    if (itemId) bindCardLongPress(card, itemId);
  });
}

function renderCombinedHub(sectionIds, hubTitle) {
  if (!State.manifest) return;
  State.currentItem = null;
  const area = $('content-area');
  
  $('page-breadcrumb').innerHTML = `<span class="bc-link" onclick="showHome()">Home</span>`;
  $('page-title-bar').textContent = hubTitle;

  let hubHtml = '';
  for (const secId of sectionIds) {
    const section = State.manifest.sections.find(s => s.id === secId);
    if (!section) continue;
    const visibleItems = section.items.filter(i => State.role === 'admin' || i.visible);
    if (!visibleItems.length) continue;

    hubHtml += `
      <div style="margin-bottom:24px;">
        <div style="display:flex; align-items:center; gap:8px; font-size:17px; font-weight:600; margin-bottom:12px; color:var(--accent);">
          <span>${section.icon}</span>
          <span>${section.title}</span>
        </div>
        <div class="index-grid">
          ${visibleItems.map((item, idx) => `
            <div class="index-card ic-${item.type} v-${idx % 5}" data-item-id="${item.id}" onclick="openItemById('${section.id}', '${item.id}')">
              <div class="index-card-title">${item.title}</div>
              <div class="index-card-tags">
                <span class="page-type-badge type-${item.type}">${item.type}</span>
                <button class="pin-btn" data-pin-item="${item.id}" onclick="togglePin('${item.id}', event)" title="${isPinned(item.id) ? 'Unpin' : 'Pin to Fast Desk'}">${isPinned(item.id) ? '📌' : '📍'}</button>
              </div>
            </div>
          `).join('')}
        </div>
      </div>
    `;
  }

  area.innerHTML = `<div id="section-index">${hubHtml}</div>`;

  document.querySelectorAll('.index-card').forEach(card => {
    const itemId = card.dataset.itemId;
    if (itemId) bindCardLongPress(card, itemId);
  });
}

// ── ROUTING ──────────────────────────────────────────────
function updateUrl(params) {
  const url = new URL(window.location);
  if (params.view === 'home') {
    url.search = '';
  } else if (params.view === 'section') {
    url.searchParams.set('section', params.id);
    url.searchParams.delete('item');
  } else if (params.view === 'item') {
    url.searchParams.set('section', params.sectionId);
    url.searchParams.set('item', params.itemId);
  }
  window.history.pushState(params, '', url);
}

window.addEventListener('popstate', (event) => {
  const state = event.state;
  if (!state || state.view === 'home') {
    showHome(false);
  } else if (state.view === 'section') {
    openSection(state.id, false);
  } else if (state.view === 'item') {
    openItemById(state.sectionId, state.itemId, false);
  }
});

function openItem(section, item, push = true) {
  State.currentItem = item;
  recordRecentView(item.id);
  if (push) updateUrl({ view: 'item', sectionId: section.id, itemId: item.id });

  // Update active nav
  document.querySelectorAll('.nav-item').forEach(el => {
    el.classList.toggle('active', el.dataset.itemId === item.id);
  });

  // Breadcrumb - cleaner look
  $('page-breadcrumb').innerHTML = `
    <span class="bc-link" onclick="showHome()">Home</span>
    <span class="bc-sep">/</span>
    <span class="bc-link" onclick="openSection('${section.id}')">${section.title}</span>
  `;
  $('page-title-bar').textContent = item.title;

  // Close mobile sidebar
  $('sidebar').classList.remove('open');
  $('overlay').classList.remove('visible');

  // Sync dock UI active state
  if (['calculators', 'scales'].includes(section.id)) {
    updateDockUI('calcs');
  } else if (['references', 'protocols', 'cheatsheets'].includes(section.id)) {
    updateDockUI('library');
  } else if (section.id === 'icd') {
    updateDockUI('icd');
  }

  // Render
  const area = $('content-area');
  if (item.type === 'calculator' || item.file.endsWith('.html')) {
    renderHTML(item, area);
  } else if (item.type === 'icd') {
    renderICD(item, area);
  } else {
    renderMarkdown(item, area, section);
  }

  // Add pin button to page header
  setTimeout(() => {
    const pageHeader = area.querySelector('.page-header');
    if (pageHeader && !pageHeader.querySelector('#page-header-pin')) {
      const pinBtn = document.createElement('button');
      pinBtn.className = 'pin-btn';
      pinBtn.id = 'page-header-pin';
      pinBtn.dataset.pinItem = item.id;
      pinBtn.style.fontSize = '18px';
      pinBtn.style.marginRight = '10px';
      pinBtn.textContent = isPinned(item.id) ? '📌' : '📍';
      pinBtn.title = isPinned(item.id) ? 'Unpin from Fast Desk' : 'Pin to Fast Desk';
      pinBtn.addEventListener('click', (e) => togglePin(item.id, e));
      pageHeader.insertBefore(pinBtn, pageHeader.firstChild);
    }
  }, 50);

  area.scrollTo(0, 0);
}

function showHome(push = true) {
  if (push) updateUrl({ view: 'home' });
  document.querySelectorAll('.nav-item').forEach(el => el.classList.remove('active'));
  $('page-breadcrumb').innerHTML = '';
  $('page-title-bar').textContent = 'CS Helper';
  renderQuickDesk();
}

// ── RENDER: HOME ─────────────────────────────────────────
function renderHome() {
  if (!State.manifest) return;
  const area = $('content-area');
  const now = new Date();
  const hour = now.getHours();
  const greeting = hour < 12 ? 'Good morning' : hour < 18 ? 'Good afternoon' : 'Good evening';

  let cards = '';
  for (const section of State.manifest.sections) {
    const visibleItems = section.items.filter(i => State.role === 'admin' || i.visible);
    if (!visibleItems.length) continue;
    cards += `
      <div class="home-card" onclick="openSection('${section.id}')">
        <div class="home-card-icon">${section.icon}</div>
        <div class="home-card-title">${section.title}</div>
        <div class="home-card-count">${visibleItems.length} item${visibleItems.length !== 1 ? 's' : ''}</div>
      </div>
    `;
  }

  area.innerHTML = `
    <div id="home-screen">
      <div id="home-greeting">
        <h1>${greeting}</h1>
        <p>Cardiac Surgery Pocket Reference · ${now.toLocaleDateString('en-GB', {weekday:'long', day:'numeric', month:'long', year:'numeric'})}</p>
      </div>
      <div class="home-grid">${cards}</div>
    </div>
  `;
}

function openSection(sectionId, push = true) {
  const section = State.manifest.sections.find(s => s.id === sectionId);
  if (!section) return;
  if (push) updateUrl({ view: 'section', id: sectionId });

  if (['calculators', 'scales'].includes(sectionId)) {
    updateDockUI('calcs');
  } else if (['references', 'protocols', 'cheatsheets'].includes(sectionId)) {
    updateDockUI('library');
  } else if (sectionId === 'icd') {
    updateDockUI('icd');
  }

  renderSectionIndex(section);
}

function renderSectionIndex(section) {
  State.currentItem = null;
  const area = $('content-area');
  const visibleItems = section.items.filter(i => State.role === 'admin' || i.visible);

  // Update active nav (clear)
  document.querySelectorAll('.nav-item').forEach(el => el.classList.remove('active'));

  $('page-breadcrumb').innerHTML = `
    <span class="bc-link" onclick="showHome()">Home</span>
  `;
  $('page-title-bar').textContent = section.title;

  let listHtml = '';
  visibleItems.forEach((item, index) => {
    const variant = index % 5;
    listHtml += `
      <div class="index-card ic-${item.type} v-${variant}" onclick="openItemById('${section.id}', '${item.id}')">
        <div class="index-card-title">${item.title}</div>
        <div class="index-card-tags">
          <span class="page-type-badge type-${item.type}">${item.type}</span>
          ${(item.tags || []).map(t => `<span class="tag">#${t}</span>`).join(' ')}
        </div>
      </div>
    `;
  });

  area.innerHTML = `
    <div id="section-index">
      <div class="index-grid">${listHtml}</div>
    </div>
  `;
}

function openItemById(sectionId, itemId, push = true) {
  const section = State.manifest.sections.find(s => s.id === sectionId);
  const item = section?.items.find(i => i.id === itemId);
  if (section && item) openItem(section, item, push);
}

// ── RENDER: MARKDOWN ─────────────────────────────────────
async function renderMarkdown(item, area, section) {
  area.innerHTML = '<p class="loading-msg">Loading…</p>';
  try {
    const text = await fetch(resolvePath(item.file) + '?v=' + Date.now()).then(r => {
      if (!r.ok) throw new Error(r.status);
      return r.text();
    });
    const html = marked.parse(text);
    const responsiveHtml = html.replace(/<table>/g, '<div class="table-wrapper"><table>').replace(/<\/table>/g, '</table></div>');
    area.innerHTML = `
      <div id="page-view">
        <div class="page-header">
          <div>
            <span class="page-type-badge type-${item.type}">${item.type}</span>
          </div>
          <div style="flex:1"></div>
          ${State.role === 'admin' ? `<a href="redact.html?file=${encodeURIComponent(item.file)}" target="_blank" id="redact-link">✏️ Edit</a>` : ''}
        </div>
        <div class="md-body">${responsiveHtml}</div>
      </div>
    `;
  } catch(e) {
    console.error('Error loading markdown:', e, 'Path:', resolvePath(item.file));
    area.innerHTML = `<p class="empty-msg">Content not yet available.<br><small style="opacity:0.5">${item.file}</small><br><small style="opacity:0.3; font-size: 10px">${e.message || e}</small></p>`;
  }
}

// ── RENDER: HTML (Iframe) ─────────────────────────────
function renderHTML(item, area) {
  area.innerHTML = `
    <div id="page-view" class="wide">
      <div class="page-header" style="margin-bottom: 8px;">
        <span class="page-type-badge type-${item.type}">${item.type}</span>
        ${State.role === 'admin' ? `<a href="redact.html?file=${encodeURIComponent(item.file)}" target="_blank" id="redact-link" style="margin-left:auto">✏️ Edit</a>` : ''}
      </div>
      <iframe id="calc-frame" src="${resolvePath(item.file)}" title="${item.title}" style="opacity:0; transition:opacity 0.2s;"></iframe>
    </div>
  `;

  const frame = $('calc-frame');
  frame.onload = () => {
    try {
      const doc = frame.contentWindow.document;
      const activeTheme = document.documentElement.getAttribute('data-theme') || 'dark';
      doc.documentElement.setAttribute('data-theme', activeTheme);

      let style = doc.getElementById('cs-tokens-injected');
      if (!style) {
        style = doc.createElement('style');
        style.id = 'cs-tokens-injected';
        doc.head.appendChild(style);
      }

      style.textContent = `
        :root, [data-theme="light"] {
          --bg-primary: #f8fafc; --bg-surface: #ffffff; --bg-card: #f1f5f9; --bg-hover: #eef0f5;
          --text-primary: #0f172a; --text-secondary: #475569; --text-muted: #6b7a99;
          --accent-color: #2563eb; --accent-light: #e8effe; --accent-dim: #1d4ed8;
          --border-color: #e2e8f0; --table-header-bg: #f8fafc; --table-stripe-bg: #f8fafc;
          --bg: #f8fafc; --bg-panel: #ffffff; --text: #0f172a; --text-muted: #6b7a99; --accent: #2563eb; --border: #e2e8f0;
        }
        [data-theme="dark"] {
          --bg-primary: #0f1117; --bg-surface: #181c27; --bg-card: #252b3d; --bg-hover: #1e2233;
          --text-primary: #f8fafc; --text-secondary: #94a3b8; --text-muted: #6b7a99;
          --accent-color: #3b82f6; --accent-light: #1a2a4a; --accent-dim: #2563eb;
          --border-color: #252b3d; --table-header-bg: #0f172a; --table-stripe-bg: #1e293b;
          --bg: #0f1117; --bg-panel: #181c27; --text: #f8fafc; --text-muted: #6b7a99; --accent: #3b82f6; --border: #252b3d;
        }
        [data-theme="oled"] {
          --bg-primary: #000000; --bg-surface: #0a0a0a; --bg-card: #121212; --bg-hover: #181818;
          --text-primary: #ffffff; --text-secondary: #a1a1aa; --text-muted: #71717a;
          --accent-color: #60a5fa; --accent-light: #0d1e3a; --accent-dim: #3b82f6;
          --border-color: #27272a; --table-header-bg: #050505; --table-stripe-bg: #0d0d0d;
          --bg: #000000; --bg-panel: #0a0a0a; --text: #ffffff; --text-muted: #71717a; --accent: #60a5fa; --border: #27272a;
        }

        body { 
          background: var(--bg-primary) !important; 
          color: var(--text-primary) !important; 
          font-family: 'IBM Plex Sans', system-ui, sans-serif !important; 
          line-height: 1.6 !important;
          padding: 0 !important; 
          margin: 0 !important; 
        }

        /* Auto-fit containers */
        [class*="-container"], .acls-container, .container { 
          max-width: 100% !important; 
          margin: 0 auto !important; 
          border-radius: 0 !important; 
          box-shadow: none !important; 
          width: 100% !important; 
          background: transparent !important;
        }
        .content { padding: 20px !important; }

        /* Universal Cards & Input styling */
        .card, .panel, .box, [class*="card"] {
          background: var(--bg-surface) !important;
          border-color: var(--border-color) !important;
          color: var(--text-primary) !important;
          border-radius: 12px !important;
        }
        input, select, textarea {
          background: var(--bg-surface) !important;
          color: var(--text-primary) !important;
          border-color: var(--border-color) !important;
          border-radius: 8px !important;
        }

        /* Universal Table Standardization */
        table { 
          width: 100% !important; 
          border-collapse: separate !important;
          border-spacing: 0 !important;
          background: var(--bg-surface) !important;
          border: 1px solid var(--border-color) !important;
          border-radius: 12px !important;
          overflow: hidden !important;
          margin-bottom: 1rem !important;
          display: table !important;
        }
        th {
          background: var(--table-header-bg) !important;
          color: var(--text-primary) !important;
          font-weight: 600 !important;
          padding: 12px 16px !important;
          border-bottom: 1px solid var(--border-color) !important;
          text-align: left !important;
        }
        td {
          color: var(--text-secondary) !important;
          padding: 12px 16px !important;
          border-bottom: 1px solid var(--border-color) !important;
        }
        tr:nth-child(even) { background: var(--table-stripe-bg) !important; }
        tr:last-child td { border-bottom: none !important; }

        /* Mobile Responsive Touch & Screen bounds */
        @media (max-width: 720px) {
          .content { padding: 12px !important; }
          .header { padding: 16px !important; }
          .header h1 { font-size: 20px !important; }
          .grid-main, .grid-2col, .card-grid { flex-direction: column !important; display: flex !important; }
          .input-panel, .result-panel { min-width: 0 !important; width: 100% !important; }
          th, td { padding: 8px 10px !important; font-size: 13px !important; }
        }
      `;

      // Auto-resize handler
      const updateHeight = () => {
        const height = doc.documentElement.scrollHeight;
        frame.style.height = height + 'px';
      };
      
      updateHeight();
      frame.style.opacity = '1';

      // Watch for content changes
      const observer = new ResizeObserver(updateHeight);
      observer.observe(doc.body);
    } catch(e) {
      console.warn('Seamless mode failed:', e);
      frame.style.height = '80vh';
      frame.style.opacity = '1';
    }
  };
}

// ── RENDER: ICD ──────────────────────────────────────────
async function renderICD(item, area) {
  area.innerHTML = '<p class="loading-msg">Loading codes…</p>';
  let data;
  try {
    data = await fetch(resolvePath(item.file) + '?v=' + Date.now()).then(r => r.json());
  } catch(e) {
    area.innerHTML = '<p class="empty-msg">ICD database not yet available.</p>';
    return;
  }

  area.innerHTML = `
    <div id="icd-view">
      <div class="page-header">
        <span class="page-type-badge type-icd">ICD-9</span>
        <h2 style="font-size:18px;font-weight:600;margin:0">${item.title}</h2>
        ${State.role === 'admin' ? `<a href="redact.html?file=${encodeURIComponent(item.file)}" target="_blank" id="redact-link" style="margin-left:auto">✏️ Edit</a>` : ''}
      </div>
      <div id="icd-search-bar">
        <input id="icd-search-input" type="text" placeholder="Search code or description…" autocomplete="off">
      </div>
      <div class="icd-results" id="icd-results"></div>
    </div>
  `;

  const input = $('icd-search-input');
  renderICDResults(data, '');
  input.addEventListener('input', () => renderICDResults(data, input.value));
  input.focus();
}

function renderICDResults(data, query) {
  const container = $('icd-results');
  const q = query.toLowerCase().trim();
  let html = '';

  for (const category of data.categories) {
    const items = category.items.filter(item =>
      !q || item.code.toLowerCase().includes(q) || item.description.toLowerCase().includes(q)
    );
    if (!items.length) continue;
    html += `<div class="icd-category-header">${category.name}</div>`;
    for (const item of items) {
      const code = q ? highlight(item.code, q) : item.code;
      const desc = q ? highlight(item.description, q) : item.description;
      html += `<div class="icd-item"><span class="icd-code">${code}</span><span class="icd-desc">${desc}</span></div>`;
    }
  }

  if (!html) {
    html = `<div class="icd-no-results">No codes found for "${query}"</div>`;
  }
  container.innerHTML = html;
}

function highlight(text, q) {
  const re = new RegExp(`(${q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')})`, 'gi');
  return text.replace(re, '<mark>$1</mark>');
}

// ── SIDEBAR SEARCH ───────────────────────────────────────
$('sidebar-search').addEventListener('input', e => {
  buildNav(e.target.value.trim());
});

// ── MOBILE SIDEBAR ───────────────────────────────────────
$('menu-toggle').addEventListener('click', () => {
  $('sidebar').classList.add('open');
  $('overlay').classList.add('visible');
});
$('overlay').addEventListener('click', () => {
  $('sidebar').classList.remove('open');
  $('overlay').classList.remove('visible');
});

// ── LOGIN ────────────────────────────────────────────────
$('login-btn').addEventListener('click', tryLogin);
$('login-pw').addEventListener('keydown', e => { if (e.key === 'Enter') tryLogin(); });

// ── THEME ────────────────────────────────────────────────
$('theme-toggle').addEventListener('click', toggleTheme);

// ── BOOT ─────────────────────────────────────────────────
initTheme();
initAuth();

// PWA service worker
if ('serviceWorker' in navigator) {
  window.addEventListener('load', () => {
    navigator.serviceWorker.register('./sw.js').then(reg => {
      reg.onupdatefound = () => {
        const installingWorker = reg.installing;
        installingWorker.onstatechange = () => {
          if (installingWorker.state === 'installed' && navigator.serviceWorker.controller) {
            // New content is available, but wait for user to refresh
            console.log('New content is available; please refresh.');
            if (confirm('New version available! Refresh now?')) {
              location.reload();
            }
          }
        };
      };
    }).catch(() => {});
  });
}