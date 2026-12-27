# генератор сторінок: спільні хедер, футер і шторка
def v(n): return f'<video src="assets/videos/{n}.mp4" poster="assets/images/{n}.jpg" autoplay muted loop playsinline preload="metadata"></video>'
def im(n,a): return f'<img src="assets/images/{n}.jpg" alt="{a}" loading="lazy">'
def card(m,t,d,href=None,attr=''):
    body=f'{m}<figcaption><h3>{t}</h3><p>{d}</p></figcaption>'
    return f'<figure class="reveal" {attr}>{f"<a href={href}>{body}</a>" if href else body}</figure>'
def grid(*c): return '<div class="grid">'+''.join(c)+'</div>'
def chips(x): return '<div class="tabs">'+''.join(f'<button data-f="{k}">{t}</button>' for k,t in x)+'</div>'
MAP='https://www.google.com/maps/dir/?api=1&destination=Вишневе,+вул.+Святошинська,+26'
IG='https://instagram.com/kavolyub_vyshneve'
def ext(u,t,c='btn'): return f'<a class="{c}" href="{u}" target="_blank" rel="noopener">{t}</a>'
def btn(u,t): return f'<a class="btn" href="{u}">{t}</a>'
NAV=[('index','Головна'),('menu','Меню'),('drinks','Напої'),('atmosphere','Атмосфера'),('reviews','Відгуки'),('location','Локація'),('order','Замовити')]
def page(n,title,main):
    nav=''.join(f'<a href="{k}.html"{" aria-current=page" if k==n else ""}>{t}{" <b data-count></b>" if k=="order" else ""}</a>' for k,t in NAV)
    open(n+'.html','w').write(f'''<!doctype html><html lang="uk"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | КАВОЛЮБ, Вишневе</title><link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700&family=Nunito:wght@400;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="css/styles.css"></head><body>
<div id="curtain" aria-hidden="true">{v("video_3_cut")}<strong>КАВ♡ЛЮБ</strong></div>
<header><a class="logo" href="index.html">КАВ♡ЛЮБ</a><button id="burger" aria-expanded="false">Меню сайту</button><nav>{nav}</nav></header>
<main class="view">{main}</main>
<footer><strong>КАВ♡ЛЮБ</strong><p>м. Вишневе, вул. Святошинська, 26. Відкриваємось о 09:00.</p>{ext(IG,"@kavolyub_vyshneve","")}</footer>
<button id="live"></button><script src="js/main.js"></script></body></html>''')

page('index','Головна',f'''<div class="hero">{v("video_2_hero")}<div><h1>Втілюємо Любов у Життя 🤍</h1><p>м. Вишневе, Святошинська, 26. З 09:00. Рейтинг 4.6 (48 відгуків)</p>{btn("order.html","Замовити заздалегідь")} {ext(MAP,"Побудувати маршрут","btn ghost")}</div></div>
<div class="phrase"><button id="heart">Розвивай себе</button><p>Торкніться серця, як на наших стаканчиках</p></div>'''+grid(card(im("latte","Лате-арт"),"Меню","Кава, холодне та перекуси","menu.html"),card(im("lemonade","Блакитний лимонад"),"Напої та подача","Подивіться, що ми наливаємо","drinks.html"),card(im("mural","Стінопис у залі"),"Атмосфера","Зал, бариста і стаканчики","atmosphere.html")))

M=[('Еспресо','coffee',0),('Американо','coffee',0),('Капучино','coffee',0),('Лате','coffee',0),('Кава з вершками та карамеллю','coffee',0),('Блакитний лимонад з апельсином','cold',0),('Полуничний смузі','cold',0),('Хот-дог','food',70),('Круасан з куркою','food',90),('Млинці з куркою або червоною рибою','food',0),('Млинці з солодким сиром або шоколадом','food',0)]
rows=''.join(f'<li data-c="{c}"><span>{n}</span><em>{f"{p} грн" if p else "ціну уточнюйте"}</em><button data-add="{n}">Додати</button></li>' for n,c,p in M)
page('menu','Меню','<h1>Меню</h1>'+chips([('all','Усе'),('coffee','Кава та лате-арт'),('cold','Холодні напої'),('food','Десерти та перекуси')])+f'<ul class="list">{rows}</ul><p class="note">Перелік попередній, ціни перевіряються.</p>'+btn("order.html",'До замовлення <b data-count></b>'))

page('drinks','Напої та подача','<h1>Напої та подача</h1>'+grid(card(v("video_2_latte"),"Лате-арт","Щільна молочна піна й малюнок від руки"),card(v("video_3_cut"),"Вершки з карамеллю","Повітряна шапка і тягуча солодкість"),card(v("video_1_cut"),"Полуничний акцент","Яскравий напій зі свіжою ягодою"),card(im("lemonade","Лимонад з м’ятою"),"Блакитний лимонад","Лід, м’ята й апельсин"),card(im("berry","Смузі з полуницею"),"Полуничний смузі","Густий, ягідний, прохолодний"),card(im("coffee","Еспресо та лате"),"Від міцного до м’якого","Темна крема або ніжне молоко"))+btn("menu.html","Відкрити меню"))

page('atmosphere','Атмосфера',f'<div class="hero">{v("video_2_hero")}<div><h1>Кава, зроблена з любов’ю</h1><p>Втілюємо Любов у Життя</p></div></div><h2>У нас у залі</h2>'+grid(card(im("mural","Бариста біля стінопису"),"Стінопис","Кавові гілки, драбинка і маленька планета"),card(im("hall","Бариста за стійкою"),"За стійкою","Меню на дошці та кава на ваших очах"),card(im("cups","Стаканчики з фіолетовими серцями"),"Слова на стаканчиках","Розвивай себе. Мрія чекає на тебе. Люди потребують тебе"))+btn("location.html","Як нас знайти"))

S=[('morning','Ранковий старт','О 09:00 забрати лате дорогою у справах','latte'),('togo','Кава з собою','Замовити заздалегідь і взяти стаканчик зі словами підтримки','cups'),('family','Сімейна пауза','Присісти в залі з млинцями та смузі','berry')]
page('reviews','Відгуки','<h1>4.6 на картах</h1><p>48 відгуків від гостей. Нижче приклади візитів, а справжні відгуки читайте на картах.</p>'+chips([('all','Усі настрої')]+[(k,t) for k,t,d,i in S])+grid(*[card(im(i,t),t,d,attr=f'data-c="{k}"') for k,t,d,i in S])+ext("https://www.google.com/maps/search/?api=1&query=Каволюб+Вишневе+Святошинська+26","Читати відгуки на картах"))

page('location','Локація',f'<h1>Святошинська, 26</h1><div class="box"><p>м. Вишневе, вул. Святошинська, 26</p><p>Відкриваємось о 09:00</p><p>Орієнтир: будинок 26 на вулиці Святошинській.</p>{ext(MAP,"Відкрити маршрут у Google Maps")}</div><iframe title="Карта" loading="lazy" src="https://maps.google.com/maps?q=Вишневе,+Святошинська,+26&output=embed"></iframe>')

page('order','Замовити',f'<h1>Передзамовлення</h1><form id="form"><ul id="cart"></ul><a href="menu.html">Додати з меню</a><label>Ваше ім’я<input name="n" required></label><label>Коли заберете<input name="t" type="time" min="09:00" required></label><label>Чого ще бажаєте<textarea name="c" rows="3"></textarea></label><pre id="preview"></pre><button class="btn">Відправити в Telegram</button><p id="status" role="status"></p></form>{ext(IG,"Написати в Instagram","")}')
