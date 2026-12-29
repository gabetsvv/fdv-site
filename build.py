#!/usr/bin/env python3
"""Генератор страниц сайта. Шапка и подвал общие — правятся здесь, затем: python3 build.py"""
import seo
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).parent


def _ver(path):
    """Версия файла по содержимому: после правки меняется ссылка, и браузер не берёт старый файл из кэша."""
    return hashlib.md5((ROOT / path).read_bytes()).hexdigest()[:8]


CSS_V, JS_V = _ver("css/style.css"), _ver("js/main.js")

COMPANY = "FDV"
TAGLINE = "Продажа контейнеров"
PHONE = "+7 (926) 290-29-39"
PHONE_TEL = "+79262902939"
EMAIL = "fdvcontainer@yandex.ru"
HOURS = "Пн–Вс, 9:00–20:00"
ADDRESS = "г. Дмитров"
ORG = "ИП Волков Пётр Андреевич"
INN = "500724243925"
OGRNIP = "324508100285690"

# (slug, название, [(slug, название), ...])
MENU = [
    ("catalog", "Контейнеры", [
        ("price", "Прайс-лист"), ("catalog", "Виды и типы контейнеров"),
        ("views", "Просмотр контейнеров")]),
    ("price", "Цены", []),
    ("services", "Услуги", [
        ("services/delivery", "Доставка контейнеров"), ("services/rent", "Аренда контейнеров"),
        ("services/transportation", "Перевозки контейнеров"), ("services/repair", "Ремонт контейнеров"),
        ("services/storage", "Хранение контейнеров")]),
    ("info", "Информация", [
        ("info/payment", "Оплата"), ("info/regions", "Регионы поставок"),
        ("info/dictionary", "Словарь терминов"),
        ("info/characteristics", "Характеристики контейнеров"), ("info/dimensions", "Габариты контейнеров")]),
    ("contacts", "Контакты", []),
]


def href(prefix, slug):
    return f"{prefix}{slug}/" if slug else (prefix or "./")


def header(prefix, active):
    items = []
    for slug, title, subs in MENU:
        cls = "nav__item" + (" has-drop" if subs else "") + (" is-active" if slug == active else "")
        caret = '<i class="nav__caret"></i>' if subs else ""
        drop = ""
        if subs:
            drop = '<ul class="nav__drop">' + "".join(
                f'<li><a href="{href(prefix, s)}">{t}</a></li>' for s, t in subs) + "</ul>"
        items.append(f'<li class="{cls}"><a class="nav__link" href="{href(prefix, slug)}">{title}{caret}</a>{drop}</li>')
    return f"""
<div class="topbar"><div class="container">
  <div class="topbar__group"><span>{ADDRESS}</span><span class="topbar__group--hide">{HOURS}</span></div>
  <div class="topbar__group"><a href="mailto:{EMAIL}">{EMAIL}</a><a class="topbar__group--hide" href="tel:{PHONE_TEL}">{PHONE}</a></div>
</div></div>
<header class="header"><div class="container header__row">
  <a class="logo" href="{href(prefix, '')}">
    <svg class="header__logo" viewBox="0 0 1010 470" role="img" aria-label="{COMPANY}">
      <defs>
        <filter id="logo-clear" color-interpolation-filters="sRGB">
          <!-- Fade only near-white pixels. Preserve the original RGB of the artwork. -->
          <feColorMatrix type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  -5 -5 -5 0 14.5"/>
          <feComposite in2="SourceAlpha" operator="in"/>
        </filter>
      </defs>
      <image href="{prefix}img/logo.png" width="1010" height="470" filter="url(#logo-clear)"/>
    </svg>
    <span class="logo__text">{COMPANY}<small>{TAGLINE}</small></span>
  </a>
  <nav class="nav"><ul class="nav__list">{''.join(items)}</ul></nav>
  <div class="header__contacts">
    <a class="header__phone" href="tel:{PHONE_TEL}">{PHONE}<small>{HOURS}</small></a>
    <a class="btn btn--accent btn--sm" href="{href(prefix, 'contacts')}">Заказать звонок</a>
  </div>
  <button class="burger" aria-label="Меню"><span></span></button>
</div></header>"""


def footer(prefix):
    cols = []
    for slug, title, subs in MENU:
        if slug in ("catalog", "services", "info"):
            links = subs[:6]
            cols.append(f"<div><h4>{title}</h4><ul>" + "".join(
                f'<li><a href="{href(prefix, s)}">{t}</a></li>' for s, t in links) + "</ul></div>")
    return f"""
<footer class="footer"><div class="container">
  <div class="footer__grid">
    <div>
      <a class="logo" href="{href(prefix, '')}"><img src="{prefix}img/logo.png" alt="{COMPANY}"></a>
      <p style="margin-top:18px"><a href="tel:{PHONE_TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a><br>{ADDRESS}<br>{HOURS}</p>
    </div>
    {''.join(cols)}
  </div>
  <div class="footer__bottom">
    <div class="footer__org"><span>© 2026 {COMPANY}. Все права защищены.</span><span>{ORG}</span><span>ИНН {INN}</span><span>ОГРНИП {OGRNIP}</span></div>
    <a href="#">Политика конфиденциальности</a>
  </div>
</div></footer>
<script src="{prefix}js/main.js?v={JS_V}"></script>"""


def indexable(slug):
    if slug in content.STOCK:
        return bool(content.STOCK[slug])
    return not slug or slug in content.PAGES


METRIKA = """<!-- Yandex.Metrika counter -->
<script>
(function(w, d) {
  if (!['fdvcontainer.ru', 'www.fdvcontainer.ru'].includes(location.hostname)) return;
  const id = 115758033;
  const ym = w.ym = w.ym || function() { (ym.a = ym.a || []).push(arguments); };
  ym.l = Date.now();
  const tag = d.createElement('script');
  tag.async = true;
  tag.src = 'https://mc.yandex.ru/metrika/tag.js?id=' + id;
  d.head.appendChild(tag);
  ym(id, 'init', {clickmap:true, trackLinks:true, accurateTrackBounce:true, webvisor:false});
  w.fdvGoal = function(goal) {
    try { w.ym(id, 'reachGoal', goal); } catch (e) { /* Analytics is optional. */ }
  };
})(window, document);
</script>
<!-- /Yandex.Metrika counter -->"""


def page(prefix, active, title, body, slug=""):
    return f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<link rel="icon" href="{prefix}favicon.ico" sizes="16x16 32x32 48x48">
<link rel="icon" type="image/png" sizes="96x96" href="{prefix}img/icons/fdv-96.png">
<link rel="apple-touch-icon" sizes="180x180" href="{prefix}img/icons/fdv-180.png">
<link rel="manifest" href="{prefix}site.webmanifest">
{METRIKA}
<meta name="viewport" content="width=device-width, initial-scale=1">
{seo.head(slug, title, indexable(slug), sys.modules[__name__])}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Montserrat:ital,wght@0,700;0,800;1,700;1,800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}css/style.css?v={CSS_V}">
</head>
<body>
{header(prefix, active)}
<main>
{body}
</main>
{footer(prefix)}
</body>
</html>
"""


CTA_HTML = """  <div class="cta">
    <div><h2>Нужна консультация?</h2><p>Оставьте телефон — перезвоним, ответим на вопросы и подберём контейнер.</p></div>
    <form class="form" method="post" action="https://fdvcontainer.ru/callback.php">
      <input type="hidden" name="website" value="">
      <input type="text" name="name" autocomplete="name" placeholder="Ваше имя" maxlength="60" required>
      <input type="tel" name="phone" autocomplete="tel" maxlength="25" placeholder="Телефон" required>
      <label class="form__consent">
        <input type="checkbox" name="personal_data_consent" required>
        <span>Соглашаюсь на обработку персональных данных</span>
      </label>
      <button class="btn btn--accent" type="submit">Перезвоните мне</button>
      <div role="status" hidden></div>
    </form>
  </div>
"""


HOME = """
<section class="hero">
  <video class="hero__video" autoplay muted loop playsinline preload="auto" poster="video/hero-poster.jpg" aria-hidden="true">
    <source src="video/hero.mp4" type="video/mp4">
  </video>
  <div class="container">
  <div class="hero__kicker">Контейнерная площадка FDV</div>
  <h1>Морские <span>контейнеры</span> с доставкой во все регионы ЦФО</h1>
  <p>Новые и б/у контейнеры 20 и 40 футов в Дмитрове и Московской области</p>
  <div class="hero__actions">
    <a class="btn btn--accent" href="catalog/">Выбрать контейнер</a>
    <a class="btn btn--ghost" href="contacts/">Оставить заявку</a>
  </div>
</div>
  <div class="hero__facts"><div class="container">
    <div class="hero__fact"><b>20′ · 40′ · 40′ HC</b><span>размеры в наличии на площадке</span></div>
    <div class="hero__fact"><b>Новые и б/у</b><span>состояние под вашу задачу и бюджет</span></div>
    <div class="hero__fact"><b>Регионы ЦФО</b><span>доставка во все регионы ЦФО</span></div>
  </div></div>
</section>

<section class="section"><div class="container">
  <div class="section__head">
    <h2 class="section__title">Почему выбирают нас</h2>
    <p class="section__lead">Контейнерная площадка в Дмитрове: подберём, забронируем и привезём контейнер в нужный день.</p>
  </div>
  <div class="features">
    <div class="feature"><div class="feature__num">20′/40′</div><h3>Контейнеры в наличии</h3><p>Стандартные и High Cube, новые и б/у.</p></div>
    <div class="feature"><div class="feature__num">ЦФО</div><h3>Доставка во все регионы ЦФО</h3><p>Собственная логистика, привезём в нужное место.</p></div>
    <div class="feature"><div class="feature__num">2 нед.</div><h3>Бронирование контейнера</h3><p>Возможность забронировать подходящий контейнер до 2-х недель.</p></div>
    <div class="feature"><div class="feature__num">7/7</div><h3>Без выходных</h3><p>Работаем каждый день с 9:00 до 20:00.</p></div>
  </div>
</div></section>

<section class="section section--soft"><div class="container">
  <div class="section__head">
    <h2 class="section__title">Морские контейнеры</h2>
    <a class="btn btn--outline btn--sm" href="catalog/">Весь каталог</a>
  </div>
CONTAINERS_HTML
</div></section>

<section class="section"><div class="container">
  <div class="section__head"><h2 class="section__title">Как мы работаем</h2></div>
  <div class="steps">
    <div class="step"><h3>Заявка</h3><p>Оставляете заявку на сайте или по телефону.</p></div>
    <div class="step"><h3>Подбор</h3><p>Подбираем контейнер под задачу и бюджет.</p></div>
    <div class="step"><h3>Условия оплаты</h3><p>Утверждаем условия и наиболее удобную форму оплаты.</p></div>
    <div class="step"><h3>Доставка</h3><p>Доставляем контейнер в запланированную дату.</p></div>
  </div>
</div></section>

TERMINALS_HTML<section class="section"><div class="container">
CTA_HTML</div></section>
"""


import math

CONTAINERS = [
    # название, подпись, длина, ширина, высота (м, внешние), объём м³, грузоподъёмность т
    ("20 футов", "Стандарт · 20′ DC", 6.06, 2.44, 2.59, "33,2", "до 28"),
    ("40 футов", "Стандарт · 40′ DC", 12.19, 2.44, 2.59, "67,7", "до 26,5"),
    ("40 футов High Cube", "Повышенный · 40′ HC", 12.19, 2.44, 2.90, "76,4", "до 26,5"),
]


_SVG_N = [0]


def container_svg(L, W, H, prefix="", dims=True, scale=22.0, size=(430, 250), uid=None, cls="cont__svg"):
    """Контейнер в проекции с размерными линиями. Масштаб общий, чтобы размеры сравнивались честно.
    dims=False — без размеров (маленькая модель, например метка на карте)."""
    _SVG_N[0] += 1
    uid = uid or f"c{_SVG_N[0]}"   # уникальные id градиентов: на странице несколько схем, часть в скрытых вкладках
    s = scale
    VW, VH = size
    uL = (math.cos(math.radians(16)) * s, math.sin(math.radians(16)) * s)
    uW = (-math.cos(math.radians(42)) * s * .8, math.sin(math.radians(42)) * s * .8)

    def P0(l, w, h):
        return (l * uL[0] + w * uW[0], l * uL[1] + w * uW[1] - h * s)

    # центрируем рисунок вместе с размерными подписями: слева подпись высоты, справа ширина, снизу длина
    corners = [P0(l, w, h) for l in (0, L) for w in (0, W) for h in (0, H)]
    mx = (52, 30, 6, 30) if dims else (2, 2, 2, 4)
    x0 = min(x for x, _ in corners) - mx[0]
    x1 = max(x for x, _ in corners) + mx[1]
    y0 = min(y for _, y in corners) - mx[2]
    y1 = max(y for _, y in corners) + mx[3]
    ox, oy = (VW - (x1 - x0)) / 2 - x0, (VH - (y1 - y0)) / 2 - y0

    def P(l, w, h):
        x, y = P0(l, w, h)
        return (ox + x, oy + y)

    def pts(ps):
        return " ".join(f"{x:.1f},{y:.1f}" for x, y in ps)

    def poly(ps, cls="", fill=None):
        f = f' fill="{fill}"' if fill else ""
        c = f' class="{cls}"' if cls else ""
        return f'<polygon{c}{f} points="{pts(ps)}"/>'

    def side(l1, l2, h1, h2, **k):      # прямоугольник на длинной стороне (w = W)
        return poly([P(l1, W, h1), P(l2, W, h1), P(l2, W, h2), P(l1, W, h2)], **k)

    def end(w1, w2, h1, h2, **k):       # прямоугольник на торце с дверями (l = L)
        return poly([P(L, w1, h1), P(L, w2, h1), P(L, w2, h2), P(L, w1, h2)], **k)

    def line(p1, p2, cls):
        return f'<line class="{cls}" x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}"/>'

    def fmt(v):
        return f"{v:.2f}".replace(".", ",")

    rail, post = .16, .14
    out = []
    # тень на земле
    out.append(poly([P(-.1, W + .9, 0), P(L + .5, W + .9, 0), P(L + .9, -.1, 0), P(L, -.3, 0), P(-.3, W, 0)],
                    fill="rgba(15,46,92,.28)").replace("<polygon", f'<polygon filter="url(#{uid}b)"'))
    # крыша: светлая, с поперечной гофрой
    out.append(poly([P(0, 0, H), P(L, 0, H), P(L, W, H), P(0, W, H)], "c-top"))
    n = int(L / .6)
    for k in range(1, n):
        l = L * k / n
        out.append(line(P(l, 0, H), P(l, W, H), "c-roof"))
    # длинная сторона: основа + гофра полосами
    out.append(side(0, L, 0, H, cls="c-side"))
    n = int(L / .28)
    for k in range(n):
        if k % 2:
            out.append(side(L * k / n, L * (k + 1) / n, rail, H - rail * .8, cls="c-cor"))
    out.append(side(0, L, 0, H, fill=f"url(#{uid}g)"))          # объём: светлее сверху, темнее снизу
    # логотип на боку белой «краской»: белый фон картинки становится прозрачным (фильтр {uid}w)
    lw = min(3.2, L * .46)
    lh = lw * 470 / 1010
    ex, ey = P((L - lw) / 2, W, (H + lh) / 2)
    m = f"matrix({uL[0]:.3f} {uL[1]:.3f} 0 {s:.3f} {ex:.1f} {ey:.1f})"
    out.append(f'<g transform="{m}"><image href="{prefix}img/logo.png" width="{lw:.2f}" height="{lh:.2f}" '
               f'preserveAspectRatio="xMidYMid meet" filter="url(#{uid}w)" opacity=".95"/></g>')
    # рама: нижняя и верхняя балки, угловые стойки
    out.append(side(0, L, 0, rail, cls="c-frame"))
    out.append(side(0, L, H - rail * .8, H, cls="c-frame c-frame--top"))
    out.append(side(0, post, 0, H, cls="c-frame"))
    out.append(side(L - post, L, 0, H, cls="c-frame"))
    # торец с дверями
    out.append(end(0, W, 0, H, cls="c-end"))
    out.append(end(0, W, 0, H, fill=f"url(#{uid}e)"))
    out.append(end(0, post, 0, H, cls="c-frame"))
    out.append(end(W - post, W, 0, H, cls="c-frame"))
    out.append(end(0, W, 0, rail * 1.4, cls="c-frame"))
    out.append(end(0, W, H - rail * 1.6, H, cls="c-frame"))
    out.append(line(P(L, W / 2, rail * 1.4), P(L, W / 2, H - rail * 1.6), "c-door"))
    for w in (W * .2, W * .38, W * .62, W * .8):                 # запорные штанги с кулачками и ручками
        out.append(line(P(L, w, rail * 1.4), P(L, w, H - rail * 1.6), "c-bar"))
        for h in (rail * 1.4, H - rail * 1.6 - .1):
            out.append(end(w - .05, w + .05, h, h + .1, cls="c-keeper"))
        out.append(line(P(L, w, H * .42), P(L, w + (.13 if w < W / 2 else -.13), H * .42), "c-handle"))
    for w in (post, W - post):                                    # петли
        for h in (.45, H * .38, H * .62, H - .45):
            out.append(end(w - .02, w + .07 if w < W / 2 else w + .02, h, h + .12, cls="c-keeper"))
    # угловые фитинги
    cs = .2
    for l1 in (0, L - cs):
        for h1 in (0, H - cs):
            out.append(side(l1, l1 + cs, h1, h1 + cs, cls="c-cast"))
    for w1 in (0, W - cs):
        for h1 in (0, H - cs):
            out.append(end(w1, w1 + cs, h1, h1 + cs, cls="c-cast"))
    # контур
    out.append(poly([P(0, 0, H), P(L, 0, H), P(L, 0, 0), P(L, W, 0), P(0, W, 0), P(0, W, H)], "c-edge"))
    out.append(line(P(L, W, 0), P(L, W, H), "c-edge"))

    def dim(p1, p2, off, label, anchor="middle"):
        (x1, y1), (x2, y2) = p1, p2
        x1, y1, x2, y2 = x1 + off[0], y1 + off[1], x2 + off[0], y2 + off[1]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
        if ang > 90 or ang < -90:
            ang += 180
        return (f'<line class="c-dim" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" marker-start="url(#{uid}a)" marker-end="url(#{uid}a)"/>'
                f'<text class="c-lbl" x="{mx:.1f}" y="{my:.1f}" text-anchor="{anchor}" transform="rotate({ang:.1f} {mx:.1f} {my:.1f}) translate(0 {14 if off[1] > 0 else -6})">{label}</text>')

    if dims:
      out.append(dim(P(0, W, 0), P(L, W, 0), (0, 14), f"{fmt(L)} м"))
      out.append(dim(P(L, W, 0), P(L, 0, 0), (11, 9), f"{fmt(W)} м"))
      a, c = P(0, W, 0), P(0, W, H)
      out.append(f'<line class="c-dim" x1="{a[0]-12:.1f}" y1="{a[1]:.1f}" x2="{c[0]-12:.1f}" y2="{c[1]:.1f}" marker-start="url(#{uid}a)" marker-end="url(#{uid}a)"/>'
               f'<text class="c-lbl" x="{a[0]-18:.1f}" y="{(a[1]+c[1])/2+4:.1f}" text-anchor="end">{fmt(H)} м</text>')
    defs = (f'<defs><marker id="{uid}a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="c-arrow"/></marker>'
            f'<linearGradient id="{uid}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></linearGradient>'
            f'<linearGradient id="{uid}e" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></linearGradient>'
            f'<filter id="{uid}w" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  -.5 -.5 -.5 0 1.35"/><feComposite in2="SourceAlpha" operator="in"/></filter>'
            f'<filter id="{uid}b" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="{4 * s / 22:.2f}"/></filter></defs>')
    ax, ay = P(L / 2, W / 2, 0)    # точка на земле под центром контейнера — якорь метки на карте
    return (f'<svg class="{cls}" viewBox="0 0 {VW} {VH}" width="{VW}" height="{VH}" data-anchor="{ax:.0f},{ay:.0f}" '
            f'role="img" aria-label="Габариты {fmt(L)} × {fmt(W)} × {fmt(H)} м">{defs}{"".join(out)}</svg>')


def containers_html(prefix="", target="catalog"):
    cards = []
    for name, sub, L, W, H, vol, load in CONTAINERS:
        f = lambda v: f"{v:.2f}".replace(".", ",")
        dest = href(prefix, target) + ("#" + name[:2] if target == "price" else "")
        cards.append(f"""    <a class="cont" href="{dest}">
      <div class="cont__img">{container_svg(L, W, H, prefix)}</div>
      <div class="cont__body">
        <span class="cont__sub">{sub}</span>
        <h3>{name}</h3>
        <dl class="cont__specs">
          <div><dt>Длина</dt><dd>{f(L)} м</dd></div>
          <div><dt>Ширина</dt><dd>{f(W)} м</dd></div>
          <div><dt>Высота</dt><dd>{f(H)} м</dd></div>
          <div><dt>Объём</dt><dd>{vol} м³</dd></div>
          <div><dt>Грузоподъёмность</dt><dd>{load} т</dd></div>
        </dl>
        <span class="card__link">{"Перейти к ценам" if target == "price" else "Подробнее"} →</span>
      </div>
    </a>""")
    return '  <div class="conts">\n' + "\n".join(cards) + '\n  </div>'


# Терминалы: название, адрес, широта, долгота
TERMINALS = [
    ("Дмитров, Промпарк «Орудьево»", "г. Дмитров, Промпарк «Орудьево», уч. 818", 56.426531, 37.501526),
    ("Никольское", "Московская обл., Дмитровский р-н, пос. Никольское, вл. 170", 56.145464, 37.371506),
    ("Kupavna Depot", "Московская обл., Богородский г. о., Старая Купавна, Дорожная ул., 29", 55.793598, 38.204684),
    ("ContBase2 (Кузнецово)", "Московская обл., район Бекасово, д. Кузнецово, ул. Центральная, 1А", 55.457295, 36.931297),
    ("ГолдКонтейнер Белый Раст", "Московская обл., Дмитровский м. о., с. Белый Раст", 56.132423, 37.369717),
]


def terminals_html(prefix=""):
    data = json.dumps([{"n": i, "name": n, "addr": a, "lat": la, "lon": lo}
                       for i, (n, a, la, lo) in enumerate(TERMINALS, 1)], ensure_ascii=False)
    items = []
    for i, (name, addr, lat, lon) in enumerate(TERMINALS, 1):
        route = f"https://yandex.ru/maps/?rtext=~{lat},{lon}&rtt=auto"
        items.append(f"""<div class="terminal" data-n="{i}">
      <i class="terminal__num">{i}</i>
      <div><b>{name}</b><small>{addr}</small>
        <div class="terminal__links"><button type="button" class="terminal__show">Показать на карте</button>
        <a href="{route}" target="_blank" rel="noopener">Маршрут →</a></div></div>
    </div>""")
    return f"""  <div class="terminals">
    <div class="terminals__list">{"".join(items)}
      <button type="button" class="terminals__all">Показать все терминалы</button>
    </div>
    <div class="contacts__map"><div class="terminals__map" data-points='{data}' role="region" aria-label="Карта терминалов {COMPANY}"></div></div>
    <template class="terminals__pin">{container_svg(6.06, 2.44, 2.59, prefix, dims=False, scale=8.5, size=(66, 46), uid="PINID", cls="pin-svg")}</template>
  </div>
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css">
  <script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script>"""


TERMINALS_SECTION = f"""<section class="section section--soft"><div class="container">
  <div class="section__head"><h2 class="section__title">Наши терминалы</h2></div>
{terminals_html()}
</div></section>

"""

HOME = HOME.replace("CONTAINERS_HTML", containers_html()).replace("CTA_HTML", CTA_HTML).replace("TERMINALS_HTML", TERMINALS_SECTION)


import content


def stub(prefix, title, parent, subs, slug=None):
    crumbs = f'<a href="{href(prefix, "")}">Главная</a>'
    if parent:
        crumbs += f' / <a href="{href(prefix, parent[0])}">{parent[1]}</a>'
    sub_html = ""
    if subs:
        sub_html = '<div class="sublinks">' + "".join(
            f'<a href="{href(prefix, s)}">{t}</a>' for s, t in subs) + "</div>"
    head = f"""
<section class="page-head"><div class="container">
  <div class="crumbs">{crumbs}</div>
  <h1>{title}</h1>
</div></section>"""
    if slug in content.PAGES:
        return head + content.PAGES[slug](prefix, sys.modules[__name__])
    return head + f"""
<section class="stub"><div class="container"><div class="stub__box">
  <h2>Раздел в разработке</h2>
  <p>Здесь скоро появится информация.</p>
  {sub_html}
</div></div></section>"""


def write(slug, html):
    path = ROOT / slug / "index.html" if slug else ROOT / "index.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")


def main():
    write("", page("", "", "Продажа морских контейнеров", HOME))
    done = set()
    for slug, title, subs in MENU:
        pages = [(slug, title)] + subs
        for s, t in pages:
            if s in done:
                continue
            done.add(s)
            prefix = "../" * (s.count("/") + 1)
            is_top = s == slug
            parent = None if is_top else (slug, title)
            write(s, page(prefix, slug, t, stub(prefix, t, parent, subs if is_top else [], s), s))
    # Страницы-витрины по типам контейнеров (не в меню, открываются из прайса)
    for c in content.PRICE_CARDS:
        s, name = c["slug"], c["name"]
        prefix = "../" * (s.count("/") + 1)
        write(s, page(prefix, "catalog", f"{name} — в наличии", stub(prefix, f"{name} — в наличии", ("price", "Прайс-лист"), [], s), s))
        done.add(s)
    seo.write_files(ROOT, {s for s in done if indexable(s)} | {""})
    print(f"Готово: {len(done) + 1} страниц")


if __name__ == "__main__":
    main()
