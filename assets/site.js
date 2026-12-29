/* Bond site: Copy buttons and the cases slideshow. */
(() => {
  const copy = async (text) => {
    try {
      await navigator.clipboard.writeText(text);
      return true;
    } catch (e) {
      // Some browsers block the clipboard API; the older way still copies from a hidden text box.
      const t = document.createElement('textarea');
      t.value = text;
      t.setAttribute('readonly', '');
      t.style.cssText = 'position:fixed;top:0;left:0;opacity:0';
      document.body.appendChild(t);
      t.select();
      let ok = false;
      try { ok = document.execCommand('copy'); } catch (e2) { ok = false; }
      t.remove();
      return ok;
    }
  };
  const selectNear = (b, text) => {
    const el = [...(b.parentElement || document.body).querySelectorAll('*')]
      .find((x) => x !== b && x.textContent.trim() === text);
    if (!el) return;
    const r = document.createRange();
    r.selectNodeContents(el);
    getSelection().removeAllRanges();
    getSelection().addRange(r);
  };
  for (const b of document.querySelectorAll('[data-copy]')) {
    const label = b.textContent;
    b.addEventListener('click', async () => {
      const text = b.getAttribute('data-copy');
      if (await copy(text)) b.textContent = 'Copied';
      else { selectNear(b, text); b.textContent = 'Selected: copy it'; }
      setTimeout(() => { b.textContent = label; }, 2400);
    });
  }
  const slides = [...document.querySelectorAll('[data-slide]')];
  if (!slides.length) return;
  let at = 0;
  const show = (k, scroll) => {
    at = (k + slides.length) % slides.length;
    slides.forEach((s, j) => { s.hidden = j !== at; });
    if (scroll) {
      const top = slides[at].getBoundingClientRect().top;
      if (top < 0 || top > innerHeight * 0.6) slides[at].scrollIntoView({ block: 'start' });
    }
    history.replaceState(null, '', '#case-' + (at + 1));
  };
  document.addEventListener('click', (e) => {
    const t = e.target.closest('[data-slide-nav],[data-slide-go]');
    if (!t) return;
    if (t.dataset.slideNav === 'prev') show(at - 1, true);
    else if (t.dataset.slideNav === 'next') show(at + 1, true);
    else show(Number(t.dataset.slideGo) - 1, true);
  });
  const fromHash = (scroll) => {
    const m = location.hash.match(/^#case-([1-9])$/);
    if (m && Number(m[1]) <= slides.length) show(Number(m[1]) - 1, scroll);
  };
  addEventListener('hashchange', () => fromHash(true));
  fromHash(false);
})();
