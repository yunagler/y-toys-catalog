"""Build Y Toys catalog v2 - with order cart + WhatsApp"""
import json, os, re
from collections import OrderedDict

# Load data
with open(r'C:\Users\DELL\y-toys-marketing\products.json', 'r', encoding='utf-8') as f:
    products = json.load(f)
with open(r'C:\Users\DELL\y-toys-marketing\categories.json', 'r', encoding='utf-8') as f:
    categories = json.load(f)
with open(r'C:\Users\DELL\y-toys-marketing\cart.js', 'r', encoding='utf-8') as f:
    cart_js = f.read()

img_dir = r'C:\Users\DELL\y-toys-marketing\images'

# Clean categories
for p in products:
    p['category'] = p['category'].rstrip('-').strip()

# Clean names
for p in products:
    n = p['name']
    n = n.replace("רס'אוונג", "אוונג'רס")
    n = n.replace("י'פיג", "פיג'י")
    n = n.replace("ודיסני'", "דיסני - ")
    n = n.replace("'סטיץ", "סטיץ'")
    n = n.replace("M 'בובת", "בובת סטיץ' M")
    n = n.replace("JE 'סטיץ", "סטיץ' JE")
    n = n.replace("JE (B) 'סטיץ", "סטיץ' JE (B)")
    n = re.sub(r'\([A-Z]\d+\)', '', n).strip()
    p['name'] = n

# Group by category
cat_products = OrderedDict()
for p in products:
    cat = p['category']
    if cat not in cat_products:
        cat_products[cat] = []
    cat_products[cat].append(p)

cat_icons = {
    'אביזירי ילדות':'💅','אביזרי מטבח':'🍳','אוהל':'⛺',
    'קליעה למטרה/אקדחי חיצים':'🎯','בובות':'🧸','בובות פרווה':'🐻',
    'בועות סבון':'🫧','גיבורי על':'🦸','הרכבות':'🧩','חלל':'🚀',
    'משגרים/טיסנים':'✈️','טרולי':'🧳','כלי נגינה':'🎵','לאבובו':'🧸',
    'מחיק/לוח מגנטי':'📝','מגנטים':'🧲','מוצרי ניקיון':'🧹',
    'מוצרי קיץ':'☀️','מזוודה קלאסית':'💼','מטבחים':'👨‍🍳',
    'מכוניות מרוץ':'🏎️','מכוניות שלט':'🎮','מכשירי מטבח':'🔌',
    'מליסה ודאג':'🎨','מצלמות':'📸','פינבול/משחקי הוקי':'🏒',
    'משחקי חוץ':'🌳','משחקי מים':'💧','משחקי פנאי':'🎲',
    'מתקן מים':'🚿','סקוושי':'🤏','ערכות בתיק':'🎒',
    'פנאי ושונות':'🎪','קופה רושמת':'💰','קליי':'🏺',
    'רהיטי ילדים':'🪑','רולבול':'🎳','שקי אגרוף':'🥊',
}

# Build cat nav
cat_nav = ''
for idx, (name, prods) in enumerate(cat_products.items()):
    icon = cat_icons.get(name, '📦')
    cat_nav += f'<a href="#cat-{idx}" class="cat-chip" data-category="cat-{idx}"><span class="cat-icon">{icon}</span><span class="cat-name">{name}</span><span class="cat-count">{len(prods)}</span></a>\n'

# Build product sections
sections = ''
for idx, (cat_name, prods) in enumerate(cat_products.items()):
    icon = cat_icons.get(cat_name, '📦')
    sections += f'''<section class="category-section" id="cat-{idx}">
<div class="category-header"><div class="category-title">
<span class="category-icon">{icon}</span><h2>{cat_name}</h2>
<span class="product-count">{len(prods)} פריטים</span>
</div></div><div class="products-grid">\n'''

    for p in prods:
        sku = p['sku']
        name = p['name']
        mn = int(p['min_order']) if p['min_order'] else 1
        img = p.get('image', '')
        img_path = os.path.join(img_dir, img) if img else ''
        has_img = os.path.exists(img_path) if img_path else False
        img_html = f'<img src="images/{img}" alt="{name}" loading="lazy" />' if has_img else '<div class="no-image">📦</div>'
        badge = f'<span class="min-badge">מינימום {mn} יח\'</span>' if mn > 1 else ''

        sections += f'''<div class="product-card" data-sku="{sku}" data-name="{name}" data-min="{mn}">
<div class="product-image-wrap">{img_html}{badge}</div>
<div class="product-info">
<h3 class="product-name">{name}</h3>
<div class="product-sku">מק"ט: {sku}</div>
<div class="card-order-row"><button class="qty-minus" data-sku="{sku}">−</button><span class="qty-display" id="qty-{sku}">0</span><button class="qty-plus" data-sku="{sku}">+</button></div>
</div></div>\n'''

    sections += '</div></section>\n'

# Full HTML (no f-string for the JS part)
html = f'''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Y שיווק צעצועים - קטלוג 2026</title>
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
:root{{--primary:#FF6B35;--primary-dark:#E55A2B;--primary-light:#FF8F66;--secondary:#4ECDC4;--secondary-dark:#3DBDB5;--accent:#FFE66D;--dark:#1A1A2E;--text:#2D3436;--text-light:#636E72;--bg:#F8F9FA;--shadow-sm:0 2px 8px rgba(0,0,0,0.06);--shadow-md:0 4px 20px rgba(0,0,0,0.08);--shadow-lg:0 8px 40px rgba(0,0,0,0.12);--radius:16px}}
body{{font-family:'Heebo',sans-serif;background:var(--bg);color:var(--text);line-height:1.6}}
.hero{{background:linear-gradient(135deg,var(--primary),#FF8F66 40%,var(--accent) 70%,var(--secondary));padding:50px 24px 40px;text-align:center;position:relative;overflow:hidden}}
.hero h1{{font-size:clamp(2rem,6vw,4rem);font-weight:900;color:#fff;text-shadow:0 3px 15px rgba(0,0,0,.15);margin-bottom:8px}}
.hero h1 .y{{font-size:1.3em;color:var(--accent)}}
.hero-sub{{font-size:clamp(1rem,2.5vw,1.3rem);color:rgba(255,255,255,.9);margin-bottom:24px}}
.hero-stats{{display:flex;justify-content:center;gap:24px;flex-wrap:wrap}}
.hero-stat{{background:rgba(255,255,255,.2);backdrop-filter:blur(8px);padding:12px 22px;border-radius:14px;text-align:center;min-width:110px}}
.hero-stat .n{{font-size:1.8rem;font-weight:800;color:#fff;display:block;line-height:1.1}}
.hero-stat .l{{font-size:.8rem;color:rgba(255,255,255,.85)}}
.toolbar{{position:sticky;top:0;z-index:100;background:rgba(255,255,255,.95);backdrop-filter:blur(16px);border-bottom:1px solid rgba(0,0,0,.06);padding:12px 20px}}
.toolbar.scrolled{{box-shadow:var(--shadow-md)}}
.toolbar-inner{{max-width:1400px;margin:0 auto;display:flex;align-items:center;gap:12px;flex-wrap:wrap}}
.search-box{{flex:1;min-width:200px;position:relative}}
.search-box input{{width:100%;padding:10px 16px 10px 40px;border:2px solid #e8e8e8;border-radius:50px;font-size:14px;font-family:inherit;background:var(--bg)}}
.search-box input:focus{{outline:none;border-color:var(--primary);background:#fff}}
.search-box .si{{position:absolute;left:14px;top:50%;transform:translateY(-50%);font-size:16px;opacity:.4}}
.view-toggle{{display:flex;gap:3px;background:var(--bg);padding:3px;border-radius:10px}}
.view-btn{{padding:7px 12px;border:none;background:0;border-radius:8px;cursor:pointer;font-size:15px}}
.view-btn.active{{background:#fff;box-shadow:var(--shadow-sm)}}
.results-count{{font-size:13px;color:var(--text-light);white-space:nowrap}}
.cat-nav{{background:#fff;padding:14px 20px;overflow-x:auto;white-space:nowrap;border-bottom:1px solid rgba(0,0,0,.04)}}
.cat-nav-inner{{max-width:1400px;margin:0 auto;display:flex;gap:7px}}
.cat-chip{{display:inline-flex;align-items:center;gap:5px;padding:7px 14px;background:var(--bg);border:2px solid transparent;border-radius:50px;text-decoration:none;color:var(--text);font-size:12px;font-weight:500;white-space:nowrap;cursor:pointer;transition:all .2s;-webkit-tap-highlight-color:transparent}}
.cat-chip:hover,.cat-chip:active{{background:#fff;border-color:var(--primary-light)}}
.cat-chip.active{{background:var(--primary);color:#fff;border-color:var(--primary)}}
.cat-icon{{font-size:14px}}.cat-count{{background:rgba(0,0,0,.08);padding:1px 7px;border-radius:20px;font-size:10px;font-weight:600}}
.cat-chip.active .cat-count{{background:rgba(255,255,255,.3)}}
.main-content{{max-width:1400px;margin:0 auto;padding:24px 20px 80px}}
.category-section{{margin-bottom:40px;scroll-margin-top:70px}}
.category-header{{margin-bottom:18px;padding-bottom:12px;border-bottom:3px solid var(--primary)}}
.category-title{{display:flex;align-items:center;gap:10px}}
.category-icon{{font-size:1.8rem}}
.category-title h2{{font-size:1.4rem;font-weight:700;color:var(--dark)}}
.product-count{{background:var(--primary);color:#fff;padding:3px 12px;border-radius:20px;font-size:12px;font-weight:600}}
.products-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:16px}}
.products-grid.list-view{{grid-template-columns:1fr;gap:10px}}
.product-card{{background:#fff;border-radius:var(--radius);overflow:hidden;box-shadow:var(--shadow-sm);cursor:pointer;position:relative;transition:all .3s}}
.product-card:hover{{transform:translateY(-4px);box-shadow:var(--shadow-lg)}}
.product-image-wrap{{position:relative;width:100%;padding-top:100%;background:linear-gradient(135deg,#f5f7fa,#e8ecf1);overflow:hidden}}
.product-image-wrap img{{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;padding:10px;transition:transform .4s}}
.product-card:hover .product-image-wrap img{{transform:scale(1.06)}}
.product-image-wrap .no-image{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:2.5rem;opacity:.3}}
.min-badge{{position:absolute;top:8px;right:8px;background:var(--primary);color:#fff;padding:3px 10px;border-radius:20px;font-size:10px;font-weight:600;z-index:2}}
.product-info{{padding:12px 14px 14px}}
.product-name{{font-size:.9rem;font-weight:600;color:var(--dark);margin-bottom:4px;line-height:1.4;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}}
.product-sku{{font-size:.75rem;color:var(--text-light);font-weight:500;direction:ltr;text-align:right}}
.card-order-row{{display:flex;align-items:center;justify-content:center;gap:0;margin-top:8px;background:var(--bg);border-radius:10px;overflow:hidden;border:2px solid #e0e0e0}}
.card-order-row button{{width:42px;height:38px;border:none;background:#fff;font-size:1.3rem;font-weight:700;cursor:pointer;color:var(--text);-webkit-tap-highlight-color:transparent;transition:background .1s}}
.card-order-row button:active{{background:var(--primary-light);color:#fff}}
.qty-display{{min-width:44px;text-align:center;font-size:1rem;font-weight:700;color:var(--text-light)}}
.qty-display.has-qty{{color:var(--primary);font-size:1.15rem}}
.card-order-row.active{{border-color:var(--primary);background:#fff5f0}}
.order-fab{{position:fixed;bottom:20px;right:20px;background:#25D366;color:#fff;border:none;border-radius:16px;padding:14px 22px;font-family:inherit;font-size:1rem;font-weight:700;cursor:pointer;box-shadow:0 6px 25px rgba(37,211,102,.5);z-index:200;display:none;align-items:center;gap:10px;-webkit-tap-highlight-color:transparent}}
.order-fab.visible{{display:flex}}
.order-fab:active{{transform:scale(.95)}}
.fab-badge{{background:#fff;color:#25D366;width:26px;height:26px;border-radius:50%;font-size:13px;font-weight:800;display:flex;align-items:center;justify-content:center}}
.order-overlay{{display:none;position:fixed;inset:0;background:rgba(0,0,0,.5);z-index:300}}
.order-overlay.open{{display:block}}
.order-panel{{position:fixed;bottom:0;left:0;right:0;max-height:85vh;background:#fff;border-radius:20px 20px 0 0;z-index:301;transform:translateY(100%);transition:transform .35s ease;display:flex;flex-direction:column;box-shadow:0 -10px 40px rgba(0,0,0,.15)}}
.order-panel.open{{transform:translateY(0)}}
.order-handle{{width:40px;height:5px;background:#ddd;border-radius:5px;margin:10px auto}}
.order-header{{padding:6px 20px 12px;border-bottom:1px solid #eee;display:flex;align-items:center;justify-content:space-between}}
.order-header h2{{font-size:1.15rem;font-weight:700}}
.order-close{{background:0;border:0;font-size:28px;color:#999;cursor:pointer;padding:4px 8px;-webkit-tap-highlight-color:transparent}}
.order-list{{flex:1;overflow-y:auto;padding:10px 20px;max-height:35vh}}
.order-row{{display:flex;justify-content:space-between;align-items:center;padding:9px 0;border-bottom:1px solid #f0f0f0;font-size:.85rem}}
.order-row-name{{flex:1;font-weight:600}}.order-row-sku{{color:var(--text-light);font-size:.78rem;margin:0 10px;direction:ltr}}
.order-row-qty{{font-weight:700;color:var(--primary);white-space:nowrap}}
.order-total{{text-align:center;padding:8px;font-weight:600}}
.order-footer{{padding:14px 20px 20px;border-top:2px solid #f0f0f0}}
.order-footer input{{width:100%;padding:12px 14px;border:2px solid #e0e0e0;border-radius:12px;font-family:inherit;font-size:1rem;margin-bottom:8px;-webkit-appearance:none}}
.order-footer input:focus{{outline:none;border-color:#25D366}}
.wa-send-btn{{width:100%;padding:16px;background:#25D366;color:#fff;border:none;border-radius:14px;font-family:inherit;font-size:1.1rem;font-weight:700;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:10px;-webkit-tap-highlight-color:transparent}}
.wa-send-btn:active{{background:#1da851}}
.order-clear{{width:100%;padding:10px;background:0;border:1px solid #ddd;border-radius:10px;color:#999;font-family:inherit;font-size:.85rem;cursor:pointer;margin-top:8px;-webkit-tap-highlight-color:transparent}}
.lightbox{{display:none;position:fixed;inset:0;z-index:1000;background:rgba(0,0,0,.85);align-items:center;justify-content:center;padding:30px}}
.lightbox.active{{display:flex}}
.lightbox-content{{background:#fff;border-radius:20px;max-width:500px;width:100%;overflow:hidden;box-shadow:0 20px 60px rgba(0,0,0,.15)}}
.lightbox-image{{width:100%;padding-top:80%;position:relative;background:linear-gradient(135deg,#f5f7fa,#e8ecf1)}}
.lightbox-image img{{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;padding:16px}}
.lightbox-info{{padding:20px;text-align:center}}
.lightbox-info h3{{font-size:1.2rem;margin-bottom:6px}}
.lightbox-info .sku{{color:var(--text-light);font-size:.85rem;margin-bottom:3px}}
.lightbox-info .moi{{color:var(--primary);font-weight:600;font-size:.9rem}}
#lightboxClose{{position:absolute;top:16px;left:16px;width:40px;height:40px;border-radius:50%;border:none;background:rgba(255,255,255,.2);color:#fff;font-size:22px;cursor:pointer;display:flex;align-items:center;justify-content:center}}
.back-to-top{{position:fixed;bottom:20px;left:20px;width:48px;height:48px;background:var(--primary);color:#fff;border:none;border-radius:50%;font-size:20px;cursor:pointer;box-shadow:var(--shadow-md);opacity:0;transform:translateY(20px);z-index:50;transition:all .3s}}
.back-to-top.visible{{opacity:1;transform:translateY(0)}}
.footer{{background:var(--dark);color:rgba(255,255,255,.7);text-align:center;padding:30px 20px}}
.footer-brand{{font-size:1.4rem;font-weight:800;color:#fff;margin-bottom:6px}}
.footer-brand .y{{color:var(--primary)}}
.no-results{{display:none;text-align:center;padding:60px 20px;color:var(--text-light)}}
.no-results.visible{{display:block}}
.no-results .emoji{{font-size:3rem;margin-bottom:12px}}
@media(max-width:768px){{.hero{{padding:35px 16px 30px}}.hero-stat{{padding:10px 16px;min-width:90px}}.hero-stat .n{{font-size:1.4rem}}.products-grid{{grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:10px}}}}
@media(max-width:480px){{.products-grid{{grid-template-columns:repeat(2,1fr);gap:8px}}.product-info{{padding:8px 10px 10px}}.product-name{{font-size:.82rem}}}}
@media print{{.toolbar,.cat-nav,.back-to-top,.lightbox,.order-fab,.order-overlay,.order-panel{{display:none!important}}.products-grid{{grid-template-columns:repeat(4,1fr)}}}}
</style>
</head>
<body>

<header class="hero">
<h1><span class="y">Y</span> שיווק צעצועים</h1>
<p class="hero-sub">המגוון הרחב ביותר של צעצועים איכותיים במחירים תחרותיים</p>
<div class="hero-stats">
<div class="hero-stat"><span class="n">{len(products)}</span><span class="l">מוצרים</span></div>
<div class="hero-stat"><span class="n">{len(cat_products)}</span><span class="l">קטגוריות</span></div>
<div class="hero-stat"><span class="n">2026</span><span class="l">קולקציה חדשה</span></div>
</div>
</header>

<div class="toolbar" id="toolbar"><div class="toolbar-inner">
<div class="search-box"><span class="si">🔍</span>
<input type="text" id="searchInput" placeholder="חיפוש מוצר..." autocomplete="off" /></div>
<div class="view-toggle">
<button class="view-btn active" data-view="grid">▦</button>
<button class="view-btn" data-view="list">☰</button></div>
<span class="results-count" id="resultsCount">{len(products)} מוצרים</span>
</div></div>

<nav class="cat-nav"><div class="cat-nav-inner">{cat_nav}</div></nav>

<main class="main-content">
{sections}
<div class="no-results" id="noResults"><div class="emoji">🔍</div><h3>לא נמצאו תוצאות</h3></div>
</main>

<div class="lightbox" id="lightbox">
<button id="lightboxClose">&times;</button>
<div class="lightbox-content">
<div class="lightbox-image"><img id="lightboxImg" src="" alt="" /></div>
<div class="lightbox-info"><h3 id="lightboxName"></h3><div class="sku" id="lightboxSku"></div><div class="moi" id="lightboxMin"></div></div>
</div></div>

<button class="back-to-top" id="backToTop">↑</button>

<button class="order-fab" id="orderFab">🛒 <span>שלח הזמנה</span> <span class="fab-badge" id="fabBadge">0</span></button>

<div class="order-overlay" id="orderOverlay"></div>
<div class="order-panel" id="orderPanel">
<div class="order-handle"></div>
<div class="order-header"><h2>🛒 סיכום הזמנה</h2><button class="order-close" id="orderClose">&times;</button></div>
<div class="order-list" id="orderList"></div>
<div class="order-total" id="orderTotal"></div>
<div class="order-footer">
<input type="text" id="custName" placeholder="שם העסק / חנות" />
<input type="tel" id="custPhone" placeholder="טלפון" dir="ltr" style="text-align:right" />
<button class="wa-send-btn" id="waSendBtn">📲 שלח הזמנה בוואטסאפ</button>
<button class="order-clear" id="orderClear">🗑️ נקה הכל</button>
</div></div>

<footer class="footer">
<div class="footer-brand"><span class="y">Y</span> שיווק צעצועים</div>
<p>צעצועים איכותיים | מחירים תחרותיים | שירות מעולה</p>
</footer>

<script>
CART_JS_PLACEHOLDER
</script>
</body>
</html>'''

# Inject the JS
html = html.replace('CART_JS_PLACEHOLDER', cart_js)

# Write
out = r'C:\Users\DELL\y-toys-marketing\catalog.html'
with open(out, 'w', encoding='utf-8') as f:
    f.write(html)

print(f'Done! {len(products)} products, {len(cat_products)} categories')
print(f'Output: {out}')
