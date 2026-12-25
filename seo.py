"""Public search metadata for the FDV site."""
from html import escape
import json
from xml.etree import ElementTree as ET

BASE = "https://fdvcontainer.ru/"
META = {
    "": ("Купить морской контейнер 20 или 40 футов в Дмитрове и Подмосковье",
         "Новые и б/у морские контейнеры 20 DC, 40 DC и 40 High Cube. Подбор и бронирование в FDV, терминалы в Московской области, доставка по ЦФО."),
    "catalog": ("Морские контейнеры 20 и 40 футов — сравнение DC и High Cube",
                "Сравните размеры, объём и грузоподъёмность контейнеров 20 DC, 40 DC и 40 HC. Выберите новый или б/у контейнер и узнайте стоимость в FDV."),
    "catalog/20-dc": ("Контейнеры 20 футов DC в Московской области",
                      "Посмотрите предложения FDV по 20-футовым морским контейнерам и уточните состояние, цену и доставку."),
    "catalog/40": ("Контейнеры 40 футов DC и High Cube в Московской области",
                   "Предложения FDV по 40-футовым контейнерам стандартной и увеличенной высоты. Узнайте о наличии и доставке."),
    "price": ("Цены на морские контейнеры 20 и 40 футов в Подмосковье",
              "Выберите размер и состояние контейнера. Актуальные цены на новые и б/у контейнеры FDV — по запросу. Доставка рассчитывается отдельно."),
    "contacts": ("Контакты FDV и карта контейнерных терминалов Подмосковья",
                 "Телефон, почта, режим работы и реквизиты FDV. Адреса терминалов в Дмитрове, Никольском, Старой Купавне, Кузнецове и Белом Расте на карте."),
    "info": ("Как выбрать и оплатить морской контейнер",
             "Справочник покупателя FDV. Габариты и характеристики морских контейнеров, расшифровка маркировки, оплата и регионы доставки."),
    "info/payment": ("Оплата морских контейнеров для физических и юридических лиц",
                     "Как оплатить контейнер в FDV наличными, переводом или по счёту. Договор поставки и закрывающие документы для организаций через ЭДО."),
    "info/regions": ("Доставка морских контейнеров по Москве, Подмосковью и ЦФО",
                     "В какие регионы ЦФО доставляем морские контейнеры из Московской области и как узнать стоимость перевозки до вашего адреса."),
    "info/dimensions": ("Размеры морских контейнеров 20 и 40 футов — таблица и схемы",
                        "Наружные и внутренние размеры 20 DC, 40 DC и 40 High Cube в миллиметрах. Сравните высоту, ширину дверных проёмов и объём."),
    "info/characteristics": ("Вес, объём и грузоподъёмность морских контейнеров 20 и 40 футов",
                             "Таблица массы тары и максимальной нагрузки для DC и High Cube. Чем отличаются новые контейнеры от б/у категорий CW и WWT."),
    "info/dictionary": ("Словарь терминов и маркировка морских контейнеров",
                        "Что означают DC, HC, CW и WWT. Объясняем обозначения размеров, типов и состояния морских контейнеров."),
    "services": ("Услуги FDV — доставка, аренда, перевозка, ремонт и хранение контейнеров",
                 "Услуги для владельцев и покупателей морских контейнеров в Московской области. Подготовьте данные для расчёта и свяжитесь с FDV."),
}

def url(slug):
    return BASE + (slug + "/" if slug else "")


def head(slug, fallback, public, site):
    title, description = META.get(slug, (fallback, ""))
    title = title + " — FDV" if "FDV" not in title else title
    lines = [f'<title>{escape(title)}</title>', f'<link rel="canonical" href="{url(slug)}">']
    if not public:
        lines.append('<meta name="robots" content="noindex,follow">')
    if description:
        lines.append(f'<meta name="description" content="{escape(description)}">')
    if not slug:
        org = {"@context": "https://schema.org", "@type": "Organization",
               "name": site.COMPANY, "legalName": site.ORG, "url": BASE,
               "logo": BASE + "img/logo.png", "telephone": site.PHONE_TEL, "email": site.EMAIL}
        lines.append('<script type="application/ld+json">' + json.dumps(org, ensure_ascii=False) + '</script>')
    return "\n".join(lines)


def write_files(root, slugs):
    tree = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for slug in sorted(slugs):
        ET.SubElement(ET.SubElement(tree, "url"), "loc").text = url(slug)
    ET.indent(tree)
    ET.ElementTree(tree).write(root / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    (root / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n", encoding="utf-8")
