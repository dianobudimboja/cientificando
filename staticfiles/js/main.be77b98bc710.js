document.addEventListener('DOMContentLoaded', () => {
  const toggle = document.querySelector('.nav-toggle');
  const links = document.querySelector('.nav-links');
  if (toggle && links) {
    toggle.addEventListener('click', () => {
      links.classList.toggle('open');
      const expanded = links.classList.contains('open');
      toggle.setAttribute('aria-expanded', String(expanded));
    });
    links.querySelectorAll('a').forEach(a =>
      a.addEventListener('click', () => links.classList.remove('open'))
    );
  }

  const reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && reveals.length) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('in');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.15 });
    reveals.forEach(el => io.observe(el));
  } else {
    reveals.forEach(el => el.classList.add('in'));
  }

  // Set current year in footer
  const yearEl = document.querySelector('[data-year]');
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  // Global Loader Logic
  const globalLoader = document.getElementById('global-loader');
  if (globalLoader) {
    // Hide loader when coming back from history cache (bfcache)
    window.addEventListener('pageshow', (e) => {
      if (e.persisted) {
        globalLoader.classList.remove('active');
      }
    });

    // Show loader on link clicks
    document.querySelectorAll('a').forEach(link => {
      link.addEventListener('click', function(e) {
        const isExternal = this.target === '_blank';
        const isHash = this.href.includes('#') && this.pathname === window.location.pathname;
        const isDownload = this.hasAttribute('download');
        const isJs = this.href.startsWith('javascript:');
        const isModified = e.ctrlKey || e.metaKey || e.shiftKey;

        // Only show loader for normal, same-tab page navigations
        if (!isExternal && !isHash && !isDownload && !isJs && !isModified && this.href) {
          globalLoader.classList.add('active');
        }
      });
    });

    // Show loader on form submissions
    document.querySelectorAll('form').forEach(form => {
      form.addEventListener('submit', () => {
        globalLoader.classList.add('active');
      });
    });
  }
});
