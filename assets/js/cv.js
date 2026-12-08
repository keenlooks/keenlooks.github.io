/* cv.js: the CV page's controls (/cv/). No libraries, storage, network.
   Hides only with .cv-off and .cv--brief (screen-only CSS): print is the full CV.

   URL hash grammar (the hash is untrusted input):
     #view=brief             the two-minute version
     #topic=<slug>           a topic filter (slug must be one of the chips' data-topic)
     #view=brief&topic=<slug> both; in the short version the filter waits until full
     #<id>                   a plain anchor of an element inside .cv
   Any other key or value is ignored. A hash with "=" is rewritten to canonical
   form (replaceState); a plain anchor is left alone. Hash text never reaches
   the DOM nor a selector (anchors go through getElementById only). */
(function () {
  'use strict';
  var root = document.querySelector('.cv');
  if (!root) return;

  var RM = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : null;
  function reduced() { return !!(RM && RM.matches); }
  var WORDS = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split(' ');
  function word(n) { return n <= 20 ? WORDS[n] : String(n); }
  function all(sel) { return Array.prototype.slice.call(root.querySelectorAll(sel)); }
  function visible(el) { return !!(el && el.isConnected && el.getClientRects().length); }

  var viewBtns = all('.cv-view__btn[data-view]');
  var viewStatus = root.querySelector('[data-view-status]');
  var chips = all('.cv-chip[data-topic]');
  var filterStatus = root.querySelector('[data-filter-status]');
  var rows = all('li.cv-item[data-topics]');
  var marks = all('.cv-tl__pt[data-topics]');
  var folds = all('details.cv-more[data-fold]');
  var noMatch = all('[data-nomatch]');
  var names = Object.create(null); /* slug -> display name, from the chips */
  chips.forEach(function (c) { names[c.getAttribute('data-topic')] = c.textContent.trim(); });

  var state = { view: 'full', topic: '' };
  var foldMemo = null; /* each fold's open state before a filter */
  var lastHash = location.hash;
  var touched = false, landings = 0; /* scrolled since the last landing */
  ['wheel', 'touchstart', 'keydown', 'pointerdown'].forEach(function (t) {
    window.addEventListener(t, function () { touched = true; }, { capture: true, passive: true });
  });

  /* -- hash -- */
  function parseHash(h) {
    var out = { anchor: '', view: '', topic: '', form: false };
    h = String(h || '').replace(/^#/, '');
    if (!h || h.length > 200) return out;
    if (h.indexOf('=') < 0) {
      try { out.anchor = decodeURIComponent(h); } catch (e) { out.anchor = ''; }
      return out;
    }
    out.form = true;
    h.split('&').forEach(function (part) {
      var i = part.indexOf('=');
      if (i < 1) return;
      var k = part.slice(0, i), v;
      try { v = decodeURIComponent(part.slice(i + 1)); } catch (e) { return; }
      if (k === 'view' && (v === 'brief' || v === 'full')) out.view = v;
      else if (k === 'topic' && v && Object.prototype.hasOwnProperty.call(names, v)) out.topic = v;
    });
    return out;
  }
  function stateHash() {
    var p = [];
    if (state.view === 'brief') p.push('view=brief');
    if (state.topic) p.push('topic=' + encodeURIComponent(state.topic));
    return p.length ? '#' + p.join('&') : '';
  }
  function writeHash() {
    var h = stateHash();
    if ((location.hash || '') === h) { lastHash = location.hash; return; }
    try { history.replaceState(history.state, '', location.pathname + location.search + h); } catch (e) { /* file:// or blocked */ }
    lastHash = location.hash;
  }
  /* an element of the page named by an anchor, or null (no selector is built) */
  function target(id) {
    if (!id) return null;
    var el = document.getElementById(id);
    return el && root.contains(el) ? el : null;
  }

  /* -- focus -- */
  /* If a change hid the element that had focus, focus the control instead. */
  function repair(was, control) {
    if (!was || was === document.body || !root.contains(was) || visible(was)) return;
    var pick = [control].concat(
      chips.filter(function (c) { return c.getAttribute('aria-pressed') === 'true'; }),
      viewBtns.filter(function (b) { return b.getAttribute('aria-pressed') === 'true'; }));
    for (var i = 0; i < pick.length; i++) {
      if (visible(pick[i])) { pick[i].focus({ preventScroll: true }); return; }
    }
  }
  function say(el, text) {
    if (!el) return;
    el.textContent = '';
    setTimeout(function () { el.textContent = text; }, 30);
  }

  /* -- topic filter -- */
  function phrase(slug) {
    var n = names[slug] || ''; /* "Malware detection" -> "malware detection", "LLMs in security" stays */
    return /^[A-Z][a-z]/.test(n) ? n.charAt(0).toLowerCase() + n.slice(1) : n;
  }
  function part(c, noun) {
    return c[0] === 0 ? 'no ' + noun : word(c[0]) + ' of ' + word(c[1]) + ' ' + noun;
  }
  function hasTopic(el, t) {
    return (' ' + (el.getAttribute('data-topics') || '') + ' ').indexOf(' ' + t + ' ') >= 0;
  }
  var cleared = false; /* "all" said once the visitor clears a filter */
  function applyFilter() {
    var t = state.view === 'brief' ? '' : state.topic; /* the short version has no filter row */
    chips.forEach(function (c) {
      c.setAttribute('aria-pressed', c.getAttribute('data-topic') === state.topic ? 'true' : 'false');
    });
    if (t && !foldMemo) foldMemo = folds.map(function (f) { return f.open; });
    folds.forEach(function (f, i) {
      var s = f.querySelector('summary');
      if (t) { f.open = true; if (s) s.classList.add('cv-off'); }
      else {
        if (s) s.classList.remove('cv-off');
        if (foldMemo) f.open = foldMemo[i];
      }
    });
    if (!t) foldMemo = null;
    var n = { pub: [0, 0], talk: [0, 0] };
    rows.forEach(function (r) {
      var on = !t || hasTopic(r, t);
      r.classList.toggle('cv-off', !on);
      var c = n[r.getAttribute('data-kind')];
      if (c) { c[1]++; if (on) c[0]++; }
    });
    marks.forEach(function (m) { m.classList.toggle('cv-dim', !!t && !hasTopic(m, t)); });
    noMatch.forEach(function (p) {
      var noun = p.getAttribute('data-nomatch');
      var c = n[noun === 'talks' ? 'talk' : 'pub'];
      var none = !!t && c[0] === 0;
      p.textContent = none ? 'No ' + noun + ' on ' + phrase(t) + '.' : '';
      p.classList.toggle('cv-nomatch--on', none);
    });
    /* hidden row in brief: line left alone; rewritten only on change */
    if (!filterStatus || state.view === 'brief') return;
    var msg = t ? 'Showing ' + part(n.pub, 'papers') + ' and ' + part(n.talk, 'talks') + ' on ' + phrase(t) + '.'
      : cleared ? 'Showing all ' + word(n.pub[1]) + ' papers and ' + word(n.talk[1]) + ' talks.' : '';
    filterStatus.classList.toggle('cv-filter__status--quiet', !t); /* "all" is read, takes no room */
    if (filterStatus.textContent !== msg) filterStatus.textContent = msg;
  }
  function setTopic(t, o) {
    o = o || {};
    var was = document.activeElement;
    t = t && Object.prototype.hasOwnProperty.call(names, t) ? t : '';
    if (!t && state.topic && o.user) cleared = true;
    state.topic = t;
    applyFilter();
    if (o.write !== false) writeHash();
    repair(was, o.control);
  }

  /* -- view switch -- */
  function setView(v, o) {
    o = o || {};
    v = v === 'brief' ? 'brief' : 'full';
    var was = document.activeElement;
    var changed = v !== state.view;
    var keep = o.keep && visible(o.keep) ? o.keep : null;
    var top0 = keep ? keep.getBoundingClientRect().top : 0;
    state.view = v;
    root.classList.toggle('cv--brief', v === 'brief');
    viewBtns.forEach(function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-view') === v ? 'true' : 'false');
    });
    applyFilter(); /* the switch stays where the visitor's finger or pointer is */
    if (keep && changed) {
      var d = keep.getBoundingClientRect().top - top0;
      if (Math.abs(d) > 0.5) window.scrollTo({ top: window.scrollY + d, behavior: 'instant' });
    }
    if (changed && o.announce) say(viewStatus, v === 'brief' ? 'Showing the two-minute version.' : 'Showing the full CV.');
    if (o.write !== false) writeHash();
    repair(was, o.control);
  }

  /* -- landing on an entry -- */
  function hiddenInBrief(el) { return !!(el.closest('[data-brief-hide]') || !el.closest('[data-brief]')); }
  function flash(el) {
    if (reduced() || !el.matches('.cv-entry, .cv-item')) return;
    el.classList.remove('cv-flash');
    void el.offsetWidth; /* restart the animation */
    el.classList.add('cv-flash');
    el.addEventListener('animationend', function done() {
      el.classList.remove('cv-flash');
      el.removeEventListener('animationend', done);
    });
  }
  /* Show the element (switch to full, clear a filter that hides it, open its
     folds), scroll to it, move focus to it, highlight it. */
  function land(el, o) {
    o = o || {};
    if (state.view === 'brief' && hiddenInBrief(el)) setView('full', { announce: true, write: false });
    if (state.topic && el.closest('.cv-off')) setTopic('', { write: false });
    for (var d = el.parentElement; d && d !== root; d = d.parentElement) {
      if (d.tagName === 'DETAILS' && !d.open) d.open = true;
    }
    /* A click pushes the anchor like a plain link when no view or filter is
       in the URL, else the URL keeps them; a landing from the URL leaves it. */
    if (o.push) {
      if (!state.topic && state.view === 'full') {
        if (location.hash !== '#' + el.id) {
          try { history.pushState(null, '', location.pathname + location.search + '#' + el.id); } catch (e) { /* blocked */ }
        }
        lastHash = location.hash;
      } else {
        writeHash();
      }
    }
    var smooth = !reduced() && !o.instant;
    el.scrollIntoView({ block: 'start', behavior: smooth ? 'smooth' : 'instant' });
    if (smooth) {
      /* the page moved under a smooth scroll (late layout): finish the
         landing, unless the visitor has scrolled */
      touched = false;
      var seq = ++landings;
      var fix = function () { /* once: at scrollend, else after 1.6 s */
        window.removeEventListener('scrollend', fix);
        if (seq !== landings) return;
        landings++;
        var t = el.getBoundingClientRect().top;
        if (!touched && (t < -2 || t > 48)) el.scrollIntoView({ block: 'start', behavior: 'instant' });
      };
      window.addEventListener('scrollend', fix);
      setTimeout(fix, 1600);
    }
    if (o.focus !== false) {
      if (!el.hasAttribute('tabindex')) el.setAttribute('tabindex', '-1');
      el.focus({ preventScroll: true });
    }
    flash(el);
  }

  /* In-page links inside the CV. The theme's smooth-scroll plugin binds every
     <a>; this capture listener on the root runs first and keeps it out. */
  root.addEventListener('click', function (e) {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest ? e.target.closest('a[href^="#"]') : null;
    if (!a || !root.contains(a)) return;
    var el = target(a.getAttribute('href').slice(1));
    if (!el) return;
    e.preventDefault();
    e.stopPropagation();
    if (a.hasAttribute('data-cv-full')) setView('full', { announce: true, write: false }); /* the rail's summary row */
    land(el, { push: true });
  }, true);

  viewBtns.forEach(function (b) {
    b.addEventListener('click', function () {
      setView(b.getAttribute('data-view'), { announce: true, keep: b, control: b });
    });
  });
  chips.forEach(function (c) {
    c.addEventListener('click', function () { setTopic(c.getAttribute('data-topic'), { user: true, control: c }); });
  });
  all('button[data-cv-full]').forEach(function (b) {
    b.addEventListener('click', function () {
      var el = target(b.getAttribute('data-cv-full'));
      setView('full', { announce: true, write: false });
      if (el) land(el, { push: true }); else writeHash();
    });
  });

  /* -- Ask about this CV (chat-widget.js KLChat hook) -- */
  var ask = root.querySelector('[data-cv-ask]');
  if (ask) {
    var askItem = ask.closest('li') || ask;
    var hook = function () { return window.KLChat && typeof window.KLChat.open === 'function' ? window.KLChat : null; };
    /* chat-widget.js (defer, after this) sets KLChat before DOMContentLoaded */
    var check = function () { askItem.classList.toggle('cv-off', !hook()); };
    if (document.readyState === 'complete') check(); else document.addEventListener('DOMContentLoaded', check);
    window.addEventListener('load', check);
    ask.addEventListener('click', function () {
      var k = hook();
      if (!k) return;
      k.open({
        suggestions: [
          'What does Keane work on at Anthropic?',
          'Which of his papers should I read first?',
          'Write a three-line bio to introduce him.'
        ],
        returnFocus: ask
      });
    });
  }

  /* -- state from the URL: on load, hashchange, back and forward -- */
  function fromHash(initial) {
    var p = parseHash(location.hash);
    lastHash = location.hash;
    if (p.anchor) {
      var el = target(p.anchor);
      if (!el) return; /* an unknown anchor: ignored */
      if (initial) {
        /* the browser has scrolled to a visible target; open a fold it sits in */
        var opened = false;
        for (var d = el.parentElement; d && d !== root; d = d.parentElement) {
          if (d.tagName === 'DETAILS' && !d.open) { d.open = true; opened = true; }
        }
        if (opened) el.scrollIntoView({ block: 'start', behavior: 'instant' });
      } else {
        land(el, {});
      }
      return;
    }
    setView(p.view || 'full', { write: false, announce: !initial });
    setTopic(p.topic, { write: false });
    if (p.form) writeHash();
  }
  function onNav() { if (location.hash !== lastHash) fromHash(false); }
  window.addEventListener('hashchange', onNav);
  window.addEventListener('popstate', onNav);
  fromHash(true);
})();
