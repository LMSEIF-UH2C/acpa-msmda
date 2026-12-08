/* GoEPS: remembered language and theme (localStorage), browser language on first visit. */
(function () {
  var d = document.documentElement, PATHS = {fr: '/', ar: '/ar/', en: '/en/'}, THEMES = ['auto', 'light', 'dark'];
  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  d.className += ' js';
  var theme = get('goeps_theme');
  if (THEMES.indexOf(theme) < 0) theme = 'auto';
  d.setAttribute('data-theme', theme);
  if (d.hasAttribute('data-root')) {  // the French home page decides the language of a visit to "/"
    var lang = get('goeps_lang');
    if (!PATHS[lang]) {
      lang = 'fr';
      var prefs = navigator.languages || [navigator.language || ''];
      for (var i = 0; i < prefs.length; i++) {
        var base = String(prefs[i]).toLowerCase().split('-')[0];
        if (PATHS[base]) { lang = base; break; }
      }
    }
    if (lang !== 'fr') { location.replace(PATHS[lang] + location.search + location.hash); return; }
  }
  document.addEventListener('DOMContentLoaded', function () {
    var links = document.querySelectorAll('[data-lang]');
    for (var i = 0; i < links.length; i++) links[i].addEventListener('click', function () { set('goeps_lang', this.getAttribute('data-lang')); });
    var buttons = document.querySelectorAll('[data-theme-choice]');
    function mark() { for (var j = 0; j < buttons.length; j++) buttons[j].setAttribute('aria-pressed', String(buttons[j].getAttribute('data-theme-choice') === d.getAttribute('data-theme'))); }
    for (var k = 0; k < buttons.length; k++) buttons[k].addEventListener('click', function () {
      var choice = this.getAttribute('data-theme-choice'); d.setAttribute('data-theme', choice); set('goeps_theme', choice); mark();
    });
    mark();
  });
})();
