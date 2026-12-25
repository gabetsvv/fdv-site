"""Наполнение внутренних страниц. Ключ — slug страницы, значение — функция(prefix, site) -> HTML.
site — модуль build.py (контакты, меню, функции href/containers_html)."""

# Стандартные размеры по ISO 668. У разных производителей значения могут немного отличаться.
DIMENSIONS = [
    # тип, наружные Д×Ш×В (мм), внутренние Д×Ш×В (мм), дверной проём Ш×В (мм), объём м³, тара кг, грузоподъёмность кг, макс. брутто кг
    ("20′ DC (стандарт)", "6058 × 2438 × 2591", "5898 × 2352 × 2393", "2340 × 2280", "33,2", "≈ 2 200", "≈ 28 200", "30 480"),
    ("40′ DC (стандарт)", "12 192 × 2438 × 2591", "12 032 × 2352 × 2393", "2340 × 2280", "67,7", "≈ 3 750", "≈ 26 730", "30 480"),
    ("40′ HC (High Cube)", "12 192 × 2438 × 2896", "12 032 × 2352 × 2698", "2340 × 2585", "76,4", "≈ 3 900", "≈ 26 580", "30 480"),
]

CFO = ["Москва", "Московская область", "Белгородская область", "Брянская область", "Владимирская область",
       "Воронежская область", "Ивановская область", "Калужская область", "Костромская область",
       "Курская область", "Липецкая область", "Орловская область", "Рязанская область",
       "Смоленская область", "Тамбовская область", "Тверская область", "Тульская область",
       "Ярославская область"]

TERMS = [
    ("DC (Dry Cube, Dry Van)", "Стандартный сухогрузный контейнер высотой 2,59 м. Самый распространённый тип."),
    ("HC (High Cube)", "Контейнер повышенной высоты — 2,90 м снаружи. Внутри на 30 см выше стандартного."),
    ("20′ и 40′ (футы)", "Длина контейнера в футах: 20 футов ≈ 6,06 м, 40 футов ≈ 12,19 м."),
    ("TEU", "Двадцатифутовый эквивалент — единица измерения вместимости: один 20′ контейнер = 1 TEU, один 40′ = 2 TEU."),
    ("One Way (новый)", "Контейнер, совершивший один рейс от завода-изготовителя. Практически новый."),
    ("CW (Cargo Worthy)", "Б/у контейнер, пригодный для морской перевозки грузов: герметичный, с исправным каркасом и дверями."),
    ("WWT (Wind and Water Tight)", "Б/у контейнер, защищённый от ветра и воды. Подходит для хранения, но не для морских перевозок."),
    ("Тара (Tare)", "Собственный вес пустого контейнера."),
    ("Грузоподъёмность (Payload)", "Максимальный вес груза, который можно загрузить в контейнер."),
    ("Брутто (Max Gross)", "Максимальный общий вес контейнера вместе с грузом."),
    ("CSC-табличка", "Табличка о допуске контейнера к перевозкам по Международной конвенции о безопасных контейнерах."),
    ("Ричстакер (Reach Stacker)", "Погрузчик с телескопической стрелой для перестановки и погрузки контейнеров."),
]


def _section(inner, soft=False):
    return f'<section class="section{" section--soft" if soft else ""}"><div class="container">{inner}</div></section>'


def contacts(prefix, site):
    return _section(f"""
  <div class="contacts contacts--solo">
    <div class="contacts__list">
      <div class="contact"><span>Телефон</span><a href="tel:{site.PHONE_TEL}">{site.PHONE}</a></div>
      <div class="contact"><span>Почта</span><a href="mailto:{site.EMAIL}">{site.EMAIL}</a></div>
      <div class="contact"><span>Город</span><b>{site.ADDRESS}</b></div>
      <div class="contact"><span>Режим работы</span><b>{site.HOURS}</b></div>
      <div class="contact contact--org"><span>Реквизиты</span><b>{site.ORG}</b><small>ИНН {site.INN} · ОГРНИП {site.OGRNIP}</small></div>
    </div>
  </div>""") + _section(f'<h2 class="section__title">Наши терминалы</h2>{site.terminals_html(prefix)}', soft=True) + _section(site.CTA_HTML)


def regions(prefix, site):
    items = "".join(f"<li>{r}</li>" for r in CFO)
    return _section(f"""
  <div class="prose">
    <p class="lead">Доставляем морские контейнеры во все {len(CFO)} регионов Центрального федерального округа. Площадка находится в {site.ADDRESS.replace("г. ", "г. ")} — от неё до Москвы и Подмосковья контейнер приезжает быстрее всего.</p>
  </div>
  <ul class="regions">{items}</ul>
  <p class="note">Стоимость доставки зависит от расстояния и размера контейнера — уточните по телефону <a href="tel:{site.PHONE_TEL}">{site.PHONE}</a>.</p>""")


def _dims_table():
    head = "<tr><th>Тип</th><th>Наружные размеры, мм</th><th>Внутренние размеры, мм</th><th>Дверной проём, мм</th><th>Объём, м³</th></tr>"
    rows = "".join(f"<tr><td><b>{t}</b></td><td>{o}</td><td>{i}</td><td>{d}</td><td>{v}</td></tr>" for t, o, i, d, v, *_ in DIMENSIONS)
    return f'<div class="table-wrap"><table class="table">{head}{rows}</table></div>'


def _weights_table():
    head = "<tr><th>Тип</th><th>Тара, кг</th><th>Грузоподъёмность, кг</th><th>Макс. брутто, кг</th><th>Объём, м³</th></tr>"
    rows = "".join(f"<tr><td><b>{t}</b></td><td>{ta}</td><td>{p}</td><td>{g}</td><td>{v}</td></tr>" for t, o, i, d, v, ta, p, g in DIMENSIONS)
    return f'<div class="table-wrap"><table class="table">{head}{rows}</table></div>'


NOTE_ISO = '<p class="note">Указаны стандартные значения по ISO 668. У контейнеров разных производителей размеры и вес могут немного отличаться — точные данные указаны на CSC-табличке на двери контейнера.</p>'


def dimensions(prefix, site):
    return _section(f"""
  <div class="prose"><p class="lead">Габариты морских контейнеров стандартизированы, поэтому их одинаково удобно перевозить на судне, поезде и автомобиле.</p></div>
  {site.containers_html(prefix)}""") + _section(f"<h2 class=\"section__title\">Таблица размеров</h2>{_dims_table()}{NOTE_ISO}", soft=True)


def characteristics(prefix, site):
    return _section(f"""
  <div class="prose">
    <p class="lead">Основные характеристики морских контейнеров, которые помогут выбрать подходящий.</p>
    <h3>Стандартный (DC) или High Cube (HC)?</h3>
    <p>Стандартный контейнер высотой 2,59 м подходит для большинства задач: хранения, перевозки, использования под склад. High Cube на 30 см выше — его выбирают для лёгких объёмных грузов и для переоборудования под бытовку, мастерскую или офис, где важна высота потолка.</p>
    <h3>Новый или б/у?</h3>
    <p><b>Новый (One Way)</b> — контейнер после одного рейса с завода, без следов эксплуатации. <b>Б/у категории CW</b> годится для перевозок, <b>WWT</b> — для хранения: он не протекает и защищает от ветра, но может иметь вмятины и следы ржавчины.</p>
    <h3>Вес и грузоподъёмность</h3>
  </div>
  {_weights_table()}{NOTE_ISO}""")


def dictionary(prefix, site):
    items = "".join(f"<div class=\"term\"><dt>{t}</dt><dd>{d}</dd></div>" for t, d in TERMS)
    return _section(f'<dl class="terms">{items}</dl>')


def catalog(prefix, site):
    return _section(f"""
  <div class="prose"><p class="lead">Продаём морские контейнеры 20 и 40 футов — стандартные и повышенной высоты (High Cube), новые и б/у. Поможем выбрать под вашу задачу и привезём в любой регион ЦФО.</p></div>
  {site.containers_html(prefix, target="price")}
  <div class="sublinks" style="justify-content:flex-start;margin-top:32px">
    <a href="{site.href(prefix, 'price')}">Цены и наличие</a>
    <a href="{site.href(prefix, 'info/dimensions')}">Габариты контейнеров</a>
    <a href="{site.href(prefix, 'info/characteristics')}">Характеристики</a>
    <a href="{site.href(prefix, 'info/dictionary')}">Словарь терминов</a>
  </div>""") + _section(site.CTA_HTML, soft=True)


# Карточки прайса: вкладка, название, подпись, схема (длина, ширина, высота м), характеристики, страница каталога
PRICE_CARDS = [
    {"tab": "20", "name": "20 футов", "sub": "Стандарт · 20′ DC", "svg": (6.06, 2.44, 2.59),
     "specs": "6,06 × 2,44 × 2,59 м · 33,2 м³ · до 28 т", "slug": "catalog/20-dc"},
    {"tab": "40", "name": "40 футов", "sub": "Стандарт и High Cube · 40′ DC / HC", "svg": (12.19, 2.44, 2.90),
     "specs": "12,19 × 2,44 м · высота 2,59 (DC) или 2,90 м (HC) · 67,7–76,4 м³ · до 26,5 т", "slug": "catalog/40"},
]

# Цены, ₽. None — «по запросу». Ключ — slug карточки.
CONDITIONS = [("new", "Новый (One Way)"), ("cw", "Б/у, CW — для перевозок"), ("wwt", "Б/у, WWT — для хранения")]
PRICES = {
    "catalog/20-dc": {"new": None, "cw": None, "wwt": None},
    "catalog/40":    {"new": None, "cw": None, "wwt": None},
}


def _price(v):
    return f"{v:,}".replace(",", " ") + " ₽" if v else "по запросу"


def price(prefix, site):
    groups = [("20", "20 футов", "6 м"), ("40", "40 футов", "12 м")]
    tabs, panels = [], []
    for i, (key, label, length) in enumerate(groups):
        on = i == 0
        tabs.append(f'<button class="size-tab{" is-active" if on else ""}" type="button" role="tab" '
                    f'aria-selected="{str(on).lower()}" data-size="{key}"><b>{label}</b><span>длина {length}</span></button>')
        cards = []
        for c in PRICE_CARDS:
            if c["tab"] != key:
                continue
            rows = "".join(f'<div><dt>{t}</dt><dd>{_price(PRICES.get(c["slug"], {}).get(k))}</dd></div>' for k, t in CONDITIONS)
            cards.append(f"""<div class="cont price-card">
      <div class="cont__img">{site.container_svg(*c["svg"], prefix)}</div>
      <div class="cont__body">
        <span class="cont__sub">{c["sub"]}</span>
        <h3>{c["name"]}</h3>
        <p class="price-card__dims">{c["specs"]}</p>
        <dl class="cont__specs price-card__list">{rows}</dl>
        <a class="btn btn--accent" href="{site.href(prefix, c["slug"])}">Перейти в каталог</a>
      </div>
    </div>""")
        panels.append(f'<div class="size-panel" role="tabpanel" data-size="{key}"{"" if on else " hidden"}>'
                      f'<div class="conts price-grid">{"".join(cards)}</div></div>')
    return _section(f"""
  <div class="prose"><p class="lead">Выберите размер контейнера. Цена зависит от состояния и наличия на площадке — актуальную стоимость с доставкой назовём по телефону <a href="tel:{site.PHONE_TEL}">{site.PHONE}</a>.</p></div>
  <div class="size-tabs" role="tablist">{"".join(tabs)}</div>
  {"".join(panels)}
  <p class="note">Доставка рассчитывается отдельно и зависит от расстояния — см. <a href="{site.href(prefix, 'info/regions')}">регионы поставок</a>.</p>""") + _section(site.CTA_HTML, soft=True)


# ---------- Каталог в наличии: отдельная страница на каждую карточку прайса ----------
# Контейнеры в наличии. Чтобы добавить — допишите словарь в нужный список, затем python3 build.py
# Фото кладите в img/stock/ (например img/stock/20-dc-001.jpg). Цена числом или None («по запросу»).
# В 40 футов указывайте в названии, стандарт это или High Cube. Пример:
#   {"title": "40′ HC, 2018 г.", "condition": "Б/у, CW", "price": 285000,
#    "photo": "img/stock/40-001.jpg", "note": "Без вмятин, двери открываются легко"},
STOCK = {
    "catalog/20-dc": [],
    "catalog/40": [],
}


def stock(slug):
    def render(prefix, site):
        items = STOCK.get(slug, [])
        if items:
            cards = []
            for it in items:
                img = (f'<img src="{prefix}{it["photo"]}" alt="{it["title"]}" loading="lazy">'
                       if it.get("photo") else '<div class="stock-card__nophoto">Фото скоро</div>')
                note = f'<p>{it["note"]}</p>' if it.get("note") else ""
                cards.append(f"""<div class="stock-card">
      <div class="stock-card__img">{img}</div>
      <div class="stock-card__body">
        <span class="cont__sub">{it.get("condition", "")}</span>
        <h3>{it["title"]}</h3>{note}
        <div class="stock-card__foot"><b>{_price(it.get("price"))}</b>
          <a class="btn btn--accent btn--sm" href="tel:{site.PHONE_TEL}">Позвонить</a></div>
      </div>
    </div>""")
            body = f'<div class="stock">{"".join(cards)}</div>'
        else:
            body = f"""<div class="stub__box stock-empty">
    <h2>Скоро здесь появятся контейнеры в наличии</h2>
    <p>Пока список наполняется — позвоните, расскажем, что есть на площадке сейчас.</p>
    <a class="btn btn--accent" href="tel:{site.PHONE_TEL}">{site.PHONE}</a>
  </div>"""
        back = f'<p class="note"><a href="{site.href(prefix, "price")}#{slug.split("/")[1][:2]}">← Вернуться к выбору размера</a></p>'
        return _section(body + back)
    return render


def payment(prefix, site):
    return _section("""
  <div class="pay">
    <div class="pay__card">
      <span class="cont__sub">Для физических лиц</span>
      <div class="pay__ways">
        <div class="pay__way"><b>Наличными</b><i class="pay__icon"><svg viewBox="0 0 48 48" width="24" height="24" fill="none" stroke="#fff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="13" width="40" height="24" rx="4"/><circle cx="24" cy="25" r="5.5"/><path d="M10 19v0M38 31v0"/><path d="M8 41h32"/></svg></i></div>
        <div class="pay__way"><b>Переводом</b><i class="pay__icon"><svg viewBox="0 0 48 48" width="24" height="24" fill="none" stroke="#fff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="13" y="4" width="22" height="40" rx="5"/><path d="M21 9h6"/><path d="M18 27h12M26 23l4 4-4 4"/><circle cx="24" cy="39" r=".6"/></svg></i></div>
      </div>
    </div>
    <div class="pay__card pay__card--dark">
      <span class="cont__sub">Для юридических лиц</span>
      <h3>По выставленному счёту</h3>
      <ul class="pay__list">
        <li>Заключаем договор поставки и подписываем по ЭДО</li>
        <li>Проводим сделку</li>
        <li>Предоставляем закрывающие документы также по ЭДО</li>
      </ul>
    </div>
  </div>""") + _section(site.CTA_HTML, soft=True)


def tiles(slug):
    """Страница-раздел: плитки со ссылками на подразделы."""
    def render(prefix, site):
        subs = next(s for sl, t, s in site.MENU if sl == slug)
        intro = ""
        if slug == "services":
            intro = _section(f"""
  <div class="prose">
    <p class="lead">Для расчёта стоимости услуги позвоните в FDV по номеру <a href="tel:{site.PHONE_TEL}">{site.PHONE}</a>. Уточните размер контейнера и где он находится.</p>
    <h3>Доставка и перевозка</h3>
    <p>Для доставки с терминала сообщите адрес разгрузки и желаемую дату. Для перевозки своего контейнера укажите также адрес погрузки, вес груза и условия подъезда к обеим площадкам.</p>
    <h3>Аренда и хранение</h3>
    <p>Уточните срок и удобный терминал. Если выбираете контейнер под склад, сравните внутренние размеры и дверные проёмы с габаритами груза.</p>
    <h3>Ремонт</h3>
    <p>Расскажите, что нужно восстановить — двери, пол, крышу или стенки. Подготовьте общий снимок контейнера и крупные фотографии повреждений.</p>
  </div>
  <div class="sublinks"><a href="{site.href(prefix,'info/regions')}">Регионы доставки</a>
  <a href="{site.href(prefix,'info/dimensions')}">Размеры контейнеров</a>
  <a href="{site.href(prefix,'contacts')}">Карта терминалов</a></div>""")
        items = "".join(f'<a class="tile" href="{site.href(prefix, s)}"><span>{t}</span><i>→</i></a>'
                        for s, t in subs if s != slug)
        return intro + _section(f'<div class="tiles">{items}</div>')
    return render


PAGES = {
    "contacts": contacts,
    "info/regions": regions,
    "info/dimensions": dimensions,
    "info/characteristics": characteristics,
    "info/dictionary": dictionary,
    "catalog": catalog,
    "price": price,
    "info/payment": payment,
    **{sl: stock(sl) for sl in STOCK},
    "services": tiles("services"),
    "info": tiles("info"),
}
