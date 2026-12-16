"""Pure-Python HTML, CSS, SVG, and client-side behavior renderer for K2."""

from datetime import datetime
import html
import json

from data import (
    ADMIN_EMAIL,
    AUDIENCE_TRACKS,
    CONSULTATION_FORM_URL,
    CONTACT_PHONE,
    DEPARTMENTS,
    FAQS,
    GMAIL_COMPOSE_URL,
    LEGAL_DOCUMENTS,
    LINKEDIN_URL,
    TESTIMONIALS,
)

FAVICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
  <rect width="64" height="64" rx="16" fill="#0F172A"/>
  <rect x="3" y="3" width="58" height="58" rx="13" stroke="#2563EB" stroke-opacity="0.4" stroke-width="2"/>
  <path d="M21 18V46M21 32L37 18M27.5 26.5L42 46" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="44" cy="20" r="4" fill="#3B82F6"/>
</svg>"""

BRAND_LOGO_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none" class="brand-icon" aria-hidden="true">
  <rect width="64" height="64" rx="16" fill="#0F172A"/>
  <rect x="3" y="3" width="58" height="58" rx="13" stroke="#2563EB" stroke-opacity="0.4" stroke-width="2"/>
  <path d="M21 18V46M21 32L37 18M27.5 26.5L42 46" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="44" cy="20" r="4" fill="#3B82F6"/>
</svg>"""

ICONS = {
    "graduation": '<svg viewBox="0 0 24 24" fill="currentColor" width="20" height="20" aria-hidden="true"><path d="M12 3L1 9l4 2.18v6L12 21l7-3.82v-6l2-1.09V17h2V9L12 3zm6.82 6L12 12.72 5.18 9 12 5.28 18.82 9zM17 15.99l-5 2.73-5-2.73v-3.72L12 15l5-2.73v3.72z"/></svg>',
    "code": '<svg viewBox="0 0 24 24" fill="currentColor" width="20" height="20" aria-hidden="true"><path d="M9.4 16.6L4.8 12l4.6-4.6L8 6l-6 6 6 6 1.4-1.4zm5.2 0l4.6-4.6-4.6-4.6L16 6l6 6-6 6-1.4-1.4z"/></svg>',
    "briefcase": '<svg viewBox="0 0 24 24" fill="currentColor" width="20" height="20" aria-hidden="true"><path d="M10 4h4v2h-4V4zm10 2h-4V4c0-1.1-.9-2-2-2h-4c-1.1 0-2 .9-2 2v2H4c-1.1 0-2 .9-2 2v11c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V8c0-1.1-.9-2-2-2z"/></svg>',
    "comments": '<svg viewBox="0 0 24 24" fill="currentColor" width="20" height="20" aria-hidden="true"><path d="M21 6h-2v9H6v2c0 .55.45 1 1 1h11l4 4V7c0-.55-.45-1-1-1zm-4 6V3c0-.55-.45-1-1-1H3c-.55 0-1 .45-1 1v14l4-4h10c.55 0 1-.45 1-1z"/></svg>',
    "arrow_right": '<svg viewBox="0 0 20 20" fill="currentColor" width="12" height="12" aria-hidden="true"><path fill-rule="evenodd" d="M10.293 3.293a1 1 0 011.414 0l6 6a1 1 0 010 1.414l-6 6a1 1 0 01-1.414-1.414L14.586 11H3a1 1 0 110-2h11.586l-4.293-4.293a1 1 0 010-1.414z" clip-rule="evenodd"/></svg>',
    "arrow_left": '<svg viewBox="0 0 20 20" fill="currentColor" width="12" height="12" aria-hidden="true"><path fill-rule="evenodd" d="M9.707 16.707a1 1 0 01-1.414 0l-6-6a1 1 0 010-1.414l6-6a1 1 0 011.414 1.414L5.414 9H17a1 1 0 110 2H5.414l4.293 4.293a1 1 0 010 1.414z" clip-rule="evenodd"/></svg>',
    "check": '<svg viewBox="0 0 20 20" fill="currentColor" width="12" height="12" aria-hidden="true"><path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"/></svg>',
    "check_circle": '<svg viewBox="0 0 20 20" fill="currentColor" width="16" height="16" aria-hidden="true"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"/></svg>',
    "chevron_down": '<svg viewBox="0 0 20 20" fill="currentColor" width="14" height="14" aria-hidden="true"><path fill-rule="evenodd" d="M5.293 7.293a1 1 0 011.414 0L10 10.586l3.293-3.293a1 1 0 111.414 1.414l-4 4a1 1 0 01-1.414 0l-4-4a1 1 0 010-1.414z" clip-rule="evenodd"/></svg>',
    "chevron_left": '<svg viewBox="0 0 20 20" fill="currentColor" width="14" height="14" aria-hidden="true"><path fill-rule="evenodd" d="M12.707 5.293a1 1 0 010 1.414L9.414 10l3.293 3.293a1 1 0 01-1.414 1.414l-4-4a1 1 0 010-1.414l4-4a1 1 0 011.414 0z" clip-rule="evenodd"/></svg>',
    "chevron_right": '<svg viewBox="0 0 20 20" fill="currentColor" width="14" height="14" aria-hidden="true"><path fill-rule="evenodd" d="M7.293 14.707a1 1 0 010-1.414L10.586 10 7.293 6.707a1 1 0 011.414-1.414l4 4a1 1 0 010 1.414l-4 4a1 1 0 01-1.414 0z" clip-rule="evenodd"/></svg>',
    "quote": '<svg viewBox="0 0 24 24" fill="currentColor" width="24" height="24" aria-hidden="true"><path d="M6 17h3l2-4V7H5v6h3zm8 0h3l2-4V7h-6v6h3z"/></svg>',
    "external": '<svg viewBox="0 0 20 20" fill="currentColor" width="12" height="12" aria-hidden="true"><path d="M11 3a1 1 0 100 2h2.586l-6.293 6.293a1 1 0 101.414 1.414L15 6.414V9a1 1 0 102 0V4a1 1 0 00-1-1h-5z"/><path d="M5 5a2 2 0 00-2 2v8a2 2 0 002 2h8a2 2 0 002-2v-3a1 1 0 10-2 0v3H5V7h3a1 1 0 000-2H5z"/></svg>',
    "clock": '<svg viewBox="0 0 20 20" fill="currentColor" width="16" height="16" aria-hidden="true"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm1-12a1 1 0 10-2 0v4a1 1 0 00.293.707l2.828 2.829a1 1 0 101.415-1.415L11 9.586V6z" clip-rule="evenodd"/></svg>',
    "laptop": '<svg viewBox="0 0 24 24" fill="currentColor" width="16" height="16" aria-hidden="true"><path d="M20 18c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2H4c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2H0v2h24v-2h-4zM4 6h16v10H4V6z"/></svg>',
    "mail": '<svg viewBox="0 0 20 20" fill="currentColor" width="14" height="14" aria-hidden="true"><path d="M2.003 5.884L10 9.882l7.997-3.998A2 2 0 0016 4H4a2 2 0 00-1.997 1.884z"/><path d="M18 8.118l-8 4-8-4V14a2 2 0 002 2h12a2 2 0 002-2V8.118z"/></svg>',
    "phone": '<svg viewBox="0 0 20 20" fill="currentColor" width="14" height="14" aria-hidden="true"><path d="M2 3a1 1 0 011-1h2.153a1 1 0 01.986.836l.74 4.435a1 1 0 01-.54 1.06l-1.548.773a11.037 11.037 0 006.105 6.105l.774-1.548a1 1 0 011.059-.54l4.435.74a1 1 0 01.836.986V17a1 1 0 01-1 1h-2C7.82 18 2 12.18 2 5V3z"/></svg>',
    "globe": '<svg viewBox="0 0 20 20" fill="currentColor" width="14" height="14" aria-hidden="true"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM4.332 8.027a6.012 6.012 0 011.912-2.706C6.512 5.73 6.974 6 7.5 6A1.5 1.5 0 019 7.5V8a2 2 0 004 0 2 2 0 011.523-1.943A5.977 5.977 0 0116 10c0 .34-.028.675-.083 1H15a2 2 0 00-2 2v2.197A5.973 5.973 0 0110 16v-2a2 2 0 00-2-2 2 2 0 01-2-2 2 2 0 00-1.668-1.973z" clip-rule="evenodd"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24" fill="currentColor" width="14" height="14" aria-hidden="true"><path d="M19 3a2 2 0 012 2v14a2 2 0 01-2 2H5a2 2 0 01-2-2V5a2 2 0 012-2h14m-.5 15.5v-5.3a3.26 3.26 0 00-3.26-3.26c-.85 0-1.84.52-2.28 1.3v-1.11h-2.79v8.37h2.79v-4.93c0-.77.62-1.4 1.39-1.4a1.4 1.4 0 011.4 1.4v4.93h2.75M6.88 8.56a1.68 1.68 0 001.68-1.68c0-.93-.75-1.69-1.68-1.69a1.69 1.69 0 00-1.69.69c0 .93.76 1.68 1.69 1.68m1.39 9.94v-8.37H5.5v8.37h2.77z"/></svg>',
    "close": '<svg viewBox="0 0 20 20" fill="currentColor" width="16" height="16" aria-hidden="true"><path fill-rule="evenodd" d="M4.293 4.293a1 1 0 011.414 0L10 8.586l4.293-4.293a1 1 0 111.414 1.414L11.414 10l4.293 4.293a1 1 0 01-1.414 1.414L10 11.414l-4.293 4.293a1 1 0 01-1.414-1.414L8.586 10 4.293 5.707a1 1 0 010-1.414z" clip-rule="evenodd"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="currentColor" width="22" height="22" aria-hidden="true"><path d="M3 6h18v2H3V6zm0 5h18v2H3v-2zm0 5h18v2H3v-2z"/></svg>',
    "shield": '<svg viewBox="0 0 20 20" fill="currentColor" width="20" height="20" aria-hidden="true"><path fill-rule="evenodd" d="M10 1.944A11.954 11.954 0 012.166 5C2.056 5.649 2 6.319 2 7c0 5.225 3.34 9.67 8 11.317C14.66 16.67 18 12.225 18 7c0-.682-.057-1.35-.166-2.001A11.954 11.954 0 0110 1.944z" clip-rule="evenodd"/></svg>',
}

BASE_CSS = """
:root {
  --bg: #f3f9f6;
  --surface: #ffffff;
  --primary: #2563eb;
  --secondary: #1e40af;
  --border-mint: #d2eddb;
  --text-dark: #0f172a;
  --text-muted: #475569;
}
*, *::before, *::after { box-sizing: border-box; }
html { scroll-behavior: smooth; }
html, body {
  margin: 0;
  padding: 0;
  background-color: var(--bg);
  color: var(--text-dark);
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  -webkit-font-smoothing: antialiased;
  overflow-x: hidden;
}
h1, h2, h3, h4 {
  font-family: 'Plus Jakarta Sans', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  margin: 0;
}
p { margin: 0; }
a { color: inherit; text-decoration: none; }
button { font-family: inherit; }

.container {
  max-width: 80rem;
  margin: 0 auto;
  padding: 0 1rem;
}
.container-narrow {
  max-width: 72rem;
  margin: 0 auto;
  padding: 0 1rem;
}
@media (min-width: 640px) {
  .container, .container-narrow { padding: 0 1.5rem; }
}

/* Navbar */
.navbar {
  position: fixed;
  top: 0; left: 0; right: 0;
  z-index: 50;
  padding: 1rem 0;
  transition: all 0.3s ease;
}
.navbar.scrolled {
  background-color: rgba(255, 255, 255, 0.92);
  backdrop-filter: blur(14px);
  border-bottom: 1px solid rgba(210, 237, 219, 0.85);
  box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.04);
  padding: 0.75rem 0;
}
.nav-inner {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 0.75rem;
}
.brand-link {
  display: inline-flex;
  align-items: center;
  gap: 0.625rem;
}
.brand-icon { width: 2.25rem; height: 2.25rem; flex-shrink: 0; }
.brand-text { font-size: 1.125rem; font-weight: 700; color: #0f172a; letter-spacing: -0.02em; white-space: nowrap; }
.nav-links {
  display: none;
  align-items: center;
  gap: 1.75rem;
  font-size: 0.875rem;
  font-weight: 600;
  color: #475569;
}
.nav-links a:hover { color: #2563eb; }
.mobile-toggle {
  display: inline-flex;
  background: transparent;
  border: 0;
  color: #334155;
  padding: 0.5rem;
  cursor: pointer;
}
.mobile-menu {
  display: none;
  flex-direction: column;
  gap: 1rem;
  background: rgba(243, 249, 246, 0.98);
  border-top: 1px solid var(--border-mint);
  padding: 1.5rem;
  font-weight: 600;
  color: #334155;
  box-shadow: 0 20px 25px -5px rgba(15, 23, 42, 0.1);
}
.mobile-menu.open { display: flex; }
@media (min-width: 768px) {
  .nav-links { display: flex; }
  .mobile-toggle, .mobile-menu { display: none !important; }
}

/* Tactile Buttons */
.btn-primary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  padding: 0.75rem 1.6rem;
  border-radius: 9999px;
  font-weight: 600;
  font-size: 0.9rem;
  color: #ffffff;
  background-image: linear-gradient(180deg, #3b82f6 0%, #2563eb 100%);
  border: 1px solid #1d4ed8;
  box-shadow: 0 1px 2px rgba(0,0,0,0.06), 0 4px 14px rgba(37,99,235,0.32), inset 0 1px 1px rgba(255,255,255,0.35);
  transition: all 0.15s cubic-bezier(0.16, 1, 0.3, 1);
  cursor: pointer;
}
.btn-primary:hover {
  background-image: linear-gradient(180deg, #60a5fa 0%, #2563eb 100%);
  box-shadow: 0 8px 22px rgba(37,99,235,0.45);
  transform: translateY(-2px);
}
.btn-secondary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  padding: 0.75rem 1.6rem;
  border-radius: 9999px;
  font-weight: 600;
  font-size: 0.9rem;
  background-color: #ffffff;
  color: #1e293b;
  border: 1px solid #cbd5e1;
  box-shadow: 0 1px 3px rgba(15,23,42,0.06);
  transition: all 0.15s cubic-bezier(0.16, 1, 0.3, 1);
  cursor: pointer;
}
.btn-secondary:hover {
  background-color: #f8fafc;
  border-color: #94a3b8;
  transform: translateY(-2px);
}
.btn-sm { padding: 0.5rem 1.25rem; font-size: 0.85rem; }
.btn-xs { padding: 0.45rem 1.1rem; font-size: 0.75rem; }
.btn-full { width: 100%; }

/* Accent tokens */
.accent-emerald { --badge-bg: #ecfdf5; --badge-fg: #065f46; --badge-bd: #a7f3d0; --icon-bg: #ecfdf5; --icon-fg: #059669; }
.accent-blue    { --badge-bg: #eff6ff; --badge-fg: #1e40af; --badge-bd: #bfdbfe; --icon-bg: #eff6ff; --icon-fg: #2563eb; }
.accent-purple  { --badge-bg: #faf5ff; --badge-fg: #6b21a8; --badge-bd: #e9d5ff; --icon-bg: #faf5ff; --icon-fg: #9333ea; }
.accent-amber   { --badge-bg: #fffbeb; --badge-fg: #92400e; --badge-bd: #fde68a; --icon-bg: #fffbeb; --icon-fg: #d97706; }

.dept-badge {
  display: inline-block;
  padding: 0.25rem 0.75rem;
  border-radius: 9999px;
  font-size: 0.75rem;
  font-weight: 700;
  background: var(--badge-bg);
  color: var(--badge-fg);
  border: 1px solid var(--badge-bd);
}
.dept-icon-box {
  width: 2.75rem; height: 2.75rem;
  border-radius: 0.75rem;
  background: var(--icon-bg);
  color: var(--icon-fg);
  display: flex; align-items: center; justify-content: center;
  transition: transform 0.25s ease;
}

/* Hero */
.hero-section {
  padding: 6.5rem 0 3.5rem;
  background: linear-gradient(180deg, #eaf6ef 0%, #f3f9f6 50%, #ebf6f0 100%);
}
@media (min-width: 768px) { .hero-section { padding: 8.5rem 0 5rem; } }
.hero-grid {
  display: grid;
  gap: 2.5rem;
  align-items: center;
}
@media (min-width: 1024px) {
  .hero-grid { grid-template-columns: 7fr 5fr; gap: 3rem; }
}
.eyebrow {
  font-size: 0.75rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: #1d4ed8;
  margin-bottom: 0.75rem;
}
.hero-title {
  font-size: clamp(2rem, 4.5vw, 3.75rem);
  font-weight: 800;
  line-height: 1.12;
  letter-spacing: -0.025em;
  color: #0f172a;
  margin-bottom: 1.25rem;
}
.text-blue { color: #2563eb; }
.hero-subtitle {
  color: var(--text-muted);
  font-size: 1.05rem;
  line-height: 1.65;
  max-width: 36rem;
  margin-bottom: 1.75rem;
}
.cta-row {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem;
  margin-bottom: 2rem;
}
.metrics-row {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1rem;
  max-width: 32rem;
  padding-top: 1.5rem;
  border-top: 1px solid var(--border-mint);
}
.metric-val { font-size: 1.5rem; font-weight: 800; color: #0f172a; }
@media (min-width: 640px) { .metric-val { font-size: 1.875rem; } }
.metric-lbl { font-size: 0.75rem; color: var(--text-muted); font-weight: 500; margin-top: 0.25rem; }

/* Roadmap Card */
.roadmap-card {
  background: #ffffff;
  border: 1px solid var(--border-mint);
  border-radius: 1.5rem;
  padding: 1.5rem;
  box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.06);
}
.roadmap-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 0.5rem;
  padding-bottom: 1rem;
  margin-bottom: 1rem;
  border-bottom: 1px solid #f1f5f9;
}
.batch-pill {
  font-size: 0.75rem;
  font-weight: 700;
  color: #047857;
  background: #ecfdf5;
  border: 1px solid #a7f3d0;
  padding: 0.25rem 0.625rem;
  border-radius: 0.375rem;
  white-space: nowrap;
}
.roadmap-list { display: flex; flex-direction: column; gap: 0.75rem; }
.roadmap-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
  padding: 0.85rem;
  border-radius: 1rem;
  background: #f7fbf8;
  border: 1px solid #dcefe2;
  transition: all 0.15s ease;
}
.roadmap-item:hover {
  background: rgba(239, 246, 255, 0.7);
  border-color: #93c5fd;
}
.roadmap-num {
  width: 1.75rem; height: 1.75rem;
  border-radius: 0.5rem;
  background: #ffffff;
  border: 1px solid var(--border-mint);
  font-size: 0.75rem; font-weight: 700; color: #334155;
  display: flex; align-items: center; justify-content: center;
  flex-shrink: 0;
}
.roadmap-footer {
  margin-top: 1.25rem;
  padding-top: 1rem;
  border-top: 1px solid #f1f5f9;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 0.75rem;
  color: var(--text-muted);
}

.hiring-strip {
  margin-top: 3rem;
  padding-top: 2rem;
  border-top: 1px solid var(--border-mint);
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
}
.company-names {
  display: flex;
  flex-wrap: wrap;
  gap: 2rem;
  font-size: 1.1rem;
  font-weight: 800;
  color: #334155;
}

/* Sections */
.section-programs {
  padding: 4.5rem 0;
  background: rgba(235, 246, 240, 0.6);
  border-top: 1px solid var(--border-mint);
  border-bottom: 1px solid var(--border-mint);
}
.section-title {
  font-size: clamp(1.75rem, 3vw, 2.25rem);
  font-weight: 800;
  color: #0f172a;
  letter-spacing: -0.02em;
  margin-bottom: 0.75rem;
}
.section-lead {
  color: var(--text-muted);
  font-size: 0.98rem;
  line-height: 1.6;
  max-width: 40rem;
}
.cards-grid-4 {
  display: grid;
  gap: 1.5rem;
  margin-top: 3rem;
}
@media (min-width: 768px) { .cards-grid-4 { grid-template-columns: repeat(2, 1fr); } }
@media (min-width: 1024px) { .cards-grid-4 { grid-template-columns: repeat(4, 1fr); } }

.course-card {
  background: #ffffff;
  padding: 1.75rem;
  border-radius: 1rem;
  border: 1px solid var(--border-mint);
  box-shadow: 0 2px 6px rgba(15, 23, 42, 0.03);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  transition: all 0.25s ease;
}
.course-card:hover {
  transform: translateY(-6px);
  border-color: #93c5fd;
  box-shadow: 0 20px 25px -5px rgba(37, 99, 235, 0.09);
}
.course-card:hover .dept-icon-box { transform: scale(1.1); }
.course-card h3 { font-size: 1.25rem; font-weight: 700; margin-bottom: 0.6rem; color: #0f172a; }
.course-card:hover h3 { color: #2563eb; }
.course-card-footer {
  padding-top: 1rem;
  margin-top: 1.5rem;
  border-top: 1px solid #eaf6ef;
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 0.875rem;
  font-weight: 600;
  color: #2563eb;
}

/* Success Stories & Marquee */
.section-stories { padding: 4.5rem 0; background: #f3f9f6; overflow: hidden; }
.filter-tabs { display: flex; flex-wrap: wrap; gap: 0.625rem; margin-top: 2rem; }
.filter-tab {
  padding: 0.45rem 1rem;
  border-radius: 9999px;
  font-size: 0.75rem;
  font-weight: 600;
  background: #ffffff;
  color: #475569;
  border: 1px solid var(--border-mint);
  cursor: pointer;
  transition: all 0.15s ease;
}
.filter-tab:hover { border-color: #93c5fd; color: #0f172a; transform: translateY(-1px); }
.filter-tab.active {
  background: #2563eb;
  color: #ffffff;
  border-color: #1d4ed8;
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3);
}
.marquee-mask {
  margin-top: 2rem;
  overflow: hidden;
  padding: 1rem 0;
  mask-image: linear-gradient(to right, transparent 0%, black 4%, black 96%, transparent 100%);
  -webkit-mask-image: linear-gradient(to right, transparent 0%, black 4%, black 96%, transparent 100%);
}
.marquee-track {
  display: flex;
  width: max-content;
  margin-bottom: 1.5rem;
}
.marquee-left { animation: queueLeft 42s linear infinite; }
.marquee-right { animation: queueRight 42s linear infinite; }
.marquee-track:hover { animation-play-state: paused; }
@keyframes queueLeft { 0% { transform: translateX(0); } 100% { transform: translateX(-50%); } }
@keyframes queueRight { 0% { transform: translateX(-50%); } 100% { transform: translateX(0); } }

.story-card {
  width: 280px;
  flex-shrink: 0;
  background: #ffffff;
  border: 1px solid var(--border-mint);
  border-radius: 1rem;
  padding: 1.5rem;
  margin-right: 1.25rem;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  cursor: pointer;
  transition: all 0.25s ease;
}
@media (min-width: 640px) { .story-card { width: 370px; } }
.story-card:hover {
  transform: translateY(-4px);
  border-color: #6ee7b7;
  box-shadow: 0 20px 25px -5px rgba(15, 23, 42, 0.08);
}
.story-quote {
  color: #2b4c3e;
  font-style: italic;
  font-size: 0.92rem;
  line-height: 1.6;
  margin: 1rem 0 1.25rem;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.story-author {
  display: flex;
  align-items: center;
  gap: 0.85rem;
  padding-top: 1rem;
  border-top: 1px solid #eaf6ef;
}
.avatar {
  width: 2.75rem; height: 2.75rem;
  border-radius: 9999px;
  background: linear-gradient(135deg, #d1fae5, #ccfbf1);
  color: #065f46;
  border: 1px solid #a7f3d0;
  display: flex; align-items: center; justify-content: center;
  font-weight: 700; font-size: 0.875rem; flex-shrink: 0;
}

/* About & FAQ */
.section-faq {
  padding: 4.5rem 0;
  background: rgba(235, 246, 240, 0.6);
  border-top: 1px solid var(--border-mint);
}
.faq-grid { display: grid; gap: 2.5rem; align-items: start; }
@media (min-width: 1024px) { .faq-grid { grid-template-columns: 5fr 7fr; gap: 3rem; } }
.track-box {
  background: #ffffff;
  border: 1px solid var(--border-mint);
  border-radius: 1rem;
  padding: 1.25rem;
  margin-bottom: 1rem;
}
.faq-item {
  background: #ffffff;
  border: 1px solid var(--border-mint);
  border-radius: 1rem;
  margin-bottom: 0.75rem;
  overflow: hidden;
}
.faq-btn {
  width: 100%;
  text-align: left;
  background: transparent;
  border: 0;
  padding: 1.1rem 1.5rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
  font-weight: 700;
  font-size: 0.95rem;
  color: #0f172a;
  cursor: pointer;
}
.faq-btn:hover { background: #f8fafc; }
.faq-answer {
  display: none;
  padding: 0 1.5rem 1.25rem;
  padding-top: 0.75rem;
  border-top: 1px solid #f1f5f9;
  color: var(--text-muted);
  font-size: 0.875rem;
  line-height: 1.65;
}
.faq-item.open .faq-answer { display: block; }
.faq-item.open .faq-chevron { transform: rotate(180deg); color: #2563eb; }
.faq-chevron { transition: transform 0.2s ease; color: #64748b; flex-shrink: 0; }

/* Department Detail Page */
.dept-page {
  padding: 6.5rem 0 4.5rem;
  min-height: 85vh;
  background: linear-gradient(180deg, #eaf6ef 0%, #f3f9f6 50%, #ebf6f0 100%);
}
.dept-hero-card {
  background: #ffffff;
  border: 1px solid var(--border-mint);
  border-radius: 1.5rem;
  padding: 2rem;
  box-shadow: 0 20px 25px -5px rgba(15, 23, 42, 0.05);
  margin-bottom: 2.5rem;
}
@media (min-width: 768px) { .dept-hero-card { padding: 3rem; } }
.chips-grid { display: grid; gap: 1rem; margin: 2rem 0; }
@media (min-width: 640px) { .chips-grid { grid-template-columns: repeat(3, 1fr); } }
.chip-card {
  background: #f4faf6;
  border: 1px solid var(--border-mint);
  border-radius: 1rem;
  padding: 1rem;
  display: flex;
  align-items: center;
  gap: 0.85rem;
}
.chip-icon {
  width: 2.5rem; height: 2.5rem;
  border-radius: 0.75rem;
  background: #ffffff;
  border: 1px solid var(--border-mint);
  color: #2563eb;
  display: flex; align-items: center; justify-content: center;
  flex-shrink: 0;
}
.curriculum-grid { display: grid; gap: 2rem; margin-bottom: 3.5rem; }
@media (min-width: 1024px) { .curriculum-grid { grid-template-columns: 2fr 1fr; } }
.modules-grid { display: grid; gap: 1.25rem; }
@media (min-width: 640px) { .modules-grid { grid-template-columns: repeat(2, 1fr); } }
.module-card {
  background: #ffffff;
  border: 1px solid var(--border-mint);
  border-radius: 1rem;
  padding: 1.5rem;
}
.other-depts-grid { display: grid; gap: 1.25rem; }
@media (min-width: 768px) { .other-depts-grid { grid-template-columns: repeat(3, 1fr); } }

/* Footer */
.site-footer {
  border-top: 1px solid #cde8d6;
  background: #e6f4ec;
  padding: 3.5rem 0 2rem;
}
.footer-grid { display: grid; gap: 2.5rem; margin-bottom: 2.5rem; }
@media (min-width: 768px) { .footer-grid { grid-template-columns: 2fr 1fr 1fr; } }
.footer-bottom {
  padding-top: 2rem;
  border-top: 1px solid #cee8d7;
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
  font-size: 0.78rem;
  color: var(--text-muted);
}

/* Modal */
.modal-backdrop {
  position: fixed;
  inset: 0;
  z-index: 60;
  display: none;
  align-items: center;
  justify-content: center;
  padding: 1rem;
  background: rgba(15, 23, 42, 0.58);
  backdrop-filter: blur(8px);
}
.modal-backdrop.open { display: flex; }
.modal-box {
  background: #ffffff;
  border: 1px solid var(--border-mint);
  border-radius: 1.5rem;
  max-width: 34rem;
  width: 100%;
  max-height: 90vh;
  overflow-y: auto;
  padding: 1.75rem;
  position: relative;
  box-shadow: 0 25px 50px -12px rgba(15, 23, 42, 0.25);
}
.modal-close {
  position: absolute;
  top: 1.25rem; right: 1.25rem;
  width: 2.25rem; height: 2.25rem;
  border-radius: 9999px;
  background: #f1f5f9;
  border: 0;
  color: #64748b;
  display: flex; align-items: center; justify-content: center;
  cursor: pointer;
}
.modal-close:hover { background: #e2e8f0; color: #0f172a; }
"""


def _esc(text: str) -> str:
    return html.escape(text, quote=True)


def _initials(name: str) -> str:
    parts = [p[0] for p in name.split() if p]
    return "".join(parts[:2]).upper()


def _company_badge_classes(company: str) -> str:
    mapping = {
        "Cognizant": "accent-blue",
        "Virtusa": "accent-amber",
        "Revolut": "accent-purple",
    }
    return mapping.get(company, "accent-blue")


def _render_navbar(root_prefix: str = "/") -> str:
    home_prefix = root_prefix
    return f"""
    <nav id="site-navbar" class="navbar">
      <div class="container nav-inner">
        <a href="{home_prefix}#home" class="brand-link">
          {BRAND_LOGO_SVG}
          <span class="brand-text">K Stone Consultant</span>
        </a>
        <div class="nav-links">
          <a href="{home_prefix}#home">Home</a>
          <a href="{home_prefix}#programs">Courses</a>
          <a href="{home_prefix}#stories">Placements</a>
          <a href="{home_prefix}#faq">About &amp; FAQ</a>
          <a href="{_esc(CONSULTATION_FORM_URL)}" target="_blank" rel="noopener noreferrer" class="btn-primary btn-sm">
            Book Consultation
          </a>
        </div>
        <button type="button" id="mobile-menu-btn" class="mobile-toggle" aria-label="Toggle Navigation Menu">
          {ICONS["menu"]}
        </button>
      </div>
      <div id="mobile-menu" class="mobile-menu">
        <a href="{home_prefix}#home" class="mobile-nav-link">Home</a>
        <a href="{home_prefix}#programs" class="mobile-nav-link">Courses</a>
        <a href="{home_prefix}#stories" class="mobile-nav-link">Placements</a>
        <a href="{home_prefix}#faq" class="mobile-nav-link">About &amp; FAQ</a>
        <a href="{_esc(CONSULTATION_FORM_URL)}" target="_blank" rel="noopener noreferrer" class="btn-primary btn-sm">
          Book Consultation
        </a>
      </div>
    </nav>
    """


def _render_footer(root_prefix: str = "/") -> str:
    year = datetime.now().year
    legal_json = json.dumps(LEGAL_DOCUMENTS)
    return f"""
    <footer id="contact" class="site-footer">
      <div class="container">
        <div class="footer-grid">
          <div>
            <a href="{root_prefix}#home" class="brand-link" style="margin-bottom:1rem;">
              {BRAND_LOGO_SVG}
              <span class="brand-text">K Stone Consultant</span>
            </a>
            <p style="color:var(--text-muted);font-size:0.875rem;line-height:1.65;max-width:24rem;margin:0.75rem 0 1.5rem;">
              Practical placement coaching and technical mentorship for fresh graduates and working professionals preparing for competitive corporate interviews.
            </p>
            <div style="display:flex;flex-wrap:wrap;gap:0.75rem;">
              <a href="{_esc(CONSULTATION_FORM_URL)}" target="_blank" rel="noopener noreferrer" class="btn-primary btn-xs">
                Book Consultation {ICONS["external"]}
              </a>
              <a href="{_esc(GMAIL_COMPOSE_URL)}" target="_blank" rel="noopener noreferrer" class="btn-secondary btn-xs">
                {ICONS["mail"]} Email Us
              </a>
              <a href="{_esc(LINKEDIN_URL)}" target="_blank" rel="noopener noreferrer" class="btn-secondary btn-xs" aria-label="K Stone Consultant on LinkedIn">
                <span style="color:#0A66C2;display:inline-flex;">{ICONS["linkedin"]}</span> LinkedIn
              </a>
            </div>
          </div>

          <div>
            <h4 style="font-size:1rem;font-weight:700;margin-bottom:1.1rem;">Quick Links</h4>
            <ul style="list-style:none;padding:0;margin:0;display:flex;flex-direction:column;gap:0.75rem;font-size:0.875rem;color:var(--text-muted);font-weight:500;">
              <li><a href="{root_prefix}#home">Home</a></li>
              <li><a href="{root_prefix}#programs">Courses Offered</a></li>
              <li><a href="{root_prefix}#stories">Success Stories</a></li>
              <li><a href="{root_prefix}#faq">About &amp; FAQ</a></li>
            </ul>
          </div>

          <div>
            <h4 style="font-size:1rem;font-weight:700;margin-bottom:1.1rem;">Contact &amp; Support</h4>
            <ul style="list-style:none;padding:0;margin:0;display:flex;flex-direction:column;gap:0.9rem;font-size:0.875rem;color:var(--text-muted);font-weight:500;">
              <li style="display:flex;align-items:center;gap:0.65rem;">
                <span style="color:#2563eb;display:inline-flex;">{ICONS["mail"]}</span>
                <a href="{_esc(GMAIL_COMPOSE_URL)}" target="_blank" rel="noopener noreferrer" style="word-break:break-all;">{_esc(ADMIN_EMAIL)}</a>
              </li>
              <li style="display:flex;align-items:center;gap:0.65rem;">
                <span style="color:#2563eb;display:inline-flex;">{ICONS["phone"]}</span>
                <a href="tel:{_esc(CONTACT_PHONE)}">{_esc(CONTACT_PHONE)}</a>
              </li>
              <li style="display:flex;align-items:center;gap:0.65rem;">
                <span style="color:#2563eb;display:inline-flex;">{ICONS["globe"]}</span>
                <span>Live Online Mentoring</span>
              </li>
              <li style="display:flex;align-items:center;gap:0.65rem;">
                <span style="color:#2563eb;display:inline-flex;">{ICONS["clock"]}</span>
                <span>Mon – Sat, 9:00 AM – 7:00 PM IST</span>
              </li>
            </ul>
          </div>
        </div>

        <div class="footer-bottom">
          <p>&copy; {year} K Stone Consultant. All rights reserved. <span style="opacity:0.75;">(Served by Pure Python K2)</span></p>
          <div style="display:flex;gap:1.5rem;">
            <button type="button" onclick="openLegalModal('privacy')" style="background:none;border:0;color:inherit;font-weight:600;cursor:pointer;">Privacy Policy</button>
            <button type="button" onclick="openLegalModal('terms')" style="background:none;border:0;color:inherit;font-weight:600;cursor:pointer;">Terms of Service</button>
          </div>
        </div>
      </div>
    </footer>

    <!-- Legal Document Modal -->
    <div id="legal-modal" class="modal-backdrop" role="dialog" aria-modal="true" aria-labelledby="legal-modal-title">
      <div class="modal-box" style="max-width:42rem;" onclick="event.stopPropagation()">
        <button type="button" class="modal-close" onclick="closeLegalModal()" aria-label="Close legal dialog">{ICONS["close"]}</button>
        <div style="display:flex;align-items:flex-start;gap:1rem;margin-bottom:1.25rem;padding-right:2.5rem;">
          <div style="width:3rem;height:3rem;border-radius:1rem;background:linear-gradient(135deg,#2563eb,#4f46e5);color:#fff;display:flex;align-items:center;justify-content:center;flex-shrink:0;">
            {ICONS["shield"]}
          </div>
          <div>
            <span id="legal-updated" style="display:inline-block;font-size:0.7rem;font-weight:700;color:#1d4ed8;background:#eff6ff;border:1px solid #bfdbfe;padding:0.15rem 0.6rem;border-radius:9999px;margin-bottom:0.35rem;"></span>
            <h3 id="legal-modal-title" style="font-size:1.35rem;font-weight:800;"></h3>
            <p id="legal-subtitle" style="font-size:0.85rem;color:var(--text-muted);margin-top:0.2rem;"></p>
          </div>
        </div>
        <div id="legal-sections" style="display:flex;flex-direction:column;gap:0.85rem;"></div>
        <div style="padding-top:1rem;margin-top:1.25rem;border-top:1px solid #f1f5f9;display:flex;justify-content:space-between;align-items:center;">
          <button type="button" id="legal-switch-btn" style="background:none;border:0;color:#2563eb;font-size:0.78rem;font-weight:600;cursor:pointer;"></button>
          <button type="button" onclick="closeLegalModal()" class="btn-secondary btn-xs">Close</button>
        </div>
      </div>
    </div>

    <script>
      const LEGAL_DOCS = {legal_json};
      let currentLegalKey = null;

      function openLegalModal(key) {{
        const doc = LEGAL_DOCS[key];
        if (!doc) return;
        currentLegalKey = key;
        document.getElementById('legal-updated').textContent = 'Updated ' + doc.last_updated;
        document.getElementById('legal-modal-title').textContent = doc.title;
        document.getElementById('legal-subtitle').textContent = doc.subtitle;
        const container = document.getElementById('legal-sections');
        container.innerHTML = '';
        doc.sections.forEach((sec) => {{
          const card = document.createElement('div');
          card.style.cssText = 'background:#f8fcf9;border:1px solid #dcefe2;border-radius:1rem;padding:1rem;';
          const h4 = document.createElement('h4');
          h4.style.cssText = 'font-weight:700;font-size:0.95rem;margin-bottom:0.35rem;color:#0f172a;';
          h4.textContent = sec.heading;
          const p = document.createElement('p');
          p.style.cssText = 'font-size:0.85rem;line-height:1.6;color:#475569;';
          p.textContent = sec.body;
          card.appendChild(h4);
          card.appendChild(p);
          container.appendChild(card);
        }});
        const switchBtn = document.getElementById('legal-switch-btn');
        switchBtn.textContent = key === 'privacy' ? 'Read Terms of Service →' : 'Read Privacy Policy →';
        switchBtn.onclick = () => openLegalModal(key === 'privacy' ? 'terms' : 'privacy');
        document.getElementById('legal-modal').classList.add('open');
      }}

      function closeLegalModal() {{
        document.getElementById('legal-modal').classList.remove('open');
        currentLegalKey = null;
      }}
      document.getElementById('legal-modal').addEventListener('click', closeLegalModal);

      // Navbar scroll & mobile menu
      const navbar = document.getElementById('site-navbar');
      const mobileBtn = document.getElementById('mobile-menu-btn');
      const mobileMenu = document.getElementById('mobile-menu');
      window.addEventListener('scroll', () => {{
        if (window.scrollY > 30) navbar.classList.add('scrolled');
        else if (!mobileMenu.classList.contains('open')) navbar.classList.remove('scrolled');
      }});
      mobileBtn.addEventListener('click', () => {{
        mobileMenu.classList.toggle('open');
        if (mobileMenu.classList.contains('open')) navbar.classList.add('scrolled');
      }});
      document.querySelectorAll('.mobile-nav-link').forEach((el) => {{
        el.addEventListener('click', () => mobileMenu.classList.remove('open'));
      }});
      window.addEventListener('keydown', (e) => {{
        if (e.key === 'Escape') {{
          closeLegalModal();
          if (typeof closeStoryModal === 'function') closeStoryModal();
        }}
      }});
    </script>
    """


def _render_shell(
    title: str,
    description: str,
    body: str,
    root_prefix: str = "/",
    favicon_href: str = "/favicon.svg",
) -> str:
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="{favicon_href}" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="description" content="{_esc(description)}" />
    <title>{_esc(title)}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet" />
    <style>{BASE_CSS}</style>
  </head>
  <body>
    {_render_navbar(root_prefix=root_prefix)}
    {body}
    {_render_footer(root_prefix=root_prefix)}
  </body>
</html>"""


def _render_story_card(item: dict) -> str:
    accent = _company_badge_classes(item["company"])
    return f"""
    <div class="story-card" data-company="{_esc(item['company'])}" data-name="{_esc(item['name'])}" onclick="openStoryByName(this.dataset.name)">
      <div>
        <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:0.75rem;">
          <span class="dept-badge {accent}">{_esc(item['company'])}</span>
          <span style="color:#a7f3d0;">{ICONS["quote"]}</span>
        </div>
        <p class="story-quote">&ldquo;{_esc(item['text'])}&rdquo;</p>
      </div>
      <div class="story-author">
        <div class="avatar">{_esc(_initials(item['name']))}</div>
        <div style="min-width:0;flex:1;">
          <h4 style="font-size:0.95rem;font-weight:700;color:#0f291e;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">{_esc(item['name'])}</h4>
          <p style="font-size:0.75rem;color:#527766;font-weight:500;">{_esc(item['role'])}</p>
        </div>
      </div>
    </div>
    """


def render_home_page(static_mode: bool = False) -> str:
    dept_href = (
        (lambda dept_id: f"department/{_esc(dept_id)}/index.html")
        if static_mode
        else (lambda dept_id: f"/department/{_esc(dept_id)}")
    )
    roadmap_items = ""
    for idx, dept in enumerate(DEPARTMENTS, start=1):
        roadmap_items += f"""
        <a href="{dept_href(dept['id'])}" class="roadmap-item">
          <div style="display:flex;align-items:flex-start;gap:0.75rem;min-width:0;flex:1;">
            <span class="roadmap-num">0{idx}</span>
            <div style="min-width:0;flex:1;">
              <p style="font-weight:700;font-size:0.875rem;color:#0f172a;">{_esc(dept['title'])}</p>
              <p style="font-size:0.75rem;color:#64748b;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">{_esc(dept['description'])}</p>
            </div>
          </div>
          <span style="color:#94a3b8;display:inline-flex;">{ICONS["arrow_right"]}</span>
        </a>
        """

    course_cards = ""
    for dept in DEPARTMENTS:
        course_cards += f"""
        <a href="{dept_href(dept['id'])}" class="course-card accent-{_esc(dept['accent'])}">
          <div>
            <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:1.25rem;">
              <span class="dept-badge">{_esc(dept['department'])}</span>
              <div class="dept-icon-box">{ICONS[dept['icon_key']]}</div>
            </div>
            <h3>{_esc(dept['title'])}</h3>
            <p style="color:var(--text-muted);font-size:0.875rem;line-height:1.6;">{_esc(dept['description'])}</p>
          </div>
          <div class="course-card-footer">
            <span>Explore &amp; Register &rarr;</span>
            <span style="font-size:0.75rem;color:#94a3b8;font-weight:500;">{_esc(dept['duration'])}</span>
          </div>
        </a>
        """

    half = (len(TESTIMONIALS) + 1) // 2
    row1 = TESTIMONIALS[:half] * 2
    row2 = TESTIMONIALS[half:] * 2
    row1_html = "".join(_render_story_card(t) for t in row1)
    row2_html = "".join(_render_story_card(t) for t in row2)

    companies = ["All", "Cognizant", "Virtusa", "Revolut"]
    filter_buttons = ""
    for comp in companies:
        count = len(TESTIMONIALS) if comp == "All" else sum(1 for t in TESTIMONIALS if t["company"] == comp)
        active_cls = " active" if comp == "All" else ""
        filter_buttons += f'<button type="button" class="filter-tab{active_cls}" onclick="filterStories(\'{_esc(comp)}\', this)">{_esc(comp)} ({count})</button>'

    audience_html = ""
    for track in AUDIENCE_TRACKS:
        points_html = "".join(
            f'<li style="display:flex;align-items:flex-start;gap:0.6rem;font-size:0.85rem;color:#475569;"><span style="color:#059669;margin-top:0.15rem;">{ICONS["check"]}</span><span>{_esc(pt)}</span></li>'
            for pt in track["points"]
        )
        audience_html += f"""
        <div class="track-box accent-{_esc(track['accent'])}">
          <div style="display:flex;align-items:center;gap:0.75rem;margin-bottom:0.75rem;">
            <div class="dept-icon-box" style="width:2.25rem;height:2.25rem;">{ICONS[track['icon_key']]}</div>
            <h3 style="font-weight:700;font-size:1rem;">{_esc(track['title'])}</h3>
          </div>
          <ul style="list-style:none;padding:0;margin:0;display:flex;flex-direction:column;gap:0.5rem;">
            {points_html}
          </ul>
        </div>
        """

    faqs_html = ""
    for idx, faq in enumerate(FAQS):
        open_cls = " open" if idx == 0 else ""
        faqs_html += f"""
        <div class="faq-item{open_cls}">
          <button type="button" class="faq-btn" onclick="toggleFaq(this)" aria-expanded="{'true' if idx == 0 else 'false'}">
            <span>{_esc(faq['question'])}</span>
            <span class="faq-chevron">{ICONS["chevron_down"]}</span>
          </button>
          <div class="faq-answer">{_esc(faq['answer'])}</div>
        </div>
        """

    testimonials_json = json.dumps(TESTIMONIALS)

    body = f"""
    <section id="home" class="hero-section">
      <div class="container">
        <div class="hero-grid">
          <div>
            <p class="eyebrow">Career Coaching &amp; Placement Training</p>
            <h1 class="hero-title">From Campus to <span class="text-blue">Corporate Excellence</span></h1>
            <p class="hero-subtitle">
              Practical placement preparation, hands-on technical training, and structured mock interviews—built for final-year students, fresh graduates, and early-career professionals.
            </p>
            <div class="cta-row">
              <a href="{_esc(CONSULTATION_FORM_URL)}" target="_blank" rel="noopener noreferrer" class="btn-primary">Book a Consultation</a>
              <a href="#programs" class="btn-secondary">Explore Courses</a>
            </div>
            <div class="metrics-row">
              <div>
                <p class="metric-val">4+ Yrs</p>
                <p class="metric-lbl">Corporate coaching</p>
              </div>
              <div>
                <p class="metric-val">4 Tracks</p>
                <p class="metric-lbl">Focused departments</p>
              </div>
              <div>
                <p class="metric-val">1-on-1</p>
                <p class="metric-lbl">Mock &amp; resume feedback</p>
              </div>
            </div>
          </div>

          <div class="roadmap-card">
            <div class="roadmap-header">
              <div>
                <p style="font-size:0.7rem;font-weight:700;text-transform:uppercase;letter-spacing:0.08em;color:#64748b;">Structured Roadmap</p>
                <h2 style="font-size:1.1rem;font-weight:700;margin-top:0.15rem;">4 Steps to Offer Readiness</h2>
              </div>
              <span class="batch-pill">2026 &amp; 2027 Batches</span>
            </div>
            <div class="roadmap-list">{roadmap_items}</div>
            <div class="roadmap-footer">
              <span style="display:inline-flex;align-items:center;gap:0.4rem;font-weight:600;">
                <span style="color:#059669;display:inline-flex;">{ICONS["check"]}</span> Live Online Batches
              </span>
              <a href="#stories" style="color:#2563eb;font-weight:600;">See placements &rarr;</a>
            </div>
          </div>
        </div>

        <div class="hiring-strip">
          <p style="font-size:0.75rem;font-weight:700;text-transform:uppercase;letter-spacing:0.08em;color:#64748b;">Candidates recently placed at</p>
          <div class="company-names">
            <span>Cognizant</span>
            <span>Virtusa</span>
            <span>Revolut</span>
          </div>
        </div>
      </div>
    </section>

    <section id="programs" class="section-programs">
      <div class="container">
        <p class="eyebrow">Training Departments</p>
        <h2 class="section-title">Courses Offered</h2>
        <p class="section-lead">Choose a dedicated department to view the full curriculum, program outcomes, and batch registration link.</p>
        <div class="cards-grid-4">{course_cards}</div>
      </div>
    </section>

    <section id="stories" class="section-stories">
      <div class="container">
        <p class="eyebrow">Candidate Outcomes</p>
        <h2 class="section-title">Success Stories</h2>
        <p class="section-lead">Experiences shared by candidates placed across Cognizant, Virtusa, and Revolut. Click any profile card to read the full story.</p>
        <div class="filter-tabs">{filter_buttons}</div>
      </div>

      <div id="marquee-all" class="marquee-mask">
        <div class="marquee-track marquee-left">{row1_html}</div>
        <div class="marquee-track marquee-right">{row2_html}</div>
      </div>
      <div id="marquee-filtered" class="marquee-mask" style="display:none;">
        <div id="marquee-filtered-track" class="marquee-track marquee-left"></div>
      </div>
      <p style="text-align:center;font-size:0.78rem;color:#64748b;font-weight:500;margin-top:0.5rem;">
        Click any card to read the full testimonial · Hover to pause
      </p>
    </section>

    <section id="faq" class="section-faq">
      <div class="container">
        <div class="faq-grid">
          <div>
            <p class="eyebrow">Our Coaching Approach</p>
            <h2 class="section-title">Built around real hiring standards</h2>
            <p class="section-lead" style="margin-bottom:1.5rem;">
              Instead of generic theory, K Stone Consultant focuses on what recruiters actually test: timed problem-solving, clean project communication, and calm interview execution.
            </p>
            {audience_html}
            <div style="padding-top:0.5rem;">
              <a href="{_esc(CONSULTATION_FORM_URL)}" target="_blank" rel="noopener noreferrer" class="btn-primary btn-sm">Schedule a Free Consultation</a>
            </div>
          </div>

          <div>
            <p class="eyebrow">Common Questions</p>
            <h3 class="section-title" style="margin-bottom:1.5rem;">Frequently Asked Questions</h3>
            {faqs_html}
          </div>
        </div>
      </div>
    </section>

    <!-- Candidate Story Modal -->
    <div id="story-modal" class="modal-backdrop" role="dialog" aria-modal="true">
      <div class="modal-box" onclick="event.stopPropagation()">
        <button type="button" class="modal-close" onclick="closeStoryModal()" aria-label="Close modal">{ICONS["close"]}</button>
        <div style="display:flex;align-items:flex-start;gap:1rem;margin-bottom:1.5rem;padding-right:2rem;">
          <div id="story-avatar" style="width:4rem;height:4rem;border-radius:1rem;background:linear-gradient(135deg,#2563eb,#4f46e5);color:#fff;font-weight:700;font-size:1.25rem;display:flex;align-items:center;justify-content:center;flex-shrink:0;"></div>
          <div>
            <div style="display:flex;flex-wrap:wrap;gap:0.5rem;margin-bottom:0.4rem;">
              <span id="story-company" class="dept-badge"></span>
              <span style="display:inline-flex;align-items:center;gap:0.3rem;font-size:0.7rem;font-weight:600;color:#065f46;background:#ecfdf5;border:1px solid #a7f3d0;padding:0.15rem 0.6rem;border-radius:9999px;">
                {ICONS["check_circle"]} Placement Milestone
              </span>
            </div>
            <h3 id="story-name" style="font-size:1.35rem;font-weight:800;color:#0f172a;"></h3>
            <p id="story-role" style="font-size:0.875rem;font-weight:600;color:#2563eb;margin-top:0.15rem;"></p>
          </div>
        </div>
        <div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:1rem;padding:1.25rem;margin-bottom:1.25rem;">
          <p id="story-text" style="color:#334155;font-size:0.98rem;line-height:1.65;font-style:italic;"></p>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:0.75rem;margin-bottom:1.25rem;">
          <div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:0.75rem;padding:0.75rem;">
            <span style="font-size:0.72rem;color:#64748b;display:block;">Company</span>
            <span id="story-meta-company" style="font-weight:700;font-size:0.875rem;"></span>
          </div>
          <div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:0.75rem;padding:0.75rem;">
            <span style="font-size:0.72rem;color:#64748b;display:block;">Preparation Focus</span>
            <span id="story-meta-track" style="font-weight:700;font-size:0.875rem;"></span>
          </div>
        </div>
        <div style="padding-top:1rem;border-top:1px solid #f1f5f9;display:flex;justify-content:space-between;align-items:center;">
          <div style="display:flex;align-items:center;gap:0.5rem;">
            <button type="button" onclick="stepStory(-1)" class="btn-secondary" style="padding:0.5rem;width:2.25rem;height:2.25rem;" title="Previous Candidate">{ICONS["chevron_left"]}</button>
            <button type="button" onclick="stepStory(1)" class="btn-secondary" style="padding:0.5rem;width:2.25rem;height:2.25rem;" title="Next Candidate">{ICONS["chevron_right"]}</button>
            <span id="story-counter" style="font-size:0.75rem;color:#64748b;font-weight:500;margin-left:0.25rem;"></span>
          </div>
          <button type="button" onclick="closeStoryModal()" class="btn-secondary btn-xs">Done</button>
        </div>
      </div>
    </div>

    <script>
      const ALL_STORIES = {testimonials_json};
      let activeCompanyFilter = 'All';
      let currentStoryIdx = 0;

      function getFilteredStories() {{
        return activeCompanyFilter === 'All'
          ? ALL_STORIES
          : ALL_STORIES.filter((s) => s.company === activeCompanyFilter);
      }}

      function trackLabel(company) {{
        if (company === 'Cognizant') return 'Placement & Technical Training';
        if (company === 'Virtusa') return 'Technical & Assessment Prep';
        if (company === 'Revolut') return 'Interview & Career Readiness';
        return 'Career Coaching Track';
      }}

      function filterStories(company, btn) {{
        activeCompanyFilter = company;
        document.querySelectorAll('.filter-tab').forEach((b) => b.classList.remove('active'));
        btn.classList.add('active');
        const allEl = document.getElementById('marquee-all');
        const filtEl = document.getElementById('marquee-filtered');
        if (company === 'All') {{
          allEl.style.display = 'block';
          filtEl.style.display = 'none';
        }} else {{
          const list = getFilteredStories();
          const doubled = list.concat(list).concat(list);
          const track = document.getElementById('marquee-filtered-track');
          track.innerHTML = '';
          doubled.forEach((item) => {{
            const card = document.querySelector('.story-card[data-name="' + CSS.escape(item.name) + '"]');
            if (card) track.appendChild(card.cloneNode(true));
          }});
          allEl.style.display = 'none';
          filtEl.style.display = 'block';
        }}
      }}

      function renderStoryModal(idx) {{
        const list = getFilteredStories();
        if (!list.length) return;
        currentStoryIdx = (idx + list.length) % list.length;
        const item = list[currentStoryIdx];
        const initials = item.name.split(' ').filter(Boolean).map((p) => p[0]).join('').slice(0, 2).toUpperCase();
        document.getElementById('story-avatar').textContent = initials;
        document.getElementById('story-name').textContent = item.name;
        document.getElementById('story-role').textContent = item.role;
        document.getElementById('story-text').textContent = '"' + item.text + '"';
        document.getElementById('story-meta-company').textContent = item.company;
        document.getElementById('story-meta-track').textContent = trackLabel(item.company);
        const badge = document.getElementById('story-company');
        badge.textContent = item.company;
        badge.className = 'dept-badge ' + (item.company === 'Cognizant' ? 'accent-blue' : item.company === 'Virtusa' ? 'accent-amber' : 'accent-purple');
        document.getElementById('story-counter').textContent = (currentStoryIdx + 1) + ' of ' + list.length;
        document.getElementById('story-modal').classList.add('open');
      }}

      function openStoryByName(name) {{
        const list = getFilteredStories();
        const idx = list.findIndex((s) => s.name === name);
        renderStoryModal(idx >= 0 ? idx : 0);
      }}
      function stepStory(delta) {{ renderStoryModal(currentStoryIdx + delta); }}
      function closeStoryModal() {{ document.getElementById('story-modal').classList.remove('open'); }}
      document.getElementById('story-modal').addEventListener('click', closeStoryModal);

      function toggleFaq(btn) {{
        const item = btn.closest('.faq-item');
        const wasOpen = item.classList.contains('open');
        document.querySelectorAll('.faq-item').forEach((el) => {{
          el.classList.remove('open');
          el.querySelector('.faq-btn').setAttribute('aria-expanded', 'false');
        }});
        if (!wasOpen) {{
          item.classList.add('open');
          btn.setAttribute('aria-expanded', 'true');
        }}
      }}
    </script>
    """
    return _render_shell(
        "K Stone Consultant | Career Coaching & Placement Training",
        "K Stone Consultant — Practical placement training, technical mentorship, career development, and mock interview coaching for graduates and working professionals.",
        body,
        root_prefix="" if static_mode else "/",
        favicon_href="favicon.svg" if static_mode else "/favicon.svg",
    )


def render_department_page(department: dict, static_mode: bool = False) -> str:
    other_depts = [d for d in DEPARTMENTS if d["id"] != department["id"]]
    root_prefix = "../../index.html" if static_mode else "/"
    other_href = (
        (lambda dept_id: f"../{_esc(dept_id)}/index.html")
        if static_mode
        else (lambda dept_id: f"/department/{_esc(dept_id)}")
    )

    if department["form_url"]:
        reg_btn = f'<a href="{_esc(department["form_url"])}" target="_blank" rel="noopener noreferrer" class="btn-primary">Register Now {ICONS["external"]}</a>'
        reg_btn_full = f'<a href="{_esc(department["form_url"])}" target="_blank" rel="noopener noreferrer" class="btn-primary btn-sm btn-full">Register for {_esc(department["department"])} {ICONS["external"]}</a>'
    else:
        reg_btn = f'<button type="button" onclick="showPendingNotice()" class="btn-primary">Register Now {ICONS["external"]}</button>'
        reg_btn_full = f'<button type="button" onclick="showPendingNotice()" class="btn-primary btn-sm btn-full">Register for {_esc(department["department"])} {ICONS["external"]}</button>'

    modules_html = ""
    for idx, mod in enumerate(department["modules"], start=1):
        modules_html += f"""
        <div class="module-card">
          <div style="width:2rem;height:2rem;border-radius:9999px;background:#eff6ff;border:1px solid #bfdbfe;color:#1d4ed8;font-size:0.75rem;font-weight:700;display:flex;align-items:center;justify-content:center;margin-bottom:1rem;">
            0{idx}
          </div>
          <h3 style="font-weight:700;font-size:1.05rem;margin-bottom:0.5rem;">{_esc(mod['title'])}</h3>
          <p style="color:var(--text-muted);font-size:0.875rem;line-height:1.6;">{_esc(mod['details'])}</p>
        </div>
        """

    outcomes_html = "".join(
        f'<div style="display:flex;align-items:flex-start;gap:0.75rem;"><span style="color:#059669;margin-top:0.15rem;flex-shrink:0;">{ICONS["check_circle"]}</span><p style="font-size:0.875rem;color:#334155;font-weight:500;line-height:1.55;">{_esc(out)}</p></div>'
        for out in department["outcomes"]
    )

    others_html = ""
    for other in other_depts:
        others_html += f"""
        <a href="{other_href(other['id'])}" class="course-card accent-{_esc(other['accent'])}" style="padding:1.5rem;">
          <div>
            <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:0.75rem;">
              <span class="dept-badge">{_esc(other['department'])}</span>
              <span style="color:var(--icon-fg);">{ICONS[other['icon_key']]}</span>
            </div>
            <h3 style="font-size:1rem;">{_esc(other['title'])}</h3>
            <p style="color:var(--text-muted);font-size:0.78rem;line-height:1.5;margin-bottom:1rem;">{_esc(other['description'])}</p>
          </div>
          <span style="font-size:0.78rem;font-weight:600;color:#2563eb;display:inline-flex;align-items:center;gap:0.4rem;">
            View Department {ICONS["arrow_right"]}
          </span>
        </a>
        """

    body = f"""
    <main class="dept-page">
      <div class="container-narrow">
        <a href="{root_prefix}#programs" style="display:inline-flex;align-items:center;gap:0.5rem;font-size:0.875rem;font-weight:600;color:#475569;margin-bottom:1.75rem;">
          {ICONS["arrow_left"]} Back to Courses Offered
        </a>

        <div class="dept-hero-card accent-{_esc(department['accent'])}">
          <div style="display:flex;align-items:center;gap:0.75rem;margin-bottom:1.25rem;">
            <span class="dept-badge">{_esc(department['department'])}</span>
            <div class="dept-icon-box">{ICONS[department['icon_key']]}</div>
          </div>

          <h1 style="font-size:clamp(1.75rem,4vw,3rem);font-weight:800;letter-spacing:-0.025em;margin-bottom:0.9rem;">
            {_esc(department['title'])}
          </h1>
          <p style="font-size:1.1rem;font-weight:600;color:#1d4ed8;margin-bottom:1rem;">
            {_esc(department['tagline'])}
          </p>
          <p style="color:var(--text-muted);font-size:0.98rem;line-height:1.7;max-width:48rem;">
            {_esc(department['overview'])}
          </p>

          <div class="chips-grid">
            <div class="chip-card">
              <div class="chip-icon">{ICONS["clock"]}</div>
              <div>
                <span style="font-size:0.68rem;font-weight:700;color:#64748b;text-transform:uppercase;letter-spacing:0.06em;display:block;">Duration</span>
                <span style="font-size:0.9rem;font-weight:700;">{_esc(department['duration'])}</span>
              </div>
            </div>
            <div class="chip-card">
              <div class="chip-icon">{ICONS["laptop"]}</div>
              <div>
                <span style="font-size:0.68rem;font-weight:700;color:#64748b;text-transform:uppercase;letter-spacing:0.06em;display:block;">Format</span>
                <span style="font-size:0.9rem;font-weight:700;">{_esc(department['mode'])}</span>
              </div>
            </div>
            <div class="chip-card">
              <div class="chip-icon">{ICONS["graduation"]}</div>
              <div>
                <span style="font-size:0.68rem;font-weight:700;color:#64748b;text-transform:uppercase;letter-spacing:0.06em;display:block;">Ideal For</span>
                <span style="font-size:0.9rem;font-weight:700;">{_esc(department['ideal_for'])}</span>
              </div>
            </div>
          </div>

          <div style="display:flex;flex-wrap:wrap;gap:1rem;">
            {reg_btn}
            <a href="{_esc(CONSULTATION_FORM_URL)}" target="_blank" rel="noopener noreferrer" class="btn-secondary">
              Book a Consultation
            </a>
          </div>

          <div id="pending-notice" style="display:none;margin-top:1.25rem;padding:1rem;border-radius:1rem;background:#eff6ff;border:1px solid #bfdbfe;font-size:0.875rem;color:#334155;justify-content:space-between;align-items:center;gap:1rem;flex-wrap:wrap;">
            <span>The dedicated Google Form link for <strong>{_esc(department['title'])}</strong> will be attached here soon. You can still submit your interest via our general consultation form right now.</span>
            <a href="{_esc(CONSULTATION_FORM_URL)}" target="_blank" rel="noopener noreferrer" style="color:#1d4ed8;font-weight:700;display:inline-flex;align-items:center;gap:0.35rem;">
              Open Form {ICONS["external"]}
            </a>
          </div>
        </div>

        <div class="curriculum-grid">
          <div>
            <h2 style="font-size:1.5rem;font-weight:800;margin-bottom:1.25rem;">What You Will <span class="text-blue">Learn</span></h2>
            <div class="modules-grid">{modules_html}</div>
          </div>

          <div>
            <h2 style="font-size:1.5rem;font-weight:800;margin-bottom:1.25rem;">Program <span class="text-blue">Outcomes</span></h2>
            <div style="background:#ffffff;border:1px solid var(--border-mint);border-radius:1rem;padding:1.5rem;display:flex;flex-direction:column;gap:1rem;">
              {outcomes_html}
              <div style="padding-top:1rem;border-top:1px solid #eaf6ef;">
                {reg_btn_full}
              </div>
            </div>
          </div>
        </div>

        <div>
          <h2 style="font-size:1.25rem;font-weight:800;margin-bottom:1.25rem;">Explore Other Departments</h2>
          <div class="other-depts-grid">{others_html}</div>
        </div>
      </div>
    </main>

    <script>
      function showPendingNotice() {{
        const el = document.getElementById('pending-notice');
        if (el) el.style.display = 'flex';
      }}
    </script>
    """
    return _render_shell(
        f"{department['title']} | K Stone Consultant",
        department["tagline"],
        body,
        root_prefix=root_prefix,
        favicon_href="../../favicon.svg" if static_mode else "/favicon.svg",
    )
