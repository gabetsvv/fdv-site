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
});
