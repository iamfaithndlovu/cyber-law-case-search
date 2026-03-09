/**
 * SA Legal Case Search – Custom JavaScript
 */

/* ================================================================
   1. Dark / Light mode toggle
   ================================================================ */

(function initTheme() {
  const html        = document.documentElement;
  const toggle      = document.getElementById('themeToggle');
  const icon        = document.getElementById('themeIcon');
  const STORAGE_KEY = 'saLegalTheme';
  const DEFAULT_THEME = 'light';

  const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
  const stored = localStorage.getItem(STORAGE_KEY);
  const theme = stored || (prefersDark ? 'dark' : DEFAULT_THEME);

  applyTheme(theme);

  if (toggle) {
    toggle.addEventListener('click', () => {
      const current = html.getAttribute('data-bs-theme') || DEFAULT_THEME;
      const next = current === 'dark' ? DEFAULT_THEME : 'dark';
      applyTheme(next);
      localStorage.setItem(STORAGE_KEY, next);
    });
  }

  function applyTheme(t) {
    html.setAttribute('data-bs-theme', t);
    if (icon) {
      icon.className = t === 'dark' ? 'bi bi-sun-fill' : 'bi bi-moon-stars-fill';
    }
    if (toggle) {
      toggle.title = t === 'dark' ? 'Switch to light mode' : 'Switch to dark mode';
    }
  }
})();


/* ================================================================
   2. Search form validation
   ================================================================ */

document.addEventListener('DOMContentLoaded', function () {

  const heroForm = document.getElementById('heroSearchForm');
  if (heroForm) {
    heroForm.addEventListener('submit', function (e) {
      const kw = document.getElementById('heroKeyword');
      if (kw && kw.value.trim().length < 2) {
        e.preventDefault();
        kw.classList.add('is-invalid');
        let feedback = kw.nextElementSibling;
        if (!feedback || !feedback.classList.contains('invalid-feedback')) {
          feedback = document.createElement('div');
          feedback.className = 'invalid-feedback';
          kw.parentNode.insertBefore(feedback, kw.nextSibling);
        }
        feedback.textContent = 'Please enter at least 2 characters.';
        kw.focus();
      }
    });

    const heroKeyword = document.getElementById('heroKeyword');
    if (heroKeyword) {
      heroKeyword.addEventListener('input', function () {
        this.classList.remove('is-invalid');
      });
    }
  }

  // Date range validation
  const filterForm = document.getElementById('filterForm');
  if (filterForm) {
    filterForm.addEventListener('submit', function (e) {
      const start = filterForm.querySelector('[name="start_date"]');
      const end   = filterForm.querySelector('[name="end_date"]');
      if (start && end && start.value && end.value && start.value > end.value) {
        e.preventDefault();
        alert('Start date must not be after end date.');
        start.focus();
      }
    });
  }


  /* ================================================================
     3. Chart initialisation
     ================================================================ */

  const SA_CHARTS = window.SA_CHARTS;

  if (SA_CHARTS && typeof Chart !== 'undefined') {

    const isDark = document.documentElement.getAttribute('data-bs-theme') === 'dark';
    const textColor = isDark ? '#e9ecef' : '#495057';
    const gridColor = isDark ? 'rgba(255,255,255,0.08)' : 'rgba(0,0,0,0.06)';

    Chart.defaults.color = textColor;
    Chart.defaults.borderColor = gridColor;

    // Court distribution doughnut chart
    const courtCtx = document.getElementById('courtChart');
    if (courtCtx && SA_CHARTS.courts) {
      const labels = Object.keys(SA_CHARTS.courts);
      const data   = Object.values(SA_CHARTS.courts);
      const colours = [
        '#7c3aed','#1f497d','#0e6655','#117a65','#1a5276',
        '#6e2f8e','#c27c0e','#5d6d7e','#c0392b','#2874a6',
      ];
      new Chart(courtCtx, {
        type: 'doughnut',
        data: {
          labels,
          datasets: [{
            data,
            backgroundColor: colours.slice(0, labels.length),
            borderWidth: 2,
            borderColor: isDark ? '#1e2130' : '#fff',
          }],
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: {
              position: 'right',
              labels: { font: { size: 11 }, boxWidth: 12, padding: 10 },
            },
            tooltip: { callbacks: {
              label: ctx => ` ${ctx.label}: ${ctx.parsed} case${ctx.parsed !== 1 ? 's' : ''}`,
            }},
          },
        },
      });
    }

    // Year trend bar chart
    const yearCtx = document.getElementById('yearChart');
    if (yearCtx && SA_CHARTS.years) {
      const labels = Object.keys(SA_CHARTS.years).map(String);
      const data   = Object.values(SA_CHARTS.years);
      new Chart(yearCtx, {
        type: 'bar',
        data: {
          labels,
          datasets: [{
            label: 'Cases',
            data,
            backgroundColor: 'rgba(46, 117, 182, 0.7)',
            borderColor:     'rgba(31, 73, 125, 0.9)',
            borderWidth: 1.5,
            borderRadius: 4,
          }],
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          scales: {
            x: { grid: { display: false } },
            y: { beginAtZero: true, ticks: { stepSize: 1 } },
          },
          plugins: { legend: { display: false } },
        },
      });
    }
  }


  /* ================================================================
     4. Expand / collapse button icon toggle for full text
     ================================================================ */

  const fullTextCollapse = document.getElementById('fullText');
  if (fullTextCollapse) {
    fullTextCollapse.addEventListener('show.bs.collapse', function () {
      const btn = document.querySelector('[data-bs-target="#fullText"]');
      if (btn) {
        btn.innerHTML = '<i class="bi bi-chevron-up me-1"></i>Collapse';
      }
    });
    fullTextCollapse.addEventListener('hide.bs.collapse', function () {
      const btn = document.querySelector('[data-bs-target="#fullText"]');
      if (btn) {
        btn.innerHTML = '<i class="bi bi-chevron-down me-1"></i>Expand';
      }
    });
  }


  /* ================================================================
     5. Keyword highlight in results list
     ================================================================ */

  function highlightKeyword(containerSelector, keyword) {
    if (!keyword || keyword.length < 2) return;
    const container = document.querySelector(containerSelector);
    if (!container) return;
    const re = new RegExp(`(${escapeRegex(keyword)})`, 'gi');
    container.querySelectorAll('.case-excerpt, .case-title').forEach(el => {
      highlightTextNodes(el, re);
    });
  }

  /**
   * Walk the DOM tree and wrap matching text nodes with <mark> elements.
   * This avoids innerHTML manipulation and prevents XSS.
   */
  function highlightTextNodes(root, re) {
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null);
    const nodesToReplace = [];
    let node;
    while ((node = walker.nextNode())) {
      if (re.test(node.nodeValue)) {
        nodesToReplace.push(node);
      }
    }
    nodesToReplace.forEach(textNode => {
      re.lastIndex = 0;
      const frag = document.createDocumentFragment();
      let last = 0;
      let match;
      while ((match = re.exec(textNode.nodeValue)) !== null) {
        frag.appendChild(document.createTextNode(textNode.nodeValue.slice(last, match.index)));
        const mark = document.createElement('mark');
        mark.className = 'bg-warning-subtle text-dark px-0';
        mark.textContent = match[1];
        frag.appendChild(mark);
        last = match.index + match[1].length;
      }
      frag.appendChild(document.createTextNode(textNode.nodeValue.slice(last)));
      textNode.parentNode.replaceChild(frag, textNode);
    });
  }

  function escapeRegex(s) {
    return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  }

  // Read keyword from URL query string
  const params = new URLSearchParams(window.location.search);
  const kw = params.get('keyword');
  if (kw) highlightKeyword('#resultsList', kw);


  /* ================================================================
     6. Export button loading state
     ================================================================ */

  document.querySelectorAll('a[href*="/export/"]').forEach(link => {
    link.addEventListener('click', function () {
      const original = this.innerHTML;
      this.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span>Exporting…';
      setTimeout(() => { this.innerHTML = original; }, 4000);
    });
  });

});
