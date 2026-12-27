#!/usr/bin/env python3
"""Пример сайта рода (вымышленная семья): site/voroniny/index.html и site/en/voronin/index.html.
Обе страницы собираются из одного шаблона, чтобы русская и английская не расходились. Запуск: python3 shot/rod-pages.py"""
import os
SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'site')
FONTS = 'https://fonts.googleapis.com/css2?family=Sofia+Sans:wght@400;600;700&amp;family=Sofia+Sans+Extra+Condensed:wght@900&amp;family=Ponomar&amp;family=Great+Vibes&amp;family=Marck+Script&amp;family=PT+Mono&amp;display=swap'
FITA = 'https://fonts.googleapis.com/css2?family=Caveat&amp;text=%D1%B2&amp;display=swap'  # в Great Vibes нет буквы Ѳ, берём одну её
CSS = ''':root{--ink:#10243a;--sky:#8fd3ff;--red:#ff4a2b;--paper:#fff;--pad:clamp(18px,4.4vw,64px);--out:cubic-bezier(.16,1,.3,1);--now:"Sofia Sans Extra Condensed","Arial Narrow",sans-serif;--ustav:Ponomar,serif;--quill:"Great Vibes",Caveat,cursive;--hand:"Marck Script",cursive;--type:"Courier New","PT Mono",monospace;
--g:linear-gradient(160deg,#ffffffd6,#ffffffa8 55%,#eef9ffbd);--g-edge:#fff;--g-sh:inset 0 0 0 3px #ffffff59,inset 0 2px 0 #fff,0 24px 46px -22px #10243a80,0 3px 8px -3px #10243a33;--g-sm:0 8px 18px -10px #10243a80;--g-line:#10243a26;
--g-day:radial-gradient(760px 520px at 88% 24%,#8fd3ffb3,#8fd3ff00 66%),radial-gradient(700px 480px at 34% 104%,#8fd3ff99,#8fd3ff00 66%),radial-gradient(560px 420px at 103% 100%,#ffd3c8b3,#ffd3c800 64%),#f7fcff}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:16px}body{margin:0;color:var(--ink);background:#fff;font:17px/1.45 "Sofia Sans",sans-serif;overflow-x:clip}
h1,h2{font:900 1em/.9 var(--now);margin:0;text-wrap:balance}h2{font-size:clamp(36px,4.4vw,64px);margin-bottom:22px}p,figure,ul{margin:0;padding:0}img{display:block;width:100%;height:auto}a{color:inherit;text-underline-offset:.2em}
a:focus-visible,button:focus-visible{outline:3px solid currentColor;outline-offset:4px}.gate .cta:focus-visible{outline-color:var(--ink)}.end .cta:focus-visible{outline-color:#fff}h1:focus{outline:0}section{position:relative;padding:clamp(48px,5.6vw,88px) var(--pad);overflow:clip}
.cta{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:8px 18px;border:0;border-radius:12px;background:var(--ink);color:#fff;font:700 17px/1.3 "Sofia Sans",sans-serif;text-decoration:none;cursor:pointer;transition:background .2s,color .2s}.cta:hover{background:var(--red);color:var(--ink)}
.demo{display:flex;flex-wrap:wrap;justify-content:space-between;gap:2px 24px;padding:9px var(--pad);background:var(--ink);color:#fff;font-size:15px}.demo a{padding:3px 0;font-weight:700;color:var(--sky)}
.top{position:relative;background:linear-gradient(#bfe6ff,var(--sky));overflow:clip;isolation:isolate}.bar{display:flex;align-items:center;gap:28px;padding:16px var(--pad);font-weight:700}
.ag{display:flex;align-items:center;gap:12px;font:900 24px/1 var(--now);text-align:left}.ag i{flex:none;display:grid;place-items:center;width:44px;height:44px;border-radius:50%;background:var(--red);font:900 20px/1 var(--now);box-shadow:0 0 0 4px #ff4a2b40}.ag small{display:block;margin-top:3px;font:400 13px/1 "Sofia Sans",sans-serif}
.bar nav{display:flex;gap:24px;margin-left:auto}.bar nav a{padding:8px 0}.lock{white-space:nowrap;padding:9px 14px;border-radius:11px;background:#ffffffd9}
.hero{padding:clamp(18px,2vw,34px) var(--pad) clamp(230px,29vw,470px);text-align:center}.old{font:400 clamp(26px,3vw,44px)/1.1 var(--ustav);color:#c42c10}h1{font-size:clamp(84px,12.5vw,200px);line-height:.86;letter-spacing:-.03em}.hero p{margin:14px auto 0;font-size:clamp(17px,1.5vw,21px)}
.vil{position:absolute;z-index:-1;left:50%;translate:-50% 0;bottom:-3px;width:max(100%,900px);max-width:none}.num{display:flex;justify-content:center;flex-wrap:wrap;gap:10px;margin-top:20px;list-style:none}.num li{padding:9px 16px 11px;border-radius:13px;background:#ffffffe8;font-weight:700}.num b{font:900 26px/1 var(--now);margin-right:6px}
.day{background:var(--g-day)}.ppl{display:grid;grid-template-columns:repeat(6,1fr);gap:16px;list-style:none}.ppl li{padding:12px 12px 16px;border:1px solid var(--g-edge);border-radius:20px;background:var(--g);box-shadow:var(--g-sh);font-size:15px;line-height:1.3}.ppl img{border-radius:12px;margin-bottom:10px}.ppl b{display:block;font:900 26px/1 var(--now)}.ppl small{display:block;margin:3px 0 6px;font:700 13px/1 var(--type);color:#c42c10}
.tag{display:table;margin-top:8px;padding:3px 9px 4px;border-radius:7px;background:var(--ink);color:#fff;font-size:12.5px;font-weight:700;line-height:1.2}.tag.ok{background:var(--red);color:var(--ink)}
.fam{position:relative;aspect-ratio:2;max-width:940px;margin:0 auto;container-type:inline-size}.fam svg{position:absolute;inset:0;width:100%;height:100%}.fam path{fill:none;stroke:var(--ink);stroke-width:.55}.st{position:absolute;width:16.5%;left:var(--x);top:var(--y);translate:-50% -50%;rotate:var(--r);text-align:center}.st i{display:block;background:var(--sky);padding:5.5%;--t:radial-gradient(circle,#0000 3px,#000 3.6px);-webkit-mask:var(--t) -6px -6px/12px 12px,linear-gradient(#000 0 0) center/calc(100% - 11px) calc(100% - 11px) no-repeat;mask:var(--t) -6px -6px/12px 12px,linear-gradient(#000 0 0) center/calc(100% - 11px) calc(100% - 11px) no-repeat}.st b{position:relative;display:inline-block;margin-top:-5px;padding:3px 12px 5px;background:#fff;box-shadow:0 2px 6px -2px #10243a66;font:400 max(15px,2.6cqw)/1 var(--hand)}
.dcs{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}.dcs figure{display:flex;flex-direction:column;padding:26px 26px 18px;background:linear-gradient(100deg,#fbf2dc,#f3e4c2);box-shadow:0 16px 30px -20px #10243a;rotate:var(--r)}.dcs p{flex:1;min-height:112px;padding-bottom:16px;font-size:27px;line-height:1.25;color:#3a2a14}.dcs figcaption{padding-top:12px;border-top:1px dashed #3a2a1466;font:700 13px/1.4 var(--type)}.dcs em{display:block;margin-bottom:8px;font:400 16px/1.35 "Sofia Sans",sans-serif}.dcs figcaption span{display:block;margin-top:4px;font-weight:400}.dn{max-width:62ch;margin-top:20px;font-size:15px;color:#10243acc}.f0{font-family:var(--ustav)}.f1{font-family:var(--quill)}.f2{font-family:var(--hand)}
.end{display:flex;flex-wrap:wrap;gap:16px 40px;align-items:center;justify-content:space-between;padding:26px var(--pad);background:var(--ink);color:#fff}.end .cta{background:var(--sky);color:var(--ink)}.end .cta:hover{background:var(--red)}
.gate{position:fixed;inset:0;z-index:20;display:grid;place-items:center;overflow:auto;padding:18px;background:#8fd3ff73;-webkit-backdrop-filter:blur(9px);backdrop-filter:blur(9px);transition:opacity .45s,visibility .45s}.gate[hidden]{display:none}.gate.out{opacity:0;visibility:hidden}.gate form{width:min(430px,100%);padding:30px 30px 26px;border:1px solid #fff;border-radius:26px;background:linear-gradient(160deg,#fffffff5,#ffffffe0);box-shadow:0 34px 70px -30px #10243a;text-align:center;transition:transform .45s var(--out)}.gate.out form{transform:translateY(-14px) scale(.98)}.gate .ag{justify-content:center}.gate h2{font-size:46px;margin:18px 0 8px}.gate .code{display:flex;justify-content:center;gap:8px;margin:18px 0}.gate .code i{display:grid;place-items:center;width:52px;height:60px;border:1.5px solid #10243a59;border-radius:12px;background:#fff;font:900 34px/1 var(--now)}.gate .cta{width:100%}.gate p{text-wrap:balance}.gate form>small{display:block;margin-top:12px;font-size:14px;color:#10243acc}html.shut{overflow:hidden}
@media(max-width:1100px){.ppl{grid-template-columns:repeat(3,1fr)}}@media(max-width:820px){.bar nav{display:none}.lock{margin-left:auto}.fam{aspect-ratio:1.5;margin-inline:-6px}.st{width:22%}.end .cta{width:100%}}@media(max-width:700px){.dcs{grid-template-columns:1fr}}@media(max-width:560px){.ppl{grid-template-columns:repeat(2,1fr)}}@media(max-width:350px){.bar .ag small{display:none}}@media(max-width:480px){.bar{gap:12px}.bar .ag{font-size:21px}.lock{padding:8px 11px;font-size:14.5px}.st b{padding-inline:7px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}.gate,.gate form{transition:none}}'''
JS = '''(()=>{const g=document.querySelector('.gate'),h=document.documentElement,rest=[...document.body.children].filter(e=>e!==g&&e.tagName!=='SCRIPT');
g.hidden=false;h.classList.add('shut');rest.forEach(e=>e.inert=true);g.querySelector('button').focus({preventScroll:true});
g.firstElementChild.addEventListener('submit',e=>{e.preventDefault();rest.forEach(e=>e.inert=false);h.classList.remove('shut');g.classList.add('out');document.querySelector('h1').focus({preventScroll:true});setTimeout(()=>g.remove(),500)})})()'''
# если сам скрипт карты не загрузился, показать картинку из <noscript>
FAIL = "document.querySelectorAll('.rm').forEach(e=>{e.innerHTML=e.textContent;e.classList.add('off')})"
TREE = [('p4', 11, 25, -4), ('p1', 11, 75, 4), ('p2', 50, 25, 3), ('p5', 50, 75, -3), ('p3', 89, 25, -2), ('p6', 89, 75, 4)]
LINES = ('M22 22H50V73H22', 'M50 47H70V22H100', 'M100 22H130V73H100', 'M130 47H150', 'M150 47V22H178', 'M150 47V73H178')
RU = dict(lang='ru', out='voroniny/index.html', up='../', home='../', og='rod/og-ru.jpg', url='https://genmetrika.com/voroniny/', locale='ru_RU',
  title='Воронины — пример сайта рода', desc='Карта расселения, древо, люди и документы одной семьи. Пример сайта, который агентство сдаёт клиенту под своим брендом. Семья вымышлена.',
  demo='Это пример: так сайт увидит ваш клиент. Семья вымышлена.', back='← Вернуться на GenMetrika', ag='ВА', brand='Ваше агентство', sub='генеалогические исследования',
  nav=('Карта', 'Люди', 'Древо', 'Документы'), navl='Разделы', lock='Только для семьи', old='Родъ изъ Зарѣчья', name='Воронины', first='От первой записи 1684 года до наших дней.',
  num=(('11', 'поколений'), ('214', 'человек'), ('12', 'мест'), ('87', 'документов')), h=('Где жили Воронины', 'Люди', 'Древо', 'Документы'),
  maplab='Карта расселения семьи Ворониных: три ветви рода с 1684 года до наших дней', mapalt='Карта: из деревни Заречье три ветви семьи расходятся в 11 городов', treelab='Древо: Степан и Мария, их сын Фёдор с женой Анной, внуки Дуня и Пётр',
  ppl=(('p4', 'Степан', '1789–1861', 'Самоварный мастер, Москва', 'Доказано', 1), ('p1', 'Мария', '1795–1870', 'Жена Степана', 'Вероятно', 0), ('p2', 'Фёдор', '1831–1880', 'Торговец, Нижний Новгород', 'Доказано', 1), ('p5', 'Анна', '1840–1919', 'Учительница, Казань', 'Доказано', 1), ('p6', 'Пётр', '1868–1938', 'Путеец, Томск', 'Доказано', 1), ('p3', 'Дуня', '1880–1961', 'Курсистка, Петербург', 'Рассказ', 0)),
  docs=(('', 'Писцовая книга, 1684 · Доказано', 'Ф. 90684, оп. 1, д. 87, л. 12 об.'), ('', 'Метрическая книга, 1858 · Доказано', 'Ф. 90858, оп. 3, д. 41, л. 9'), ('', 'Письмо Дуни, 1899', 'Семейный архив, папка 2, л. 5')), dn='Записи и шифры вымышлены вместе с семьёй. На настоящем сайте здесь стоят архив, фонд, опись, дело и лист.',
  end='Собрано агентством «Ваше агентство». Семья вымышлена.', want='Обсудить такой сайт для клиента →', gh='Сайт семьи Ворониных', gp='Сайт видят только родные. Вход по коду из письма.', go='Войти', gs='Это пример: код уже подставлен.')
EN = dict(lang='en', out='en/voronin/index.html', up='../../', home='../', og='rod/og-en.jpg', url='https://genmetrika.com/en/voronin/', locale='en_GB',
  title='The Voronins: a sample family website', desc='A settlement map, a family tree, people and documents of one family. A sample of the website an agency hands to its client under its own brand. The family is fictional.',
  demo='This is a sample: what your client will see. The family is fictional.', back='← Back to GenMetrika', ag='YA', brand='Your agency', sub='genealogical research',
  nav=('Map', 'People', 'Tree', 'Documents'), navl='Sections', lock='Family only', old='A family from Zarechye', name='Voronin', first='From the first record in 1684 to the present day.',
  num=(('11', 'generations'), ('214', 'people'), ('12', 'places'), ('87', 'documents')), h=('Where the Voronins lived', 'People', 'Tree', 'Documents'),
  maplab='Settlement map of the Voronin family: three branches from 1684 to the present day', mapalt='Map: three branches of the family spread from Zarechye village to 11 cities', treelab='Tree: Stepan and Maria, their son Fyodor with his wife Anna, grandchildren Dunya and Pyotr',
  ppl=(('p4', 'Stepan', '1789–1861', 'Samovar maker, Moscow', 'Proven', 1), ('p1', 'Maria', '1795–1870', 'Stepan’s wife', 'Likely', 0), ('p2', 'Fyodor', '1831–1880', 'Trader, Nizhny Novgorod', 'Proven', 1), ('p5', 'Anna', '1840–1919', 'Teacher, Kazan', 'Proven', 1), ('p6', 'Pyotr', '1868–1938', 'Railwayman, Tomsk', 'Proven', 1), ('p3', 'Dunya', '1880–1961', 'Student, St Petersburg', 'Family account', 0)),
  docs=(('Zarechye village, and in it the household of Ivashka Voronin', 'Land survey book, 1684 · Proven', 'Fonds 90684, series 1, file 87, f. 12v'), ('Fyodor, son of Stepan, Voronin and Anna Petrova', 'Parish register, 1858 · Proven', 'Fonds 90858, series 3, file 41, f. 9'), ('Dear mother, the courses have begun, my room is quiet', 'Dunya’s letter, 1899', 'Family archive, folder 2, f. 5')), dn='The records and references are fictional, like the family. On a real website this line names the archive, fonds, series, file and folio.',
  end='Made by “Your agency”. The family is fictional.', want='Discuss a website like this for a client →', gh='The Voronin family website', gp='Only relatives can see it. They enter with a code from a letter.', go='Enter', gs='This is a sample: the code is already filled in.')
ORIG = (('f0', '-1', 'Деревня Зарѣчье, а в ней дворъ Ивашки Воронина'), ('f1', '.8', 'Ѳедоръ Степановъ Воронинъ и Анна Петрова'), ('f2', '-.6', 'Дорогая матушка, курсы начались, комната тихая'))
def page(t):
    up, names = t['up'], {p[0]: p[1] for p in t['ppl']}; other = EN if t is RU else RU
    pic = lambda i, lazy=' loading="lazy"': f'<img src="{up}{i}.webp" width="420" height="420" alt=""{lazy}>'
    ag = f'<div class="ag"><i aria-hidden="true">{t["ag"]}</i><span>{t["brand"]}<small>{t["sub"]}</small></span></div>'
    ru = ' lang="ru"' if t is EN else ''
    ids = ('map', 'people', 'tree', 'docs')
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<title>{t['title']}</title>
<meta name="robots" content="noindex">
<meta name="description" content="{t['desc']}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:url" content="{t['url']}">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:image" content="https://genmetrika.com/{t['og']}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="{FITA}">
<link rel="stylesheet" href="{up}rod/rodmap.css">
<style>{CSS}</style>
<script defer src="{up}rod/rodmap.js" onerror="{FAIL}"></script>
</head>
<body>
<div class="demo"><span>{t['demo']}</span><a href="{t['home']}">{t['back']}</a></div>
<main>
<div class="top">
<div class="bar">{ag}<nav aria-label="{t['navl']}">{''.join(f'<a href="#{i}">{n}</a>' for i, n in zip(ids, t['nav']))}</nav><span class="lock">{t['lock']}</span></div>
<div class="hero"><div class="old">{t['old']}</div><h1 tabindex="-1">{t['name']}</h1><p>{t['first']}</p><ul class="num">{''.join(f'<li><b>{a}</b>{b}</li>' for a, b in t['num'])}</ul></div>
<img class="vil" src="{up}village.webp" width="2488" height="850" alt="">
</div>
<section class="day" id="map"><h2>{t['h'][0]}</h2>
<div class="rm" data-map="{t['lang']}" role="group" aria-label="{t['maplab']}"><noscript><img class="rm-pic" src="{up}rod/map-{t['lang']}.webp" width="1360" height="760" alt="{t['mapalt']}"></noscript></div></section>
<section id="people"><h2>{t['h'][1]}</h2>
<ul class="ppl">{''.join(f'<li>{pic(i)}<b>{n}</b><small>{y}</small>{d}<span class="tag{" ok" if ok else ""}">{s}</span></li>' for i, n, y, d, s, ok in t['ppl'])}</ul></section>
<section class="day" id="tree"><h2>{t['h'][2]}</h2>
<div class="fam" role="img" aria-label="{t['treelab']}"><svg viewBox="0 0 200 100" preserveAspectRatio="none" aria-hidden="true">{''.join(f'<path d="{d}" vector-effect="non-scaling-stroke" style="stroke-width:2.4px"/>' for d in LINES)}</svg>{''.join(f'<div class="st" style="--x:{x}%;--y:{y}%;--r:{r}deg"><i>{pic(i)}</i><b>{names[i]}</b></div>' for i, x, y, r in TREE)}</div></section>
<section id="docs"><h2>{t['h'][3]}</h2>
<div class="dcs">{''.join(f'<figure style="--r:{r}deg"><p class="{f}"{ru}>{o}</p><figcaption>{f"<em>{tr}</em>" if tr else ""}{c}<span>{ref}</span></figcaption></figure>' for (f, r, o), (tr, c, ref) in zip(ORIG, t['docs']))}</div><p class="dn">{t['dn']}</p></section>
</main>
<div class="end"><span>{t['end']}</span><a class="cta" href="{t['home']}#call">{t['want']}</a></div>
<div class="gate" role="dialog" aria-modal="true" aria-label="{t['gh']}" hidden><form>{ag}<h2>{t['gh']}</h2><p>{t['gp']}</p><div class="code" aria-hidden="true"><i>1</i><i>6</i><i>8</i><i>4</i></div><button class="cta">{t['go']}</button><small>{t['gs']}</small></form></div>
<script>{JS}</script>
</body>
</html>
'''
for t in (RU, EN):
    p = os.path.join(SITE, t['out']); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(page(t)); print(t['out'], os.path.getsize(p))
