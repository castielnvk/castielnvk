/* Ortaq skript: toya qalan vaxt sayğacı + "Təqvimə əlavə et" düyməsi.
 *
 * Səhifədə istifadə:
 *   <div data-countdown>
 *     <div data-cd-units>
 *       <span data-cd="days">--</span> gün
 *       <span data-cd="hours">--</span> saat
 *       <span data-cd="minutes">--</span> dəqiqə
 *       <span data-cd="seconds">--</span> saniyə
 *     </div>
 *     <p data-cd-message hidden></p>
 *   </div>
 *   <a data-calendar href="/assets/toy.ics">Təqvimə əlavə et</a>
 *   <a href="…bolt…" data-copy="Yeni İmperator Şadlıq Sarayı, Qara Qarayev m.">Bolt</a>   (copies the address on tap)
 *
 * [data-countdown] elementinə data-state="upcoming|live|past" yazılır.
 */
(function () {
  'use strict';

  // 26 Dekabr 2026, 18:00 Bakı vaxtı (UTC+4) — 23:00-a qədər
  var START = Date.UTC(2026, 11, 26, 14, 0, 0);
  var END = Date.UTC(2026, 11, 26, 19, 0, 0);

  var WAZE = 'https://waze.com/ul?ll=40.413536,49.931343&navigate=yes';
  var GOOGLE_CAL = 'https://calendar.google.com/calendar/render?action=TEMPLATE' +
    '&text=' + encodeURIComponent('Kamil və Afətin toy məclisi') +
    '&dates=20261226T140000Z/20261226T190000Z' +
    '&ctz=Asia/Baku' +
    '&location=' + encodeURIComponent('Yeni İmperator Şadlıq Sarayı, Qara Qarayev m., Bakı') +
    '&details=' + encodeURIComponent('Yol üçün Waze: ' + WAZE);

  var MESSAGES = {
    live: 'Məclis başladı — sizi gözləyirik!',
    past: 'Bizimlə olduğunuz üçün təşəkkür edirik!'
  };

  function each(selector, fn, scope) {
    Array.prototype.forEach.call((scope || document).querySelectorAll(selector), fn);
  }

  function pad(n) {
    return n < 10 ? '0' + n : String(n);
  }

  function render() {
    var now = Date.now();
    var state = now < START ? 'upcoming' : now < END ? 'live' : 'past';
    var left = Math.max(0, START - now);
    var parts = {
      days: String(Math.floor(left / 864e5)),
      hours: pad(Math.floor(left / 36e5) % 24),
      minutes: pad(Math.floor(left / 6e4) % 60),
      seconds: pad(Math.floor(left / 1e3) % 60)
    };

    each('[data-countdown]', function (box) {
      box.setAttribute('data-state', state);
      each('[data-cd]', function (el) {
        var value = parts[el.getAttribute('data-cd')];
        if (value !== undefined && el.textContent !== value) el.textContent = value;
      }, box);
      each('[data-cd-units]', function (el) {
        el.hidden = state !== 'upcoming';
      }, box);
      each('[data-cd-message]', function (el) {
        el.hidden = state === 'upcoming';
        if (state !== 'upcoming') el.textContent = MESSAGES[state];
      }, box);
    });

    return state;
  }

  function initCalendar() {
    // iPhone/iPad/Mac .ics faylını birbaşa Təqvimə əlavə edir; qalanlar üçün Google Calendar.
    var isApple = /iPhone|iPad|iPod|Macintosh/.test(navigator.userAgent);
    if (isApple) return;
    each('[data-calendar]', function (a) {
      a.href = GOOGLE_CAL;
      a.target = '_blank';
      a.rel = 'noopener';
    });
  }

  function copyText(text) {
    try {
      if (navigator.clipboard && window.isSecureContext) { navigator.clipboard.writeText(text); return; }
    } catch (e) {}
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.cssText = 'position:fixed;top:0;left:0;opacity:0';
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand('copy'); } catch (e) {}
    document.body.removeChild(ta);
  }

  function initCopy() {
    // Bolt has no public link that fills in the destination, so its button copies the address
    // (data-copy) on the way to the app; the guest pastes it into Bolt's destination field.
    each('[data-copy]', function (a) {
      a.addEventListener('click', function () { copyText(a.getAttribute('data-copy')); });
    });
  }

  function start() {
    initCalendar();
    initCopy();
    if (render() === 'past') return;
    var timer = setInterval(function () {
      if (render() === 'past') clearInterval(timer);
    }, 1000);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', start);
  } else {
    start();
  }
})();
