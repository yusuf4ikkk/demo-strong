import os, html, urllib.parse, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import *

OUT = sys.argv[1]
BASE = "https://yusuf4ikkk.github.io/demo-strong/"
INDEXABLE = False  # демо: не индексировать, на домене клиента включить
V = "7"
import json
esc = html.escape

S = {
 "pin": '<path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12Z"/><circle cx="12" cy="10" r="2.6"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14.2c2.9.3 5 2.7 5 5.8"/>',
 "chart": '<path d="M4 20V14M9 20V10M14 20V6M19 20V3"/>',
 "shield": '<path d="M12 3 4 6v6c0 5 3.4 8.3 8 9 4.6-.7 8-4 8-9V6Z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
 "cup": '<path d="M7 4h10v5a5 5 0 0 1-10 0Z"/><path d="M7 6H4v1a3 3 0 0 0 3 3M17 6h3v1a3 3 0 0 1-3 3M12 14v4M8 21h8M9 18h6"/>',
 "insta": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/>',
}
WA_PATH = '<path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.47-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.18.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.92-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.8.37-.27.3-1.04 1.02-1.04 2.48 0 1.46 1.07 2.88 1.21 3.07.15.2 2.1 3.2 5.08 4.49.71.3 1.26.49 1.7.63.71.22 1.36.19 1.87.12.57-.09 1.76-.72 2-1.42.25-.7.25-1.29.18-1.41-.08-.13-.28-.2-.57-.35M12.05 21.79h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.99 2.9a9.83 9.83 0 0 1 2.89 6.99c0 5.45-4.44 9.88-9.89 9.88m8.41-18.3A11.8 11.8 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.9 11.9 0 0 0 5.69 1.45h.01c6.55 0 11.89-5.34 11.89-11.9 0-3.17-1.24-6.16-3.48-8.41Z"/>'
STAR = '<path d="m12 2 3 6.6 7.2.7-5.4 4.8 1.6 7.1L12 17.6 5.6 21.2l1.6-7.1L1.8 9.3 9 8.6Z"/>'

def ic(n):
    if n == "wa": return f'<svg class="ic" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{WA_PATH}</svg>'
    if n == "star": return f'<svg class="ic" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{STAR}</svg>'
    return f'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{S[n]}</svg>'

def wa(text):
    return f"https://wa.me/{PHONE}?text=" + urllib.parse.quote(text)

def _lum(h):
    h=h.lstrip('#'); f=lambda c: c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    r,g,b2=[f(int(h[i:i+2],16)/255) for i in (0,2,4)]; return 0.2126*r+0.7152*g+0.0722*b2
def on(h):
    return "#FFFFFF" if (1.05)/(_lum(h)+0.05) >= 4.5 else "#0B0B0C"

def ldjson(ld):
    if not ld: return ""
    return '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(",",":")) + '</script>'

def srcset(i, ws, ratio=None):
    return ", ".join(f"{esc(U(i, w, round(w*ratio) if ratio else None))} {w}w" for w in ws)

ORG = {"@context":"https://schema.org","@type":"SportsActivityLocation","@id":"https://yusuf4ikkk.github.io/demo-strong/#club",
  "name":"Strong Fitness Club","alternateName":"Центр фитнеса и бокса «Стронг»",
  "url":"https://yusuf4ikkk.github.io/demo-strong/","logo":"https://yusuf4ikkk.github.io/demo-strong/logo-512.jpg",
  "image":"https://yusuf4ikkk.github.io/demo-strong/og.jpg","telephone":"+996700483237","priceRange":"500–32 000 KGS",
  "address":{"@type":"PostalAddress","streetAddress":"ул. Курманжан Датка, 562","addressLocality":"Бишкек","addressCountry":"KG"},
  "geo":{"@type":"GeoCoordinates","latitude":42.890438,"longitude":74.634397},
  "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"07:00","closes":"23:00"}],
  "sameAs":["https://www.instagram.com/strong.kg/"]}

def head(title, desc, root, og_img, path="", ld=None):
    return f'''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{"" if INDEXABLE else '<meta name="robots" content="noindex">'}
<link rel="canonical" href="{BASE}{path}">
<meta name="theme-color" content="#0B0B0C">
<meta property="og:type" content="website">
<meta property="og:locale" content="ru_RU">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{BASE}og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:url" content="{BASE}{path}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="{root}favicon-32.png"><link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
<link rel="preconnect" href="https://images.unsplash.com">
<link rel="preload" href="{root}fonts/oswald-cyrillic-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{root}fonts/manrope-cyrillic-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}style.css?v={V}">
<script>document.documentElement.classList.add("js")</script>
{ldjson(ld)}
</head>
<body>
<a class="skip" href="#main">Перейти к содержимому</a>
'''

def header(root, home):
    h = "" if home else root
    nav = [("Направления", "#napravleniya"), ("Цены", "#ceny"), ("Расписание", "#raspisanie"), ("Запись", "#zapis"), ("Контакты", "#kontakty")]
    links = "".join(f'<a href="{h}{u}">{t}</a>' for t, u in nav)
    return f'''<header class="top" id="hdr"><div class="top-in">
  <a class="logo" href="{root}"><img class="logo-img" src="{root}logo.jpg" alt="" width="44" height="44" decoding="async"><span class="logo-t"><b>Strong</b><small>Fitness club</small></span></a>
  <nav class="links" id="nav" aria-label="Разделы">{links}<a class="nav-phone" href="tel:+{PHONE}">{ic("phone")}{PHONE_H}</a></nav>
  <div class="top-cta"><a class="top-phone" href="tel:+{PHONE}" aria-label="Позвонить {PHONE_H}">{ic("phone")}<span>{PHONE_H}</span></a><a class="btn btn-sm" href="{h}#zapis">Пробное занятие</a></div>
  <button class="burger" id="burger" type="button" aria-label="Меню" aria-expanded="false" aria-controls="nav"><span></span></button>
</div></header>
'''

def footer(root, home):
    h = "" if home else root
    dl = "".join(f'<li><a href="{root}{d["slug"]}/">{d["name"]}</a></li>' for d in DIRS)
    return f'''<footer class="foot">
  <div class="wrap foot-in">
    <div><a class="logo" href="{root}"><img class="logo-img" src="{root}logo.jpg" alt="" width="44" height="44" decoding="async"><span class="logo-t"><b>Strong</b><small>Fitness club</small></span></a><p>Тренажёрный зал, единоборства и групповые тренировки на ул. Курманжан Датка. Спорт объединяет!</p></div>
    <div><h2 class="fh">Направления</h2><ul>{dl}</ul></div>
    <div><h2 class="fh">Контакты</h2><ul><li><a href="tel:+{PHONE}">{PHONE_H}</a></li><li><a href="https://wa.me/{PHONE}" target="_blank" rel="noopener">WhatsApp</a></li><li>{ADDR}</li><li>Ежедневно 07:00 – 23:00 · <span data-open></span></li><li><a href="https://www.instagram.com/{INSTA}/" target="_blank" rel="noopener">Instagram @{INSTA}</a></li></ul></div>
  </div>
  <div class="wrap foot-bottom"><span>© <span data-year>2026</span> Strong Fitness Club</span><span>Сайт сделал <b>Yusufix</b> · Фото: Unsplash</span></div>
</footer>
<a class="fab" href="https://wa.me/{PHONE}" target="_blank" rel="noopener" aria-label="Написать в WhatsApp">{ic("wa")}</a>
<script src="{root}app.js?v={V}"></script>
</body>
</html>
'''

def days_key(days):
    return "mwf" if days == MWF else "tts"

def price_text(d):
    return f'{d["price"]} <small>{d["unit"]}</small>' if d["price"] else '<small style="margin:0">цена по запросу</small>'

def dir_card(d, root, cls=""):
    return f'''<a class="dir reveal{cls}" href="{root}{d["slug"]}/" style="--c:{d["color"]};--on:{on(d["color"])}">
  <img src="{esc(U(IMG[d["img"]],600,750))}" srcset="{srcset(IMG[d["img"]],[400,600,800],1.25)}" sizes="(max-width:640px) 92vw, (max-width:1020px) 46vw, 300px" alt="{esc(d["name"])} в Strong" loading="lazy" decoding="async" width="800" height="1000">
  <div class="dir-b"><span class="dir-g">{d["group"]}</span><h3>{d["name"]}</h3><p>{d["short"]}</p>
  <div class="dir-f"><span class="price-tag">{price_text(d)}</span><span class="more">Подробнее{ic("arrow")}</span></div></div>
</a>'''

def sched_cols(d, detail=False):
    out = []
    for days, times in d["sched"]:
        lis = "".join(f"<li>{esc(t)}</li>" for t in times) or '<li class="no">нет занятий</li>'
        out.append(f'<div class="col" data-days="{days_key(days)}"><span class="days">{days}</span><ul>{lis}</ul></div>')
    return "".join(out)

def index():
    root = ""
    feats = "".join(f'<div class="feat">{ic(i)}{t}</div>' for t, i in FEATS)
    cards = "\n".join(dir_card(d, root) for d in DIRS)
    gym_rows = "".join(f'''<a class="prow" href="trenazhernyy-zal/#{gid}"><span><b>{n}</b><small>{w}</small></span><span class="pval">{p}<small>сом</small></span>{ic("arrow")}</a>''' for gid, n, w, p, _ in GYM)
    ma = [d for d in DIRS if d["group"] == "Единоборства"]
    ma_rows = ""
    for d in ma:
        ma_rows += f'''<a class="prow" href="{d["slug"]}/"><span><b>{d["name"]}</b><small>абонемент на 1 месяц</small></span><span class="pval">{d["price"]}<small>сом</small></span>{ic("arrow")}</a>'''
        if d.get("extra"):
            ma_rows += f'''<a class="prow" href="{d["slug"]}/"><span><b>{d["extra"][0]}</b><small>абонемент на 1 месяц</small></span><span class="pval">2 500<small>сом</small></span>{ic("arrow")}</a>'''
    ma_rows += f'''<a class="prow" href="trenazhernyy-zal/#razovaya"><span><b>Разовая тренировка</b><small>по любому направлению</small></span><span class="pval">500–600<small>сом</small></span>{ic("arrow")}</a>'''
    tabs = '<button class="tab" type="button" role="tab" aria-selected="true" data-f="all">Все</button><button class="tab" type="button" role="tab" aria-selected="false" data-f="Единоборства">Единоборства</button><button class="tab" type="button" role="tab" aria-selected="false" data-f="Групповые">Групповые</button>'
    sc = ""
    for d in DIRS:
        if not d["sched"]: continue
        one = " one" if len(d["sched"]) == 1 else ""
        sc += f'''<a class="sc reveal" href="{d["slug"]}/" data-g="{d["group"]}" style="--c:{d["color"]};--on:{on(d["color"])}"><h3>{d["name"]}</h3><div class="sc-cols{one}">{sched_cols(d)}</div><span class="more">Подробнее{ic("arrow")}</span></a>'''
    opts = "".join(f"<option>{d['name']}</option>" for d in DIRS) + "<option>Дзюдо для детей 4–6 лет</option><option>Разовая тренировка</option>"
    faq = [
        ("Можно прийти на пробную тренировку?", "Да. Оставьте заявку через форму или напишите в WhatsApp, и мы подберём удобное время."),
        ("Сколько стоит разовая тренировка?", "Разовая тренировка в тренажёрном зале стоит 600 сом, на единоборствах 500–600 сом в зависимости от направления."),
        ("Со скольки лет можно отдать ребёнка на дзюдо?", "С 4 лет. Для детей 4–6 лет есть отдельная группа по вторникам, четвергам и субботам в 17:30. Абонемент на месяц стоит 2 500 сом."),
        ("Есть абонементы для студентов и пенсионеров?", "Да. Студенческий, родительский и пенсионный абонементы в тренажёрный зал стоят по 3 000 сом в месяц. Условия уточните у администратора."),
        ("Когда работает зал?", "Ежедневно с 7:00 до 23:00. Утренний абонемент действует с 7:00 до 13:00."),
    ]
    faq_h = "".join(f'<details class="qa"><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
    days = ["Понедельник","Вторник","Среда","Четверг","Пятница","Суббота","Воскресенье"]
    hours = "".join(f"<tr><td>{d}</td><td>07:00 – 23:00</td></tr>" for d in days)
    body = f'''<main id="main">
<section class="hero">
  <img src="{esc(U(IMG["hero"],1280))}" srcset="{srcset(IMG["hero"],[640,960,1280,1920])}" sizes="100vw" alt="" fetchpriority="high">
  <div class="wrap"><div class="hero-in">
    <p class="kicker">Fitness club · Бишкек</p>
    <h1>Сильнее,<br><em>чем вчера</em><span>Зал · Бокс · ММА · Дзюдо · Тхэквондо · Борьба</span></h1>
    <p class="lead">Тренажёрный зал, единоборства и групповые тренировки под одной крышей на ул. Курманжан Датка, 562. Абонемент от 2 500 сом в месяц.</p>
    <div class="actions"><a class="btn" href="#zapis">Записаться на пробное{ic("arrow")}</a><a class="btn btn-ghost" href="#ceny">Смотреть цены</a></div>
    <p class="rate"><span class="stars">{ic("star")*5}</span><b>4,9</b> · 821 оценка в 2GIS</p>
    <p class="hero-info"><span>{ic("pin")}{ADDR}</span><span>{ic("clock")}Ежедневно 07:00 – 23:00<i class="open-badge" data-open></i></span></p>
  </div></div>
</section>
<div class="feats"><div class="wrap feats-in">{feats}</div></div>

<section class="sec" id="napravleniya"><div class="wrap">
  <div class="sec-h reveal"><div><p class="kicker">Направления</p><h2>Выберите <em>свой спорт</em></h2></div><p>Нажмите на направление, чтобы узнать цену, расписание и что взять с собой.</p></div>
  <div class="dir-grid">{cards}</div>
</div></section>

<section class="sec alt" id="ceny"><div class="wrap">
  <div class="sec-h reveal"><div><p class="kicker">Прайс</p><h2>Цены и <em>абонементы</em></h2></div><p>Нажмите на абонемент, чтобы открыть подробности.</p></div>
  <div class="prices">
    <div class="plist reveal"><h3>Тренажёрный зал</h3><p class="sub">Ежедневно с 7:00 до 23:00</p>{gym_rows}</div>
    <div class="plist reveal" style="--d:.1s"><h3>Единоборства</h3><p class="sub">Абонемент на 1 месяц</p>{ma_rows}<p class="pnote">Стоимость фитнес интенсива, пилатеса и народных танцев уточните в WhatsApp.</p></div>
  </div>
</div></section>

<section class="sec" id="raspisanie"><div class="wrap">
  <div class="sec-h reveal"><div><p class="kicker">Расписание</p><h2>Расписание <em>тренировок</em></h2></div><p>Сегодняшние дни подсвечены. Нажмите на карточку, чтобы открыть направление.</p></div>
  <div class="tabs" role="tablist">{tabs}</div>
  <div class="sched" id="sched">{sc}</div>
  <p class="today-note" data-today-note></p>
</div></section>

<section class="sec alt"><div class="wrap about">
  <div class="about-img reveal"><img src="{esc(U(IMG["about"],800,1000))}" srcset="{srcset(IMG["about"],[480,800],1.25)}" sizes="(max-width:860px) 92vw, 480px" alt="Тренировка на лапах" loading="lazy" decoding="async" width="800" height="1000"></div>
  <div class="reveal" style="--d:.1s">
    <p class="kicker">О клубе</p>
    <h2>Больше, чем <em>тренировки</em></h2>
    <p class="t">Strong объединяет тренажёрный зал, шесть видов единоборств и групповые программы. Тренеры помогут поставить технику и дойти до результата, а ученики выступают на соревнованиях.</p>
    <p class="slogan">Дисциплина сегодня — сильная жизнь завтра</p>
    <div class="nums"><div class="num"><b>9</b><span>направлений</span></div><div class="num"><b>4,9</b><span>оценка в 2GIS</span></div><div class="num"><b>7–23</b><span>зал открыт каждый день</span></div></div>
  </div>
</div></section>

<section class="sec book" id="zapis">
  <img src="{esc(U(IMG["book"],1280))}" srcset="{srcset(IMG["book"],[640,1280,1600])}" sizes="100vw" alt="" loading="lazy" decoding="async">
  <div class="wrap book-in">
    <div class="reveal">
      <p class="kicker">Онлайн-заявка</p>
      <h2>Запишитесь <em>на пробное</em></h2>
      <ol class="steps"><li><b>01</b><span>Выберите направление и удобное время.</span></li><li><b>02</b><span>Нажмите «Отправить в WhatsApp», заявка уже заполнена.</span></li><li><b>03</b><span>Администратор подтвердит время в ответном сообщении.</span></li></ol>
    </div>
    {form(opts)}
  </div>
</section>

<section class="sec" id="faq"><div class="wrap">
  <div class="sec-h reveal" style="justify-content:center;text-align:center"><div><p class="kicker">Вопросы</p><h2>Частые <em>вопросы</em></h2></div></div>
  <div class="faq reveal">{faq_h}</div>
</div></section>

<section class="sec alt" id="kontakty"><div class="wrap">
  <div class="sec-h reveal"><div><p class="kicker">Контакты</p><h2>Ждём вас <em>в зале</em></h2></div></div>
  <div class="contacts reveal">
    <div class="c-box">
      <ul class="c-list">
        <li>{ic("pin")}<div><small>Адрес</small><b>{ADDR}</b><br><a class="lnk" href="https://www.google.com/maps/search/?api=1&amp;query={MAP_Q}" target="_blank" rel="noopener">Построить маршрут</a></div></li>
        <li>{ic("phone")}<div><small>Телефон</small><a class="b" href="tel:+{PHONE}">{PHONE_H}</a></div></li>
        <li>{ic("wa")}<div><small>WhatsApp</small><a class="b" href="https://wa.me/{PHONE}" target="_blank" rel="noopener">Написать сообщение</a></div></li>
        <li>{ic("insta")}<div><small>Instagram</small><a class="b" href="https://www.instagram.com/{INSTA}/" target="_blank" rel="noopener">@{INSTA}</a></div></li>
      </ul>
      <table class="hours">{hours}</table>
    </div>
    <div class="map"><iframe title="Карта: Strong" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q={MAP_Q}&amp;z=16&amp;hl=ru&amp;output=embed"></iframe></div>
  </div>
</div></section>
</main>
'''
    return head("Strong Fitness Club — зал и единоборства, Бишкек",
                "Тренажёрный зал, бокс, ММА, дзюдо, тхэквондо, вольная борьба, пилатес и народные танцы. Цены, расписание и запись в WhatsApp. ул. Курманжан Датка, 562.",
                root, IMG["hero"], "", ORG) + header(root, True) + body + footer(root, True)

def form(opts, selected=None):
    if selected:
        opts = opts.replace(f"<option>{selected}</option>", f"<option selected>{selected}</option>", 1)
    return f'''<form class="form reveal" id="form" style="--d:.1s">
      <div class="form-head">Заявка<span>{ic("wa")} Ответим в WhatsApp</span></div>
      <label>Ваше имя<input name="name" required autocomplete="name" placeholder="Как к вам обращаться"></label>
      <label>Направление<select name="svc">{opts}</select></label>
      <div class="row2"><label>Когда удобно<input name="when" placeholder="Завтра в 18:00"></label><label>Для кого<input name="who" placeholder="Для себя / ребёнку 6 лет"></label></div>
      <label>Комментарий<textarea name="msg" placeholder="Необязательно"></textarea></label>
      <button class="btn btn-block" type="submit">{ic("wa")} Отправить в WhatsApp</button>
      <p class="note">Заявка откроется в WhatsApp уже заполненной. Останется нажать «Отправить».</p>
    </form>'''

def detail(d):
    root = "../"
    imgs = esc(U(IMG[d["img"]], 1280))
    imgset = srcset(IMG[d["img"]],[640,960,1280,1920])
    prices = ""
    if d["slug"] == "trenazhernyy-zal":
        prices = '<div><small>Абонемент на месяц</small><b>от 3 000 сом</b></div><div><small>Разовая тренировка</small><b>600 сом</b></div><div><small>Режим работы</small><b>7:00 – 23:00</b></div>'
    elif d["price"]:
        prices = f'<div><small>Абонемент на 1 месяц</small><b>{d["price"]} сом</b></div>'
        if d.get("extra"): prices += f'<div><small>{d["extra"][0]}</small><b>{d["extra"][1].replace("/мес","")}</b></div>'
        prices += '<div><small>Разовая тренировка</small><b>500–600 сом</b></div>'
    else:
        prices = '<div><small>Стоимость</small><b>уточните в WhatsApp</b></div>'
    msg = f'Здравствуйте! Хочу записаться на пробное занятие: {d["name"]}.'
    main = ""
    if d["slug"] == "trenazhernyy-zal":
        items = ""
        for gid, n, w, p, desc in GYM:
            items += f'''<div class="gym-item" id="{gid}"><div><span class="when">{w}</span><h3>{n}</h3></div><span class="pval">{p}<small>сом</small></span><p>{desc}</p><a class="btn btn-sm" href="{esc(wa(f"Здравствуйте! Хочу оформить: {n} ({p} сом)."))}" target="_blank" rel="noopener">{ic("wa")}Оформить</a></div>'''
        main += f'<div class="box"><h2 class="bh">Абонементы</h2><div class="gym-list">{items}</div></div>'
    else:
        one = " one" if len(d["sched"]) == 1 else ""
        main += f'<div class="box"><h2 class="bh">Расписание</h2><div class="d-sched{one}">{sched_cols(d, True)}</div></div>'
    main = f'<div class="box"><h2 class="bh">О направлении</h2><p>{d["about"]}</p></div>' + main
    main += '<div class="box"><h2 class="bh">Кому подойдёт</h2><ul class="checks">' + "".join(f"<li>{x}</li>" for x in d["who"]) + "</ul></div>"
    main += '<div class="box"><h2 class="bh">Что взять с собой</h2><ul class="checks">' + "".join(f"<li>{x}</li>" for x in d["bring"]) + "</ul></div>"
    side = f'''<aside class="side"><div class="box" style="border-top:5px solid var(--c)"><h2 class="bh">Записаться на пробное</h2><p>Напишите нам в WhatsApp, и администратор подберёт удобное время.</p>
<a class="btn btn-block" href="{esc(wa(msg))}" target="_blank" rel="noopener">{ic("wa")}Написать в WhatsApp</a>
<a class="alt-l" href="tel:+{PHONE}">или позвоните {PHONE_H}</a></div>
<div class="box"><ul class="c-list"><li>{ic("pin")}<div><small>Адрес</small><b>{ADDR}</b><br><a class="lnk" href="https://www.google.com/maps/search/?api=1&amp;query={MAP_Q}" target="_blank" rel="noopener">Построить маршрут</a></div></li><li>{ic("clock")}<div><small>Зал открыт</small><b>Ежедневно 07:00 – 23:00</b></div></li></ul></div></aside>'''
    others = [o for o in DIRS if o["slug"] != d["slug"]][:4] if d["group"] != "Единоборства" else [o for o in DIRS if o["group"] == "Единоборства" and o["slug"] != d["slug"]][:4]
    oc = "\n".join(dir_card(o, root) for o in others)
    body = f'''<main id="main" style="--c:{d["color"]};--on:{on(d["color"])}">
<section class="d-hero" style="--c:{d["color"]};--on:{on(d["color"])}">
  <img src="{imgs}" srcset="{imgset}" sizes="100vw" alt="{esc(d["name"])} в Strong" fetchpriority="high">
  <div class="wrap">
    <p class="crumbs"><a href="{root}">Главная</a> / <a href="{root}#napravleniya">Направления</a> / {d["name"]}</p>
    <span class="dir-g" style="--c:{d["color"]};--on:{on(d["color"])}">{d["group"]}</span>
    <h1>{d["name"]}</h1>
    <p class="lead">{d["short"]}</p>
    <div class="d-price">{prices}</div>
    <div class="actions"><a class="btn" href="{esc(wa(msg))}" target="_blank" rel="noopener">{ic("wa")}Записаться на пробное</a><a class="btn btn-ghost" href="{root}#ceny">Все цены</a></div>
  </div>
</section>
<section class="sec"><div class="wrap d-grid"><div>{main}</div>{side}</div></section>
<section class="sec alt"><div class="wrap">
  <div class="sec-h"><div><p class="kicker">Ещё направления</p><h2>Попробуйте <em>и это</em></h2></div><a class="btn btn-ghost btn-sm" href="{root}#napravleniya">Все направления</a></div>
  <div class="others">{oc}</div>
</div></section>
</main>
'''
    title = f'{d["name"]} в Strong — цены и расписание, Бишкек'
    return head(title, f'{d["name"]} в Strong Fitness Club на ул. Курманжан Датка, 562: стоимость, расписание и запись в WhatsApp.', root, IMG[d["img"]], d["slug"] + "/", [ORG, {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Главная","item":BASE},{"@type":"ListItem","position":2,"name":"Направления","item":BASE+"#napravleniya"},{"@type":"ListItem","position":3,"name":d["name"],"item":BASE+d["slug"]+"/"}]}]) + header(root, False) + body + footer(root, False)

os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "index.html"), "w").write(index())
for d in DIRS:
    p = os.path.join(OUT, d["slug"]); os.makedirs(p, exist_ok=True)
    open(os.path.join(p, "index.html"), "w").write(detail(d))
here = os.path.dirname(os.path.abspath(__file__))
shutil.copy(os.path.join(here, "style.css"), OUT)
shutil.copy(os.path.join(here, "app.js"), OUT)
for f in ["logo.jpg","logo-512.jpg","favicon-32.png","apple-touch-icon.png","og.jpg"]:
    shutil.copy(os.path.join(here, f), OUT)
shutil.copytree(os.path.join(here, "fonts"), os.path.join(OUT, "fonts"), dirs_exist_ok=True)
R404 = "/demo-strong/"
nf = f'''<main id="main"><section class="nf"><div class="wrap"><p class="kicker">Ошибка 404</p><h1>Страница <em>не найдена</em></h1><p class="lead">Возможно, ссылка устарела. Вернитесь на главную или выберите направление.</p><div class="actions"><a class="btn" href="{R404}">На главную{ic("arrow")}</a><a class="btn btn-ghost" href="{R404}#napravleniya">Направления</a></div></div></section></main>'''
open(os.path.join(OUT, "404.html"), "w").write(head("Страница не найдена — Strong", "Страница не найдена.", R404, IMG["hero"], "404.html").replace(f'<link rel="canonical" href="{BASE}404.html">', '<meta name="robots" content="noindex">' if INDEXABLE else '') + header(R404, False) + nf + footer(R404, False))
urls = [BASE] + [BASE + d["slug"] + "/" for d in DIRS]
open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>\n")
open(os.path.join(OUT, "robots.txt"), "w").write(("User-agent: *\nAllow: /\n" if INDEXABLE else "User-agent: *\nDisallow:\n") + f"Sitemap: {BASE}sitemap.xml\n")
print("ok", OUT)
