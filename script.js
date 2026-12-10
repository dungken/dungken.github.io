import { translations } from './translations.js';

const $  = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ------------------------------------------------------------------
   PROJECT DETAIL DATA
------------------------------------------------------------------ */
const PROJECTS = {
  cv: {
    nameKey: 'proj_cv_name', tagKey: 'proj_cv_tag', bodyKey: 'proj_cv_desc',
    tags: ['Python 3.12', 'FastAPI', 'PostgreSQL', 'React 19', 'TypeScript', 'AHP / WSM', 'LLM extraction', 'Docker'],
    gallery: [
      ['assets/shot-cv-advisor.webp',   'AI Career Advisor — biểu đồ radar 8 chiều và đàm thoại phân tích điểm số'],
      ['assets/shot-cv-market.webp',    'Market Intelligence — Skill Premium Index theo mức lương'],
      ['assets/shot-cv-jdcleaner.webp', 'JD Cleaner — đối chiếu dữ liệu gốc với kết quả tái phân tích']
    ],
    links: [
      ['https://cv-assistant-7yr.pages.dev/', 'i-globe',  'proj_live',  'btn-primary'],
      ['https://github.com/dungken/cv-assistant', 'i-github', 'proj_code', 'btn-outline']
    ]
  },
  jp: {
    nameKey: 'proj_jp_name', tagKey: 'proj_jp_tag', bodyKey: 'proj_jp_desc',
    tags: ['React', 'Vite', 'PWA', 'Python', 'Spaced repetition', 'IndexedDB'],
    gallery: [['assets/cover-jp.webp', 'DungKen Nihongo — trang chủ và bài kiểm tra từ vựng']],
    links: [['https://dunghoctiengnhat.com', 'i-globe', 'proj_live', 'btn-primary']]
  },
  sst: {
    nameKey: 'proj_sst_name', tagKey: 'proj_sst_tag', bodyKey: 'proj_sst_desc',
    tags: ['.NET 9', 'EF Core', 'SQL Server', 'CQRS / MediatR', 'Vue 3', 'Flutter', 'SignalR', 'SQLite', 'NUnit'],
    gallery: [
      ['assets/cover-sst.webp',    'Bảng điều khiển quản trị — thống kê giải đấu và người dùng'],
      ['assets/shot-sst-live.webp',    'Live TV View — theo dõi 4 bàn thi đấu cùng lúc'],
      ['assets/shot-sst-bracket.webp', 'Sơ đồ nhánh thi đấu, bốc thăm thủ công và xuất PDF'],
      ['assets/shot-sst-tablet-in-match.webp',  'App tablet chấm điểm trong trận'],
      ['assets/shot-sst-tablet-match-end.webp', 'App tablet — màn kết thúc trận'],
      ['assets/shot-sst-tablet-match-list.webp', 'App tablet — danh sách trận đồng bộ từ server'],
      ['assets/shot-sst-tablet-idle.webp', 'App tablet — bàn chưa chơi, hiển thị giá và giờ']
    ],
    links: []
  },
  ueh: {
    nameKey: 'proj_ueh_name', tagKey: 'proj_ueh_tag', bodyKey: 'proj_ueh_desc',
    tags: ['.NET 9', 'ASP.NET Core', 'EF Core', 'SQL Server', 'CQRS / MediatR', 'FluentValidation', 'jQuery'],
    gallery: [['assets/cover-ueh.webp', 'Cổng thông tin việc làm UEH']],
    links: [['https://vieclam.ueh.edu.vn/', 'i-globe', 'proj_live', 'btn-primary']]
  }
};

/* ------------------------------------------------------------------
   i18n
------------------------------------------------------------------ */
const SUPPORTED = ['vi', 'en', 'ja'];
const HTML_LANG = { vi: 'vi', en: 'en', ja: 'ja' };

/* Japanese is the deliberate default: this portfolio is aimed first at
   Japanese clients and employers. A stored choice always wins. */
const DEFAULT_LANG = 'ja';
const stored = localStorage.getItem('lang');
let lang = SUPPORTED.includes(stored) ? stored : DEFAULT_LANG;

const t = key => (translations[lang] && translations[lang][key]) ?? '';

function applyLang() {
  const dict = translations[lang];
  $$('[data-i18n]').forEach(el => {
    const v = dict[el.dataset.i18n];
    if (v != null && v !== '') el.textContent = v;
  });
  document.documentElement.lang = HTML_LANG[lang];
  $$('#lang-switch button').forEach(b =>
    b.setAttribute('aria-pressed', String(b.dataset.lang === lang)));
  // the CV exists in all three languages; serve the one being read
  $('#cv-link')?.setAttribute('href', `CV_HaVanDung_${lang.toUpperCase()}.pdf`);
  $('#to-top')?.setAttribute('aria-label', t('back_to_top'));
  $$('.modal-x').forEach(b => b.setAttribute('aria-label', t('modal_close')));
}

$('#lang-switch')?.addEventListener('click', e => {
  const btn = e.target.closest('button[data-lang]');
  if (!btn || btn.dataset.lang === lang) return;
  lang = btn.dataset.lang;
  localStorage.setItem('lang', lang);
  applyLang();
  applyTheme();
  if (!$('#detail-modal').hidden) renderDetail($('#detail-modal').dataset.project);
});

applyLang();

/* ------------------------------------------------------------------
   THEME — dark / light / system, cycled by one button.
   "system" is resolved here so the stylesheet only ever sees an explicit
   data-theme value and never has to duplicate rules in a media query.
------------------------------------------------------------------ */
const THEMES = ['dark', 'light', 'system'];
const THEME_ICON = { dark: '#i-moon', light: '#i-sun', system: '#i-monitor' };
const THEME_LABEL = {
  vi: { dark: 'Giao diện tối', light: 'Giao diện sáng', system: 'Theo hệ thống' },
  en: { dark: 'Dark theme', light: 'Light theme', system: 'Match system' },
  ja: { dark: 'ダークテーマ', light: 'ライトテーマ', system: 'システムに合わせる' }
};
const systemDark = window.matchMedia('(prefers-color-scheme: dark)');
const DEFAULT_THEME = 'light';
let themePref = localStorage.getItem('theme');
if (!THEMES.includes(themePref)) themePref = DEFAULT_THEME;

function applyTheme() {
  const resolved = themePref === 'system' ? (systemDark.matches ? 'dark' : 'light') : themePref;
  document.documentElement.dataset.theme = resolved;
  document.querySelector('meta[name="theme-color"]')
    ?.setAttribute('content', resolved === 'dark' ? '#070A12' : '#F6F8FC');
  $('#theme-icon')?.setAttribute('href', THEME_ICON[themePref]);
  const btn = $('#theme-toggle');
  if (btn) {
    const label = (THEME_LABEL[lang] ?? THEME_LABEL.en)[themePref];
    btn.setAttribute('aria-label', label);
    btn.setAttribute('title', label);
  }
}
$('#theme-toggle')?.addEventListener('click', () => {
  themePref = THEMES[(THEMES.indexOf(themePref) + 1) % THEMES.length];
  localStorage.setItem('theme', themePref);
  applyTheme();
});
systemDark.addEventListener('change', () => { if (themePref === 'system') applyTheme(); });
applyTheme();

/* ------------------------------------------------------------------
   SCROLL REVEAL  (lazy: elements animate in as they enter the viewport)
------------------------------------------------------------------ */
const revealTargets = $$('.reveal');
if (reduceMotion) {
  revealTargets.forEach(el => el.classList.add('is-in'));
} else {
  const io = new IntersectionObserver((entries, obs) => {
    entries.forEach(entry => {
      if (!entry.isIntersecting) return;
      const siblings = [...(entry.target.parentElement?.children ?? [])].filter(n => n.classList.contains('reveal'));
      const idx = Math.max(0, siblings.indexOf(entry.target));
      entry.target.style.transitionDelay = `${Math.min(idx, 6) * 70}ms`;
      entry.target.classList.add('is-in');
      obs.unobserve(entry.target);
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -60px 0px' });
  revealTargets.forEach(el => io.observe(el));
}

/* ------------------------------------------------------------------
   HEADER · SCROLL PROGRESS · SCROLLSPY · BACK TO TOP
------------------------------------------------------------------ */
const header   = $('#site-header');
const progress = $('#scroll-progress');
const toTop    = $('#to-top');
const navLinkMap = new Map(
  $$('.nav-links a[href^="#"]').map(a => [a.getAttribute('href').slice(1), a])
);
const sections = [...navLinkMap.keys()].map(id => document.getElementById(id)).filter(Boolean);

let ticking = false;
function onScroll() {
  const y = window.scrollY;
  header?.classList.toggle('is-stuck', y > 20);

  const max = document.documentElement.scrollHeight - window.innerHeight;
  if (progress) progress.style.transform = `scaleX(${max > 0 ? y / max : 0})`;

  if (toTop) toTop.hidden = y < 600;

  const line = y + window.innerHeight * 0.3;
  let current = null;
  for (const sec of sections) {
    if (sec.offsetTop <= line) current = sec.id;
  }
  navLinkMap.forEach((a, id) => a.classList.toggle('is-active', id === current));
  ticking = false;
}
window.addEventListener('scroll', () => {
  if (!ticking) { ticking = true; requestAnimationFrame(onScroll); }
}, { passive: true });
onScroll();

toTop?.addEventListener('click', () => {
  window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
});

/* ------------------------------------------------------------------
   MOBILE MENU
------------------------------------------------------------------ */
const menuBtn = $('#menu-toggle');
const navList = $('#nav-links');
const scrim   = $('#nav-scrim');

function setMenu(open) {
  navList?.classList.toggle('is-open', open);
  menuBtn?.setAttribute('aria-expanded', String(open));
  if (scrim) scrim.hidden = !open;
  const use = menuBtn?.querySelector('use');
  if (use) use.setAttribute('href', open ? '#i-x' : '#i-menu');
  document.body.classList.toggle('is-locked', open);
}
menuBtn?.addEventListener('click', () => setMenu(!navList.classList.contains('is-open')));
scrim?.addEventListener('click', () => setMenu(false));
navList?.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });

/* ------------------------------------------------------------------
   OVERLAYS (shared open/close, focus trap, Esc)
------------------------------------------------------------------ */
const FOCUSABLE = 'a[href], button:not([disabled]), input, [tabindex]:not([tabindex="-1"])';
let lastFocused = null;

function openOverlay(el) {
  lastFocused = document.activeElement;
  el.hidden = false;
  document.body.classList.add('is-locked');
  (el.querySelector(FOCUSABLE) ?? el).focus?.();
}
function closeOverlay(el) {
  el.hidden = true;
  if (!$$('.modal').some(m => !m.hidden)) document.body.classList.remove('is-locked');
  lastFocused?.focus?.();
}
function trap(el, e) {
  if (e.key !== 'Tab') return;
  const items = $$(FOCUSABLE, el).filter(n => n.offsetParent !== null);
  if (!items.length) return;
  const first = items[0], last = items[items.length - 1];
  if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
  else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
}

document.addEventListener('keydown', e => {
  const open = $$('.modal').find(m => !m.hidden);
  if (open) {
    if (e.key === 'Escape') { e.preventDefault(); closeOverlay(open); return; }
    trap(open, e);
    return;
  }
  if (e.key === 'Escape' && navList?.classList.contains('is-open')) setMenu(false);
});

$$('.modal').forEach(modal => {
  modal.addEventListener('click', e => {
    if (e.target === modal || e.target.closest('[data-close]')) closeOverlay(modal);
  });
});

/* ------------------------------------------------------------------
   PROJECT DETAIL MODAL
------------------------------------------------------------------ */
const detailModal = $('#detail-modal');

function renderDetail(id) {
  const data = PROJECTS[id];
  if (!data) return;
  detailModal.dataset.project = id;
  $('#detail-tag').textContent   = t(data.tagKey);
  $('#detail-title').textContent = t(data.nameKey);
  $('#detail-body').textContent  = t(data.bodyKey);

  const gal = $('#detail-gallery');
  gal.replaceChildren(...data.gallery.map(([src, cap]) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.dataset.lightbox = src;
    b.dataset.caption = cap;
    b.setAttribute('aria-label', cap);
    const img = document.createElement('img');
    img.src = src; img.alt = cap; img.loading = 'lazy'; img.decoding = 'async';
    b.append(img);
    return b;
  }));

  $('#detail-tags').replaceChildren(...data.tags.map(x => {
    const li = document.createElement('li'); li.textContent = x; return li;
  }));

  $('.modal-body', detailModal).scrollTop = 0;

  $('#detail-links').replaceChildren(...data.links.map(([href, icon, key, cls]) => {
    const a = document.createElement('a');
    a.className = `btn btn-sm ${cls}`;
    a.href = href; a.target = '_blank'; a.rel = 'noopener';
    a.innerHTML = `<svg aria-hidden="true"><use href="#${icon}"></use></svg><span></span>`;
    a.querySelector('span').textContent = t(key);
    return a;
  }));
}

const detailBody = $('.modal-body', detailModal);
const syncFade = () => {
  const atEnd = detailBody.scrollTop + detailBody.clientHeight >= detailBody.scrollHeight - 4;
  detailBody.classList.toggle('is-end', atEnd);
};
detailBody.addEventListener('scroll', syncFade, { passive: true });

$$('.js-detail').forEach(btn => {
  btn.addEventListener('click', () => {
    renderDetail(btn.dataset.project);
    openOverlay(detailModal);
    requestAnimationFrame(syncFade);
  });
});

/* ------------------------------------------------------------------
   LIGHTBOX
------------------------------------------------------------------ */
const lightbox = $('#lightbox');
document.addEventListener('click', e => {
  const trigger = e.target.closest('[data-lightbox]');
  if (!trigger) return;
  $('#lightbox-img').src = trigger.dataset.lightbox;
  $('#lightbox-img').alt = trigger.dataset.caption || '';
  $('#lightbox-cap').textContent = trigger.dataset.caption || '';
  openOverlay(lightbox);
});

/* ------------------------------------------------------------------
   YOUTUBE — lazy facade, iframe only loads on click
------------------------------------------------------------------ */
$$('.yt').forEach(fig => {
  const btn = fig.querySelector('.yt-btn');
  btn?.addEventListener('click', () => {
    const id = fig.dataset.yt;
    const frame = document.createElement('iframe');
    frame.src = `https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0`;
    frame.title = fig.querySelector('figcaption')?.textContent.trim() || 'YouTube video';
    frame.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; picture-in-picture';
    frame.allowFullscreen = true;
    frame.loading = 'lazy';
    btn.replaceWith(frame);
  }, { once: true });
});

/* ------------------------------------------------------------------
   CONTACT DETAILS
   The address and phone number are stored reversed-then-base64 and assembled
   here. This stops the address-harvesting crawlers, which just regex the HTML
   for mailto: and name@domain; it is not a defence against a person, and is
   not meant to be. <noscript> keeps a readable fallback when JS is off.
------------------------------------------------------------------ */
const decode = v => { try { return atob(v).split('').reverse().join(''); } catch { return ''; } };

$$('.js-contact').forEach(a => {
  const value = decode(a.dataset.v);
  if (!value) return;
  const shown = a.dataset.vt ? decode(a.dataset.vt) : value;
  a.href = `${a.dataset.kind}:${value}`;
  const slot = a.querySelector('strong');
  if (slot) slot.textContent = shown;
});

/* ------------------------------------------------------------------
   COPY TO CLIPBOARD
------------------------------------------------------------------ */
$$('.copy-btn').forEach(btn => {
  const use = btn.querySelector('use');
  let timer;
  btn.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(btn.dataset.copy ?? decode(btn.dataset.copyEnc));
      clearTimeout(timer);
      btn.classList.add('is-done');
      use?.setAttribute('href', '#i-check');
      btn.title = t('contact_copied');
      timer = setTimeout(() => {
        btn.classList.remove('is-done');
        use?.setAttribute('href', '#i-copy');
        btn.title = t('contact_copy');
      }, 1800);
    } catch { /* clipboard blocked — the value is selectable right next to the button */ }
  });
});

/* ------------------------------------------------------------------
   HERO CARD TILT (pointer-capable screens only)
------------------------------------------------------------------ */
const card = $('#code-card');
if (card && !reduceMotion && window.matchMedia('(min-width: 1025px) and (hover: hover)').matches) {
  const wrap = card.parentElement;
  wrap.addEventListener('pointermove', e => {
    const r = wrap.getBoundingClientRect();
    const rx = ((e.clientY - r.top) / r.height - 0.5) * -10;
    const ry = ((e.clientX - r.left) / r.width - 0.5) * 14;
    card.style.transform = `rotateX(${rx}deg) rotateY(${ry}deg) scale(1.015)`;
  });
  wrap.addEventListener('pointerleave', () => {
    card.style.transform = 'rotateX(4deg) rotateY(-10deg)';
  });
}
