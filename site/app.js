// Die beiden Abläufe sind nur Demos und senden keine Daten.
const kaufen = document.getElementById('kaufen');
if (kaufen) {
  kaufen.disabled = false;
  kaufen.addEventListener('click', function () {
    document.getElementById('kauf-status').textContent =
      'Kauf simuliert. Es wurde nichts bestellt oder bezahlt.';
  });
}

const formular = document.getElementById('kontaktformular');
if (formular) {
  document.getElementById('kontaktfelder').disabled = false;
  formular.addEventListener('submit', function (event) {
    event.preventDefault();
    const felder = ['name', 'email', 'nachricht'];
    for (const id of felder) {
      const feld = document.getElementById(id);
      if (!feld.value.trim()) {
        feld.setCustomValidity('Bitte dieses Feld ausfüllen.');
        feld.reportValidity();
        return;
      }
    }
    formular.reset();
    document.getElementById('kontakt-status').textContent =
      'Nachricht simuliert. Es wurde nichts gesendet oder gespeichert.';
  });
  formular.addEventListener('input', function (event) {
    event.target.setCustomValidity('');
  });
}
