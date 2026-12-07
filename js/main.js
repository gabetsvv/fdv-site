// Мобильное меню
document.addEventListener('DOMContentLoaded', () => {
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
    // Метка: контейнер сбоку с белым логотипом FDV и хвостиком-указателем
    const logoEl = document.querySelector('.logo img');
    const logo = logoEl ? logoEl.getAttribute('src') : 'img/logo.png';
    const pinSvg = n => {
      const ribs = Array.from({ length: 15 }, (_, i) => `<line x1="${6 + i * 4}" y1="6" x2="${6 + i * 4}" y2="32"/>`).join('');
      return `<svg viewBox="0 0 68 48" width="68" height="48" aria-hidden="true">
        <defs><filter id="pinw${n}" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  -.5 -.5 -.5 0 1.35"/><feComposite in2="SourceAlpha" operator="in"/></filter></defs>
        <path d="M27 36 L34 47 L41 36 Z" fill="#0f2e5c"/>
        <rect x="2" y="2" width="64" height="34" rx="3" fill="#1a7fc4" stroke="#fff" stroke-width="2"/>
        <g stroke="rgba(255,255,255,.22)" stroke-width="1.6">${ribs}</g>
        <rect x="3" y="3" width="62" height="3.5" fill="#146aa8"/><rect x="3" y="31.5" width="62" height="3.5" fill="#146aa8"/>
        <rect x="3" y="3" width="4" height="4" fill="#0f2e5c"/><rect x="61" y="3" width="4" height="4" fill="#0f2e5c"/>
        <rect x="3" y="31" width="4" height="4" fill="#0f2e5c"/><rect x="61" y="31" width="4" height="4" fill="#0f2e5c"/>
        <image href="${logo}" x="14" y="9.5" width="40" height="18.6" filter="url(#pinw${n})"/>
      </svg>`;
    };
    const markers = {};
    pts.forEach(p => {
      const icon = L.divIcon({ className: 'map-pin', html: pinSvg(p.n), iconSize: [68, 48], iconAnchor: [34, 48], popupAnchor: [0, -44] });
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
