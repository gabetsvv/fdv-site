// Мобильное меню
document.addEventListener('DOMContentLoaded', () => {
  document.addEventListener('click', event => {
    if (event.target.closest('a[href^="tel:"]')) window.fdvGoal?.('phone_click');
  });
  document.querySelectorAll('form.form').forEach(form => {
    const status = form.querySelector('[role=status]');
    const button = form.querySelector('button[type=submit]');
    form.addEventListener('submit', async event => {
      event.preventDefault();
      if (button.disabled) return;
      const data = new FormData(form);
      const phone = data.get('phone').trim();
      status.hidden = false;
      if (!/^[\p{L}][\p{L}\p{M} .’'-]{0,59}$/u.test(data.get('name').trim())) {
        status.textContent = 'Проверьте имя. Укажите его буквами.';
        return;
      }
      if (!/^\+?[0-9 ()-]+$/.test(phone) || !/^\d{7,15}$/.test(phone.replace(/\D/g,''))) {
        status.textContent = 'Проверьте номер телефона.';
        return;
      }
      button.disabled = true;
      status.textContent = 'Отправляем заявку…';
      try {
        const response = await fetch('/callback.php', {method:'POST', body:data, signal:AbortSignal.timeout(20000)});
        if (response.status === 429) {
          status.textContent = 'Подождите 30 секунд перед повторной отправкой.';
          return;
        }
        if (!response.ok || !(await response.json()).ok) throw new Error();
        form.reset();
        window.fdvGoal?.('callback_success');
        status.textContent = 'Заявка отправлена! Мы вам перезвоним.';
      } catch {
        status.textContent = 'Не удалось подтвердить отправку. Позвоните нам по номеру +7 (926) 290-29-39.';
      } finally {
        button.disabled = false;
      }
    });
  });

  const burger = document.querySelector('.burger');
  const nav = document.querySelector('.nav');
  if (burger && nav) {
    burger.addEventListener('click', () => nav.classList.toggle('is-open'));
  }
  // На мобильных пункт с подменю раскрывается по тапу
  document.querySelectorAll('.nav__item.has-drop > .nav__link').forEach(link => {
    link.addEventListener('click', e => {
      if (window.innerWidth <= 960) {
        e.preventDefault();
        link.parentElement.classList.toggle('is-open');
      }
    });
  });

  // Прайс: переключатель 20 / 40 футов (запоминается в адресе: #20, #40)
  const tabs = document.querySelectorAll('.size-tab');
  const show = size => {
    tabs.forEach(t => { const on = t.dataset.size === size; t.classList.toggle('is-active', on); t.setAttribute('aria-selected', on); });
    document.querySelectorAll('.size-panel').forEach(p => { p.hidden = p.dataset.size !== size; });
  };
  tabs.forEach(t => t.addEventListener('click', () => { show(t.dataset.size); history.replaceState(null, '', '#' + t.dataset.size); }));
  if (tabs.length && ['20', '40'].includes(location.hash.slice(1))) show(location.hash.slice(1));

  // Терминалы на карте (Leaflet): метки с номерами, показать один / вернуть все
  document.querySelectorAll('.terminals').forEach(box => {
    const el = box.querySelector('.terminals__map');
    if (!el || !window.L) return;
    const pts = JSON.parse(el.dataset.points);
    const map = L.map(el, { scrollWheelZoom: false });
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 19,
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
    }).addTo(map);
    map.attributionControl.setPrefix('<a href="https://leafletjs.com">Leaflet</a>');
    // Метка: объёмный контейнер с логотипом (рисунок строится в build.py, лежит в <template>)
    const tpl = box.querySelector('.terminals__pin');
    const pinHtml = tpl ? tpl.innerHTML.trim() : '';
    const tmp = document.createElement('div'); tmp.innerHTML = pinHtml;
    const svg0 = tmp.querySelector('svg');
    const pw = +svg0.getAttribute('width'), ph = +svg0.getAttribute('height');
    const [ax, ay] = svg0.dataset.anchor.split(',').map(Number);
    const TIP = ph - ay + 16;                         // указатель: начинается под днищем (за контейнером) и выходит вниз за рисунок
    const pinSvg = n => pinHtml.replace(/PINID/g, 'pin' + n) +
      `<svg class="pin-tip" viewBox="0 0 16 ${TIP}" width="16" height="${TIP}" style="left:${ax - 8}px;top:${ay}px" aria-hidden="true">` +
      `<path d="M1 0 L8 ${TIP - 1} L15 0 Z" fill="#0f2e5c" stroke="#fff" stroke-width="1.5" stroke-linejoin="round"/></svg>`;
    const markers = {};
    pts.forEach(p => {
      const icon = L.divIcon({ className: 'map-pin', html: pinSvg(p.n), iconSize: [pw, ay + TIP], iconAnchor: [ax, ay + TIP - 1], popupAnchor: [0, -(ay + TIP - 4)] });
      markers[p.n] = L.marker([p.lat, p.lon], { icon }).addTo(map)
        .bindPopup('<b>' + p.n + '. ' + p.name + '</b><br>' + p.addr);
    });
    const bounds = L.latLngBounds(pts.map(p => [p.lat, p.lon]));
    const showAll = () => map.fitBounds(bounds, { padding: [50, 50] });
    showAll();
    const cards = box.querySelectorAll('.terminal');
    const select = n => cards.forEach(c => c.classList.toggle('is-active', c.dataset.n === String(n)));
    box.querySelectorAll('.terminal__show').forEach(btn => btn.addEventListener('click', () => {
      const n = btn.closest('.terminal').dataset.n, p = pts[n - 1];
      select(n);
      map.flyTo([p.lat, p.lon], 15, { duration: .8 });
      markers[n].openPopup();
    }));
    pts.forEach(p => markers[p.n].on('click', () => select(p.n)));
    const all = box.querySelector('.terminals__all');
    if (all) all.addEventListener('click', () => { select(0); map.closePopup(); showAll(); });
    map.on('click', () => map.scrollWheelZoom.enable());
  });
});
