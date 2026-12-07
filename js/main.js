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
    const markers = {};
    pts.forEach(p => {
      const icon = L.divIcon({ className: 'map-pin', html: '<span><em>' + p.n + '</em></span>', iconSize: [38, 46], iconAnchor: [19, 46], popupAnchor: [0, -42] });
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
