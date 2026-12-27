// Юзернейм кав'ярні в Telegram без @. Поки порожньо, гість сам обирає чат.
const TG_USER = '';
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const curtain = $('#curtain'), live = $('#live'), form = $('#form');

/* Відео: грає лише те, що видно */
let paused = calm;
const visible = new Set();
const sync = v => { if (!paused && visible.has(v)) v.play().catch(() => {}); else if (!v.paused) v.pause(); };
const vio = new IntersectionObserver(es => es.forEach(e => {
  e.isIntersecting ? visible.add(e.target) : visible.delete(e.target); sync(e.target);
}), { threshold: .2 });
$$('video').forEach(v => { v.muted = true; v.addEventListener('play', () => sync(v)); vio.observe(v); });
const label = () => live.textContent = paused ? 'Увімкнути відео' : 'Live loop: пауза';
live.onclick = () => { paused = !paused; label(); $$('video').forEach(sync); };
label();

/* Перехід між сторінками: шторка опускається, потім відкривається нова сторінка */
document.addEventListener('click', e => {
  const a = e.target.closest('a[href$=".html"]');
  if (!a || calm || e.ctrlKey || e.metaKey || e.shiftKey) return;
  e.preventDefault();
  curtain.classList.add('leave');
  const v = curtain.querySelector('video'); visible.add(v); sync(v);
  setTimeout(() => location.href = a.href, 480);
});
addEventListener('pageshow', e => { if (e.persisted) curtain.classList.remove('leave'); });
$('#burger').onclick = e => e.target.setAttribute('aria-expanded', $('nav').classList.toggle('open'));

const rio = new IntersectionObserver(es => es.forEach(e => e.isIntersecting && e.target.classList.add('in')));
$$('.reveal').forEach(el => rio.observe(el));

if ($('#heart')) {
  const phrases = ['Розвивай себе', 'Мрія чекає на тебе', 'Люди потребують тебе'];
  let p = 0;
  $('#heart').onclick = e => {
    const h = e.currentTarget; h.textContent = phrases[++p % 3];
    h.classList.remove('pop'); void h.offsetWidth; h.classList.add('pop');
  };
}

function filter(f) {
  $$('[data-c]').forEach(el => el.hidden = f !== 'all' && el.dataset.c !== f);
  $$('[data-f]').forEach(b => b.setAttribute('aria-pressed', b.dataset.f === f));
}
$$('[data-f]').forEach(b => b.onclick = () => filter(b.dataset.f));
filter('all');

/* Кошик зберігається між сторінками */
function load() { try { return JSON.parse(localStorage.getItem('kv-cart')) || {}; } catch { return {}; } }
let cart = load();
function message() {
  const d = new FormData(form);
  const items = Object.entries(cart).map(([n, q]) => `• ${n} × ${q}`).join('\n');
  return `Вітаю, КАВОЛЮБ! ${items ? 'Хочу замовити:\n' + items : 'Маю запит.'}\nІм’я: ${d.get('n') || '...'}\nЗаберу о: ${d.get('t') || '...'}${d.get('c') ? '\nПобажання: ' + d.get('c') : ''}`;
}
function render() {
  const total = Object.values(cart).reduce((a, b) => a + b, 0);
  $$('[data-count]').forEach(el => el.textContent = total || '');
  $$('[data-add]').forEach(b => b.textContent = cart[b.dataset.add] ? 'Додано: ' + cart[b.dataset.add] : 'Додати');
  if (!form) return;
  $('#cart').innerHTML = Object.entries(cart).map(([n, q]) => `<li><span>${n} × ${q}</span><button type="button" data-del="${n}">Прибрати одну</button></li>`).join('');
  $('#preview').textContent = message();
}
document.addEventListener('click', e => {
  const { add, del } = e.target.dataset;
  if (!add && !del) return;
  if (add) cart[add] = (cart[add] || 0) + 1;
  if (del && !--cart[del]) delete cart[del];
  try { localStorage.setItem('kv-cart', JSON.stringify(cart)); } catch {}
  render();
});
addEventListener('pageshow', () => { cart = load(); render(); });
if (form) {
  form.oninput = render;
  form.onsubmit = e => {
    e.preventDefault();
    const text = encodeURIComponent(message());
    navigator.clipboard?.writeText(message()).catch(() => {});
    open(TG_USER ? `https://t.me/${TG_USER}?text=${text}` : `https://t.me/share/url?url=%20&text=${text}`, '_blank');
    $('#status').textContent = 'Надішліть повідомлення в Telegram, щоб замовлення дійшло. Якщо поле порожнє, вставте скопійований текст.';
  };
}
render();
