'use strict';
// Ausschließlich browserlokale Interaktionen. Keine Netzwerkaufrufe.
document.documentElement.classList.add('js');
const $ = (selector, parent = document) => parent.querySelector(selector);
const $$ = (selector, parent = document) => [...parent.querySelectorAll(selector)];
const plans = {
  solo: { name: 'Taktvio Solo', price: 39, people: '1 Person · bis zu 2 eigene Geräte' },
  team: { name: 'Taktvio Team', price: 99, people: '3 Personen · jeweils bis zu 2 eigene Geräte' }
};
const euro = value => new Intl.NumberFormat('de-AT', {style: 'currency', currency: 'EUR'}).format(value);
let volatileCart = null;
const safeStorage = {
  read(storage, key) { try { return window[storage].getItem(key); } catch { return null; } },
  write(storage, key, value) { try { window[storage].setItem(key, value); return true; } catch { return false; } },
  remove(storage, key) { try { window[storage].removeItem(key); } catch { /* storage may be unavailable */ } }
};
function getCart() {
  const value = safeStorage.read('sessionStorage', 'taktvio-cart');
  return Object.hasOwn(plans, value) ? value : volatileCart;
}
function setCart(plan) {
  volatileCart = plan;
  if (plan) safeStorage.write('sessionStorage', 'taktvio-cart', plan);
  else safeStorage.remove('sessionStorage', 'taktvio-cart');
  updateCart();
}
function updateCart() {
  $$('[data-cart-count]').forEach(el => {
    const selected = Boolean(getCart());
    el.textContent = selected ? '1' : '0';
    el.closest('a').setAttribute('aria-label', selected ? 'Demo-Warenkorb, 1 ausgewählte Lizenz' : 'Demo-Warenkorb, leer');
  });
}
let toastTimeout;
function announce(message) {
  const node = $('#site-status');
  if (!node) return;
  node.textContent = message;
  clearTimeout(toastTimeout);
  toastTimeout = setTimeout(() => { node.textContent = ''; }, 6500);
}
const navToggle = $('#nav-toggle');
navToggle?.addEventListener('click', () => {
  const open = navToggle.getAttribute('aria-expanded') !== 'true';
  navToggle.setAttribute('aria-expanded', String(open));
  $('#nav-links').classList.toggle('open', open);
  navToggle.textContent = open ? 'Schließen' : 'Menü';
});
$$('#nav-links a').forEach(a => a.addEventListener('click', () => {
  if (!window.matchMedia('(max-width:760px)').matches) return;
  navToggle.setAttribute('aria-expanded', 'false');
  $('#nav-links').classList.remove('open');
  navToggle.textContent = 'Menü';
}));
$$('[data-add]').forEach(button => button.addEventListener('click', () => {
  const plan = button.dataset.add;
  if (!Object.hasOwn(plans, plan)) return;
  setCart(plan);
  localEvent('Lizenz gewählt');
  // Native navigation keeps a useful history and works with Pages subdirectories.
  window.location.href = 'warenkorb.html';
}));
updateCart();

// Fokustimer: Zeit aus Zeitstempeln berechnen, damit Hintergrund-Tabs nicht driften.
if ($('#timer')) {
  let duration = 25 * 60, remaining = duration, end = null, interval = null;
  const output = $('#timer'), start = $('#timer-start'), caption = $('#timer-caption');
  const render = () => {
    const minutes = Math.floor(remaining / 60), seconds = remaining % 60;
    output.textContent = `${String(minutes).padStart(2,'0')}:${String(seconds).padStart(2,'0')}`;
  };
  const stop = () => { clearInterval(interval); interval = null; end = null; };
  const tick = () => {
    remaining = Math.max(0, Math.ceil((end - Date.now()) / 1000));
    render();
    if (remaining === 0) {
      stop(); start.textContent = 'Neue Fokusphase'; caption.textContent = 'Zeit für eine Pause';
      announce('Fokusphase beendet. Zeit für eine Pause.');
    }
  };
  start.addEventListener('click', () => {
    if (interval) {
      tick(); stop(); start.textContent = 'Fokus fortsetzen'; caption.textContent = 'Kurz durchatmen';
      announce('Fokusphase pausiert.');
    } else {
      if (remaining <= 0) remaining = duration;
      end = Date.now() + remaining * 1000;
      interval = setInterval(tick, 250);
      start.textContent = 'Fokus pausieren'; caption.textContent = 'Du bist im Fokus';
      announce('Fokusphase gestartet.'); localEvent('Fokus gestartet');
    }
  });
  $('#timer-reset').addEventListener('click', () => {
    stop(); remaining = duration; render(); start.textContent = 'Fokus starten';
    caption.textContent = 'Nur dieser Moment'; announce('Timer zurückgesetzt.');
  });
  $$('[data-minutes]').forEach(button => button.addEventListener('click', () => {
    stop(); duration = Number(button.dataset.minutes) * 60; remaining = duration; render();
    $$('[data-minutes]').forEach(b => b.setAttribute('aria-pressed', String(b === button)));
    start.textContent = 'Fokus starten'; caption.textContent = 'Nur dieser Moment';
    announce(`${button.dataset.minutes} Minuten Fokusdauer gewählt.`);
  }));
}

// Datenschutz-Demo: optionale Statistik nur im Arbeitsspeicher, keine Kennung, kein Versand.
let demoEvents = [];
let consent = false;
try {
  const saved = JSON.parse(safeStorage.read('localStorage', 'taktvio-privacy'));
  if (saved && typeof saved.analytics === 'boolean' && Number.isFinite(saved.expires) && saved.expires > Date.now()) consent = saved.analytics;
  else if (saved) safeStorage.remove('localStorage', 'taktvio-privacy');
} catch { safeStorage.remove('localStorage', 'taktvio-privacy'); }
function localEvent(name) {
  if (consent) { demoEvents.push(name); if (demoEvents.length > 100) demoEvents.shift(); }
  updatePrivacyStatus();
}
function updatePrivacyStatus() {
  const text = $('#privacy-status');
  if (text) text.textContent = `Optionale Demo-Statistik: ${consent ? 'aktiv' : 'aus'}. Ereignisse in diesem Seitenaufruf: ${demoEvents.length}. Es werden keine Daten übertragen.`;
}
const privacyDialog = $('#privacy-dialog');
let privacyOpener;
$$('[data-privacy-open]').forEach(button => button.addEventListener('click', () => {
  privacyOpener = button;
  $('#privacy-analytics').checked = consent;
  updatePrivacyStatus();
  privacyDialog.showModal();
}));
function closePrivacy() { privacyDialog.close(); privacyOpener?.focus(); }
$('#privacy-save')?.addEventListener('click', () => savePrivacy($('#privacy-analytics').checked));
$('#privacy-reject')?.addEventListener('click', () => savePrivacy(false));
$('#privacy-close')?.addEventListener('click', closePrivacy);
function savePrivacy(enabled) {
  consent = enabled;
  if (!enabled) demoEvents = [];
  const stored = safeStorage.write('localStorage', 'taktvio-privacy', JSON.stringify({analytics: enabled, expires: Date.now() + 180 * 86400000}));
  updatePrivacyStatus(); closePrivacy();
  announce(`Datenschutzauswahl ${stored ? 'gespeichert' : 'nur für diesen Seitenaufruf übernommen'}. Demo-Statistik ${enabled ? 'aktiviert' : 'ausgeschaltet'}.`);
}
$('#privacy-clear')?.addEventListener('click', () => {
  consent = false; demoEvents = []; safeStorage.remove('localStorage', 'taktvio-privacy');
  $('#privacy-analytics').checked = false; updatePrivacyStatus();
  $('#privacy-storage-message').textContent = 'Auswahl gelöscht. Optionale Demo-Statistik bleibt ausgeschaltet.';
});
privacyDialog?.addEventListener('close', () => { $('#privacy-storage-message').textContent = ''; });

// Demo-Kontaktformular: kein form action, keine personenbezogenen Daten im Speicher.
const contact = $('#contact-form');
if (contact) {
  // Ohne JavaScript ist das Feldset deaktiviert, damit auch dann nichts versendet wird.
  $('#contact-fields').disabled = false;
  contact.noValidate = true;
  const fields = [$('#contact-name'), $('#contact-email'), $('#contact-message')];
  contact.addEventListener('submit', event => {
    event.preventDefault();
    let firstInvalid;
    fields.forEach(field => {
      const valid = field.checkValidity() && field.value.trim().length > 0;
      field.setAttribute('aria-invalid', String(!valid));
      const error = $(`#${field.id}-error`);
      error.textContent = valid ? '' : field.id === 'contact-email' ? 'Bitte eine gültige E-Mail-Adresse eingeben.' : field.id === 'contact-message' ? 'Bitte eine Nachricht mit mindestens 10 Zeichen eingeben.' : 'Bitte einen Namen eingeben.';
      if (!valid && !firstInvalid) firstInvalid = field;
    });
    const result = $('#contact-result');
    if (firstInvalid) {
      result.hidden = true; firstInvalid.focus();
      announce('Bitte die markierten Felder korrigieren. Es wurde nichts gesendet.');
      return;
    }
    result.hidden = false;
    result.textContent = 'Demo erfolgreich geprüft. Deine Nachricht wurde nicht versendet oder gespeichert. Für echten Kontakt verwende bitte den E-Mail-Link neben dem Formular.';
    contact.reset(); fields.forEach(f => f.removeAttribute('aria-invalid'));
    result.focus(); localEvent('Kontaktformular getestet');
  });
}

// Warenkorb und Bestellabschluss werden vollständig lokal simuliert.
if ($('#cart-content')) {
  const cartArea = $('#cart-content'), empty = $('#cart-empty'), success = $('#order-success');
  function renderCart() {
    const key = getCart(), plan = plans[key];
    cartArea.hidden = !plan; empty.hidden = Boolean(plan); success.hidden = true;
    if (!plan) return;
    $('#cart-plan').textContent = plan.name;
    $('#cart-people').textContent = plan.people;
    $('#cart-license').value = key;
    $$('[data-cart-price]').forEach(el => { el.textContent = euro(plan.price); });
    $('#cart-net').textContent = euro(plan.price / 1.2);
    $('#cart-tax').textContent = euro(plan.price - plan.price / 1.2);
    $('#license-check').checked = false;
    $('#order-error').textContent = '';
  }
  $('#cart-license').addEventListener('change', event => { setCart(event.target.value); renderCart(); announce('Lizenz und Preis aktualisiert.'); });
  $('#cart-remove').addEventListener('click', () => { setCart(null); renderCart(); $('#cart-empty-title').focus(); announce('Lizenz aus dem Warenkorb entfernt.'); });
  $('#checkout').addEventListener('submit', event => {
    event.preventDefault();
    if (!$('#license-check').checked) {
      $('#order-error').textContent = 'Bitte bestätige die Demo-Lizenzbedingungen.';
      $('#license-check').setAttribute('aria-invalid', 'true'); $('#license-check').focus(); return;
    }
    const plan = plans[getCart()]; if (!plan) return;
    const text = `TAKTVIO — DEMO-BESTELLBESTÄTIGUNG\n\nStudienprojekt 280.A69-2026W\nLizenz: ${plan.name}\n${plan.people}\nKonzeptpreis: ${euro(plan.price)} inkl. 20 % USt.\nTatsächlich zu bezahlen: 0,00 €\n\nKeine Rechnung, kein Vertrag, kein gültiger Software-Lizenzschlüssel.\nEs wurde nichts bestellt, bezahlt oder an einen Server versendet.\nEs wird keine Desktop-App bereitgestellt.\n\nGeplante Nutzungsrechte: Version 1 zeitlich unbefristet, privat und beruflich;\nFunktionsupdates in Version 1; gesetzliche Rechte bleiben unberührt.\nVollständige Konzeptbedingungen: lizenz.html auf der Projektwebsite.\n`;
    const blob = new Blob([text], {type:'text/plain;charset=utf-8'});
    const link = $('#receipt-download'); link.href = URL.createObjectURL(blob);
    $('#success-plan').textContent = plan.name;
    setCart(null); cartArea.hidden = true; empty.hidden = true; success.hidden = false;
    $('#success-title').focus(); localEvent('Demo-Bestellung abgeschlossen');
  });
  $('#license-check').addEventListener('change', () => { $('#license-check').removeAttribute('aria-invalid'); $('#order-error').textContent = ''; });
  renderCart();
}
