(function () {
  // Theme: dark by default, light saved in localStorage
  var root = document.documentElement;
  var toggle = document.getElementById('theme-toggle');
  var label = document.getElementById('theme-label');
  var meta = document.querySelector('meta[name="theme-color"]');
  var syncTheme = function () {
    var light = root.getAttribute('data-theme') === 'light';
    if (label) label.textContent = light ? 'Tối' : 'Sáng';
    if (meta) meta.setAttribute('content', light ? '#faf9f5' : '#1a1918');
  };
  if (toggle) {
    toggle.addEventListener('click', function () {
      var light = root.getAttribute('data-theme') !== 'light';
      if (light) root.setAttribute('data-theme', 'light'); else root.removeAttribute('data-theme');
      try { localStorage.setItem('theme', light ? 'light' : 'dark'); } catch (e) {}
      syncTheme();
    });
  }
  syncTheme();

  // Category filter + search on the home page
  var list = document.getElementById('post-list');
  if (list) {
    var items = Array.prototype.slice.call(list.querySelectorAll('li'));
    var chips = Array.prototype.slice.call(document.querySelectorAll('.chip'));
    var search = document.getElementById('search');
    var empty = document.getElementById('empty');
    var current = 'all';
    var apply = function () {
      var q = (search.value || '').trim().toLowerCase();
      var shown = 0;
      items.forEach(function (li) {
        var ok = (current === 'all' || li.dataset.cat === current) && (!q || li.dataset.text.indexOf(q) !== -1);
        li.hidden = !ok;
        if (ok) shown++;
      });
      empty.hidden = shown !== 0;
    };
    chips.forEach(function (c) {
      c.addEventListener('click', function () {
        chips.forEach(function (x) { x.classList.remove('active'); });
        c.classList.add('active');
        current = c.dataset.cat;
        apply();
      });
    });
    search.addEventListener('input', apply);
  }

  // Keyboard shortcuts like claude.dev: H, C (AI Tự Sự), P (Tương Lai Phần Mềm), K (Thực Chiến AI Coding), A, O, S, T
  document.addEventListener('keydown', function (e) {
    var t = e.target;
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.isContentEditable)) {
      if (e.key === 'Escape') t.blur();
      return;
    }
    var k = e.key.toLowerCase();
    if (k === 's') {
      var s = document.getElementById('search');
      if (s) { e.preventDefault(); s.focus(); }
      return;
    }
    var link = document.querySelector('.nav [data-key="' + k + '"]');
    if (link) link.click();
  });

  var prose = document.getElementById('prose');
  if (!prose) return;

  // Table of contents from h2
  var toc = document.getElementById('toc');
  var heads = prose.querySelectorAll('h2');
  if (heads.length < 2) { toc.hidden = true; }
  else {
    var ul = toc.querySelector('ul');
    heads.forEach(function (h, i) {
      if (!h.id) h.id = 'muc-' + (i + 1);
      var li = document.createElement('li');
      var a = document.createElement('a');
      a.href = '#' + h.id;
      a.textContent = h.textContent;
      li.appendChild(a);
      ul.appendChild(li);
    });
  }

  // Code block labels + copy buttons
  prose.querySelectorAll('pre').forEach(function (pre) {
    var code = pre.querySelector('code');
    var lang = '';
    var holder = pre.parentElement && pre.parentElement.className ? pre.parentElement : pre;
    var m = ((code && code.className) + ' ' + (holder.className || '')).match(/language-([\w-]+)/);
    if (m) lang = m[1];
    var label = document.createElement('span');
    label.className = 'code-label';
    label.textContent = lang === 'prompt' ? 'Prompt' : ('Code' + (lang ? ' · ' + lang : ''));
    var btn = document.createElement('button');
    btn.className = 'copy-btn';
    btn.type = 'button';
    btn.textContent = 'Copy';
    btn.addEventListener('click', function () {
      var text = (code || pre).innerText;
      navigator.clipboard.writeText(text).then(function () {
        btn.textContent = 'Đã copy';
        setTimeout(function () { btn.textContent = 'Copy'; }, 1500);
      });
    });
    pre.appendChild(label);
    pre.appendChild(btn);
  });

  // Tables that scroll sideways can be reached and scrolled with the keyboard
  prose.querySelectorAll('table').forEach(function (t) {
    if (t.scrollWidth > t.clientWidth) t.tabIndex = 0;
  });

  // Reading progress bar
  var bar = document.getElementById('progress-bar');
  var onScroll = function () {
    var h = document.documentElement;
    var max = h.scrollHeight - h.clientHeight;
    bar.style.width = (max > 0 ? (h.scrollTop / max) * 100 : 0) + '%';
  };
  document.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
})();
