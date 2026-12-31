(function () {
  var $ = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };
  document.documentElement.classList.add('js');
  var tabs = $('[role=tab]');
  function show(id, push) {
    if (!tabs.some(function (t) { return t.getAttribute('aria-controls') === id; })) return;
    tabs.forEach(function (t) {
      var on = t.getAttribute('aria-controls') === id;
      t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1;
    });
    $('.panel').forEach(function (p) { p.classList.toggle('on', p.id === id); });
    if (push) history.replaceState(null, '', '#' + id);
  }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { show(t.getAttribute('aria-controls'), true); });
    t.addEventListener('keydown', function (e) {
      var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (!d) return;
      var n = tabs[(i + d + tabs.length) % tabs.length]; n.focus(); n.click();
    });
  });
  show(location.hash.slice(1) || 'picks', false);

  $('.filter button').forEach(function (b) {
    b.addEventListener('click', function () {
      $('.filter button').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      $('.pick').forEach(function (p) { p.hidden = b.dataset.f !== 'all' && p.dataset.side !== b.dataset.f; });
    });
  });

  // Mark anything that is not from today, in New York time.
  var today = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/New_York' }).format(new Date());
  $('.stamp').forEach(function (s) { if (s.dataset.day < today) { s.classList.add('old'); s.append(' (not today)'); } });

  var RULES = 'Use all five of my inputs, fresh: 1) my screener, 2) today\'s news, 3) the market now (SPY against its 200 day average, events, market tide), 4) sector movers, 5) Unusual Whales calls and puts, with open interest to confirm.\n' +
    'My contract rules: Core is calls only, 45 to 60 days, delta 0.50 to 0.55, spread 3% or less. Tactical is 21 to 75 days, delta 0.40 to 0.60, spread 4% or less, break even within 5%, IV under 60%, open interest 2,000 or more, volume 100 or more. Calls need the stock above its 50 day, puts below it. No earnings in the next 8 days. Sell in 3 to 5 days, at up 50% or down 50%. If SPY is up to 3% under its 200 day, calls are half size. Below that, no calls.\n' +
    'Today\'s published picks are at https://carolinehutchins05-prog.github.io/options-desk/\n' +
    'Say which prices are live and which are closing marks, and say if an input was unavailable. Keep it brief. Do not place any trade.';
  function ask(q) {
    q = q.trim(); if (!q) { document.getElementById('q').focus(); return; }
    location.href = 'https://claude.ai/new?q=' + encodeURIComponent(q + '\n\n' + RULES);
  }
  document.getElementById('askf').addEventListener('submit', function (e) { e.preventDefault(); ask(document.getElementById('q').value); });
  $('.chips button,.askit').forEach(function (b) { b.addEventListener('click', function () { ask(b.dataset.q); }); });

  // A phone can keep an old copy open for hours. Look for a newer one on open, on return, and every 5 minutes.
  var mine = +document.body.dataset.build, last = 0;
  function check() {
    if (document.hidden || Date.now() - last < 60000) return;
    last = Date.now();
    fetch(location.pathname + '?t=' + last, { cache: 'no-store' }).then(function (r) { return r.ok ? r.text() : ''; }).then(function (h) {
      var m = h.match(/data-build="(\d+)"/), box = document.getElementById('q');
      if (!m || +m[1] <= mine || box.value.trim() || document.activeElement === box) return;
      if (location.search === '?b=' + m[1]) return;
      location.replace(location.pathname + '?b=' + m[1] + location.hash);
    }).catch(function () {});
  }
  check(); setInterval(check, 300000);
  document.addEventListener('visibilitychange', check);
  window.addEventListener('pageshow', check);
})();
