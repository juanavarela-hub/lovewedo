import json, random, string

def uid():
    return ''.join(random.choices(string.hexdigits[:16], k=8)).lower()

def section(elements, settings=None):
    s = {"layout": "full_width", "gap": "no",
         "padding": {"unit":"px","top":"0","right":"0","bottom":"0","left":"0","isLinked":False}}
    if settings:
        s.update(settings)
    return {"id": uid(), "elType": "section", "isInner": False, "settings": s, "elements": elements}

def column(size, elements, settings=None):
    s = {"_column_size": size,
         "padding": {"unit":"px","top":"0","right":"0","bottom":"0","left":"0","isLinked":False}}
    if settings:
        s.update(settings)
    return {"id": uid(), "elType": "column", "settings": s, "elements": elements}

def html_w(html):
    return {"id": uid(), "elType": "widget", "widgetType": "html",
            "settings": {"html": html}, "elements": []}

def heading_w(title, level="h2", color="#0A0A0A", size=64, weight="900",
              family="Archivo", align="left", extra=None):
    s = {
        "title": title, "header_size": level, "align": align,
        "title_color": color,
        "typography_typography": "custom",
        "typography_font_family": family,
        "typography_font_size": {"unit": "px", "size": size, "sizes": []},
        "typography_font_weight": weight,
        "typography_line_height": {"unit": "em", "size": 0.95, "sizes": []},
        "typography_letter_spacing": {"unit": "em", "size": -0.025, "sizes": []}
    }
    if extra:
        s.update(extra)
    return {"id": uid(), "elType": "widget", "widgetType": "heading",
            "settings": s, "elements": []}

def text_w(content, color="#0A0A0A", size=18, weight="500", family="Archivo"):
    return {"id": uid(), "elType": "widget", "widgetType": "text-editor",
            "settings": {
                "editor": content,
                "text_color": color,
                "typography_typography": "custom",
                "typography_font_family": family,
                "typography_font_size": {"unit": "px", "size": size, "sizes": []},
                "typography_font_weight": weight
            }, "elements": []}

def button_w(text, url="#", bg="#0A0A0A", color="#FFE600", size=14, weight="800"):
    return {"id": uid(), "elType": "widget", "widgetType": "button",
            "settings": {
                "text": text,
                "link": {"url": url, "is_external": False, "nofollow": False},
                "background_color": bg,
                "button_text_color": color,
                "border_radius": {"unit":"px","top":"999","right":"999","bottom":"999","left":"999","isLinked":True},
                "typography_typography": "custom",
                "typography_font_weight": weight,
                "typography_font_size": {"unit":"px","size": size,"sizes":[]},
                "padding": {"unit":"px","top":"14","right":"22","bottom":"14","left":"26","isLinked":False}
            }, "elements": []}

# ─── GLOBAL CSS ──────────────────────────────────────────────────────────────
global_css = html_w("""<style>
@import url('https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800;900&family=Archivo+Black&family=JetBrains+Mono:wght@400;500&display=swap');
:root{--lwd-pink:#E8358C;--lwd-yellow:#FFE600;--lwd-ink:#0A0A0A;--lwd-green:#4BE551;--lwd-cyan:#2EE6F0;--lwd-magenta:#FF2BD6;}
.elementor-page{background:#FFE600!important;}
*{box-sizing:border-box;}
a{color:inherit;text-decoration:none;}
@keyframes lwd-scroll{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@keyframes lwd-pulse{0%{box-shadow:0 0 0 0 rgba(232,53,140,.7)}100%{box-shadow:0 0 0 14px rgba(232,53,140,0)}}
@keyframes lwd-beat{0%,100%{transform:translateY(0.06em) scale(1)}20%{transform:translateY(0.06em) scale(1.15)}40%{transform:translateY(0.06em) scale(0.95)}}
</style>""")

sec_global = section([column(100, [global_css])],
    {"padding":{"unit":"px","top":"0","right":"0","bottom":"0","left":"0","isLinked":False},
     "height":"min-height","min_height":{"unit":"px","size":0}})

# ─── HEADER ──────────────────────────────────────────────────────────────────
header_html = html_w("""
<style>
.lwd-topbar{background:#E8358C;color:#fff;border-bottom:2px solid #0A0A0A;position:sticky;top:0;z-index:9999;}
.lwd-topbar-inner{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:32px;padding:14px 28px;max-width:100%;}
.lwd-brand{display:flex;align-items:center;gap:14px;text-decoration:none;color:#fff;}
.lwd-brand-mark{width:56px;height:56px;background:#fff;border-radius:12px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;place-items:center;color:#E8358C;font-family:"Archivo Black",sans-serif;font-size:18px;line-height:1;padding:6px;box-shadow:0 0 0 2px #0A0A0A;}
.lwd-brand-mark>span{display:grid;place-items:center;width:100%;height:100%;font-size:18px;font-weight:900;}
.lwd-diamond{width:22px;height:22px;background:#E8358C;transform:rotate(45deg);display:grid;place-items:center;border-radius:3px;}
.lwd-brand-name{font-family:"Archivo Black",sans-serif;letter-spacing:0.02em;line-height:1;}
.lwd-brand-name .r1{font-size:12px;letter-spacing:.18em;opacity:.9;font-family:"JetBrains Mono",monospace;}
.lwd-brand-name .r2{font-size:22px;margin-top:4px;}
.lwd-nav{justify-self:center;display:flex;align-items:center;gap:4px;background:rgba(0,0,0,.18);padding:6px;border-radius:999px;border:1.5px solid rgba(255,255,255,.25);}
.lwd-nav a{padding:10px 18px;border-radius:999px;font-weight:600;font-size:14px;color:#fff;font-family:"Archivo",sans-serif;}
.lwd-nav a:hover{background:rgba(255,255,255,.18);}
.lwd-nav a.active{background:#fff;color:#E8358C;}
.lwd-cta{display:inline-flex;align-items:center;gap:12px;padding:14px 22px 14px 26px;background:#0A0A0A;color:#FFE600;border-radius:999px;font-weight:800;font-size:14px;font-family:"Archivo",sans-serif;border:2px solid #0A0A0A;}
.lwd-cta:hover{background:#FFE600;color:#0A0A0A;}
.lwd-cta-arrow{width:28px;height:28px;background:#FFE600;color:#0A0A0A;border-radius:50%;display:grid;place-items:center;}
</style>
<header class="lwd-topbar">
  <div class="lwd-topbar-inner">
    <a href="#" class="lwd-brand">
      <span class="lwd-brand-mark">
        <span>L</span><span><span class="lwd-diamond" style="display:grid;place-items:center;"><svg width="12" height="11" viewBox="0 0 24 22" fill="none"><path d="M12 21S2 14.5 2 7.8C2 4.6 4.5 2 7.7 2c1.9 0 3.5 1 4.3 2.4C12.8 3 14.4 2 16.3 2 19.5 2 22 4.6 22 7.8 22 14.5 12 21 12 21Z" fill="#fff" transform="rotate(-45,12,11)"/></svg></span></span>
        <span>W</span><span>D</span>
      </span>
      <span class="lwd-brand-name">
        <span class="r1">EST. 2018 · VLC</span>
        <span class="r2">LOVE WE DO</span>
      </span>
    </a>
    <nav class="lwd-nav">
      <a href="#manifiesto" class="active">Manifiesto</a>
      <a href="#servicios">Servicios</a>
      <a href="#portafolio">Portafolio</a>
    </nav>
    <a href="#contacto" class="lwd-cta">
      Hablemos de tu proyecto
      <span class="lwd-cta-arrow">
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none"><path d="M5 19L19 5M19 5H8M19 5V16" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </span>
    </a>
  </div>
</header>
""")

sec_header = section([column(100, [header_html])],
    {"background_background":"classic","background_color":"#E8358C",
     "padding":{"unit":"px","top":"0","right":"0","bottom":"0","left":"0","isLinked":False}})

# ─── MARQUEE BAR ─────────────────────────────────────────────────────────────
marquee_html = html_w("""
<style>
.lwd-marquee{background:#0A0A0A;color:#FFE600;border-bottom:2px solid #0A0A0A;overflow:hidden;font-family:"Archivo Black",sans-serif;font-size:14px;letter-spacing:.06em;text-transform:uppercase;}
.lwd-marquee-track{display:inline-flex;gap:36px;padding:10px 0;white-space:nowrap;animation:lwd-scroll 38s linear infinite;}
.lwd-marquee .item{display:inline-flex;align-items:center;gap:36px;}
.lwd-marquee .sep{color:#E8358C;}
</style>
<div class="lwd-marquee">
  <div class="lwd-marquee-track">
    <span class="item"><span>Concepto</span><span class="sep">✦</span><span>Estrategia</span><span class="sep">✦</span><span>Narrativa Cultural</span><span class="sep">✦</span><span>Brand Experience</span><span class="sep">✦</span><span>Employer Branding</span><span class="sep">✦</span><span>Activaciones</span><span class="sep">✦</span></span>
    <span class="item"><span>Concepto</span><span class="sep">✦</span><span>Estrategia</span><span class="sep">✦</span><span>Narrativa Cultural</span><span class="sep">✦</span><span>Brand Experience</span><span class="sep">✦</span><span>Employer Branding</span><span class="sep">✦</span><span>Activaciones</span><span class="sep">✦</span></span>
  </div>
</div>
""")

sec_marquee = section([column(100, [marquee_html])],
    {"background_background":"classic","background_color":"#0A0A0A",
     "padding":{"unit":"px","top":"0","right":"0","bottom":"0","left":"0","isLinked":False},
     "custom_css":"border-bottom:2px solid #0A0A0A;"})

# ─── HERO ─────────────────────────────────────────────────────────────────────
hero_html = html_w("""
<style>
.lwd-hero{padding:120px 64px 140px;border-bottom:2px solid #0A0A0A;position:relative;background:#FFE600;}
.lwd-hero .kicker{display:inline-flex;align-items:center;gap:14px;font-family:"JetBrains Mono",monospace;font-size:13px;letter-spacing:.04em;background:#0A0A0A;color:#FFE600;padding:10px 18px;border-radius:999px;margin-bottom:56px;}
.lwd-hero .pulse{width:8px;height:8px;border-radius:50%;background:#E8358C;animation:lwd-pulse 1.6s ease-out infinite;}
.lwd-hero h1{font-family:"Archivo",sans-serif;font-weight:900;letter-spacing:-0.025em;line-height:0.95;font-size:clamp(56px,7.2vw,132px);max-width:1500px;color:#0A0A0A;}
.lwd-hero h1 em{font-style:normal;color:#E8358C;}
.lwd-hero h1 .pink-underline{position:relative;display:inline-block;}
.lwd-hero h1 .pink-underline::after{content:"";position:absolute;left:-2%;right:-2%;bottom:6%;height:14%;background:#E8358C;z-index:-1;transform:skew(-6deg,-1deg);}
</style>
<section class="lwd-hero" id="hero">
  <div class="kicker"><span class="pulse"></span>Estudio creativo · Brand Experience desde Valencia</div>
  <h1>
    Creemos en el <em>branding</em>,<br>
    la <span class="pink-underline">emoción</span> y lo físico.<br>
    Creamos experiencias<br>
    de marca.
  </h1>
</section>
""")

sec_hero = section([column(100, [hero_html])],
    {"background_background":"classic","background_color":"#FFE600",
     "padding":{"unit":"px","top":"0","right":"0","bottom":"0","left":"0","isLinked":False}})

# ─── MANIFIESTO ──────────────────────────────────────────────────────────────
manifiesto_html = html_w("""
<style>
.lwd-mani{padding:100px 64px 140px;border-bottom:2px solid #0A0A0A;display:grid;grid-template-columns:1fr 2fr;gap:80px;background:#FFE600;}
.lwd-mani .label{font-family:"Archivo Black",sans-serif;font-size:14px;letter-spacing:.18em;}
.lwd-mani .label .num{display:inline-block;background:#0A0A0A;color:#FFE600;padding:4px 10px;border-radius:6px;margin-right:12px;font-family:"JetBrains Mono",monospace;}
.lwd-mani h2{font-family:"Archivo",sans-serif;font-weight:900;font-size:clamp(40px,4vw,64px);line-height:1;letter-spacing:-0.025em;margin:28px 0 36px;color:#0A0A0A;}
.lwd-mani .tagline{font-size:22px;line-height:1.3;max-width:460px;font-weight:500;border-top:2px solid #0A0A0A;padding-top:24px;font-family:"Archivo",sans-serif;}
.lwd-mani .lines{font-size:clamp(28px,2.6vw,46px);line-height:1.25;font-weight:800;letter-spacing:-0.01em;font-family:"Archivo",sans-serif;}
.lwd-mani .lines p{margin-bottom:6px;display:flex;flex-wrap:wrap;align-items:baseline;gap:.3em;}
.lwd-mani .lines .strike{position:relative;display:inline-block;}
.lwd-mani .lines .strike::after{content:"";position:absolute;left:-4%;right:-4%;top:48%;height:5px;background:#E8358C;transform:rotate(-3deg);}
.lwd-mani .arrow-row{margin-top:36px;font-family:"JetBrains Mono",monospace;font-size:14px;letter-spacing:.05em;font-weight:500;display:inline-flex;align-items:center;gap:12px;background:#0A0A0A;color:#FFE600;padding:12px 20px;border-radius:999px;}
@media(max-width:720px){.lwd-mani{grid-template-columns:1fr;gap:30px;padding:60px 32px;}}
</style>
<section class="lwd-mani" id="manifiesto">
  <div>
    <div class="label"><span class="num">01</span>MANIFIESTO</div>
    <h2>Ya está todo dicho<br>… o no.</h2>
    <p class="tagline">Entendemos el marketing experiencial y el employer branding como un mismo idioma: el de las marcas que se atreven a sentir.</p>
  </div>
  <div class="lines">
    <p><span>De</span> <span class="strike">consumidor</span> <span>a protagonista.</span></p>
    <p><span>De la</span> <span class="strike">idea</span> <span>a la conexión real.</span></p>
    <p><span>De</span> <span class="strike">impactar</span> <span>a implicar.</span></p>
    <p><span>De lo</span> <span class="strike">racional</span> <span>a lo emocional.</span></p>
    <p><span>De lo</span> <span class="strike">digital</span> <span>a lo real.</span></p>
    <p><span>Del</span> <span class="strike">like</span> <span>al Wow.</span></p>
    <p><span>De los</span> <span class="strike">Ads</span> <span>genéricos al Ad Hoc.</span></p>
    <p><span>De</span> <span class="strike">clientes</span> <span>a partners.</span></p>
    <span class="arrow-row">→ Léelo entero (15 min)</span>
  </div>
</section>
""")

sec_manifiesto = section([column(100, [manifiesto_html])],
    {"background_background":"classic","background_color":"#FFE600",
     "padding":{"unit":"px","top":"0","right":"0","bottom":"0","left":"0","isLinked":False}})

# ─── SERVICES ────────────────────────────────────────────────────────────────
services_html = html_w("""
<style>
.lwd-svc{padding:120px 64px 140px;border-bottom:2px solid #0A0A0A;background:#FFE600;}
.lwd-svc-head{display:grid;grid-template-columns:2fr 1fr;align-items:end;gap:40px;margin-bottom:64px;}
.lwd-svc-head h2{font-family:"Archivo",sans-serif;font-weight:900;font-size:clamp(56px,6.6vw,120px);line-height:0.95;letter-spacing:-0.025em;color:#0A0A0A;}
.lwd-svc-head .sub{font-size:18px;max-width:360px;line-height:1.35;border-left:3px solid #0A0A0A;padding-left:18px;font-family:"Archivo",sans-serif;}
.lwd-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;}
.lwd-card{aspect-ratio:3/4.2;padding:36px 32px 32px;border:2px solid #0A0A0A;position:relative;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;transition:transform .25s ease;}
.lwd-card:hover{transform:translateY(-6px);}
.lwd-card.green{background:#4BE551;}
.lwd-card.cyan{background:#2EE6F0;}
.lwd-card.magenta{background:#FF2BD6;}
.lwd-card .num{font-family:"JetBrains Mono",monospace;font-size:13px;letter-spacing:.08em;}
.lwd-card .title{font-family:"Archivo Black",sans-serif;font-size:clamp(48px,5vw,92px);line-height:.92;letter-spacing:-0.02em;margin-top:18px;}
.lwd-card .sub{font-size:clamp(20px,1.6vw,28px);font-weight:800;line-height:1.15;margin-top:18px;font-family:"Archivo",sans-serif;}
.lwd-card .meta{font-family:"JetBrains Mono",monospace;font-size:12px;letter-spacing:.05em;display:flex;justify-content:space-between;border-top:1.5px solid rgba(0,0,0,.4);padding-top:14px;margin-bottom:18px;}
.lwd-card .btn{align-self:flex-start;display:inline-flex;align-items:center;gap:12px;background:#0A0A0A;color:#fff;padding:14px 20px 14px 24px;border-radius:999px;font-weight:700;font-size:14px;font-family:"Archivo",sans-serif;text-decoration:none;}
.lwd-card .btn-arrow{width:22px;height:22px;border-radius:50%;background:#fff;color:#0A0A0A;display:grid;place-items:center;}
.lwd-card .glyph{position:absolute;right:-10px;top:-10px;width:100px;height:100px;border:2px solid #0A0A0A;background:#0A0A0A;color:#fff;border-radius:50%;display:grid;place-items:center;font-family:"Archivo Black",sans-serif;font-size:18px;transform:rotate(12deg);}
@media(max-width:720px){.lwd-svc{padding:60px 32px;}.lwd-svc-head{grid-template-columns:1fr;gap:20px;}.lwd-cards{grid-template-columns:1fr;gap:16px;}}
</style>
<section class="lwd-svc" id="servicios">
  <div class="lwd-svc-head">
    <h2>Lo que amamos<br>hacer en Love We Do.</h2>
    <p class="sub">Y honestamente, lo que mejor se nos da. Tres unidades, una sola obsesión: <strong>que tu marca se sienta</strong>.</p>
  </div>
  <div class="lwd-cards">
    <article class="lwd-card green">
      <div>
        <div class="num">SERVICIO / 01</div>
        <div class="title">BRAND<br>FEST</div>
        <p class="sub">Tu marca es<br>cabeza de cartel.</p>
      </div>
      <div>
        <div class="meta"><span>FESTIVALES</span><span>EVENTOS</span></div>
        <a href="#contacto" class="btn">Quiero mi festival <span class="btn-arrow"><svg width="12" height="12" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></span></a>
      </div>
      <span class="glyph">FEST</span>
    </article>
    <article class="lwd-card cyan">
      <div>
        <div class="num">SERVICIO / 02</div>
        <div class="title">THE<br>UNBO<br>XING<br>LAB</div>
        <p class="sub">Marketing<br>que se toca.</p>
      </div>
      <div>
        <div class="meta"><span>UNBOXING</span><span>PACKAGING</span></div>
        <a href="#contacto" class="btn">Quiero mi Unboxing <span class="btn-arrow"><svg width="12" height="12" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></span></a>
      </div>
      <span class="glyph">LAB</span>
    </article>
    <article class="lwd-card magenta">
      <div>
        <div class="num">SERVICIO / 03</div>
        <div class="title">ADVE<br>RTAIN<br>MENT</div>
        <p class="sub">Experiencias<br>que generan<br>impacto.</p>
      </div>
      <div>
        <div class="meta"><span>ACTIVACIÓN</span><span>STREET</span></div>
        <a href="#contacto" class="btn">Quiero mi Activación <span class="btn-arrow"><svg width="12" height="12" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></span></a>
      </div>
      <span class="glyph">ADV</span>
    </article>
  </div>
</section>
""")

sec_services = section([column(100, [services_html])],
    {"background_background":"classic","background_color":"#FFE600",
     "padding":{"unit":"px","top":"0","right":"0","bottom":"0","left":"0","isLinked":False}})

# ─── BRANDS ──────────────────────────────────────────────────────────────────
brands_html = html_w("""
<style>
.lwd-brands{padding:120px 64px 140px;border-bottom:2px solid #0A0A0A;background:#FFE600;}
.lwd-brands-head{display:flex;align-items:flex-end;justify-content:space-between;gap:40px;margin-bottom:80px;flex-wrap:wrap;}
.lwd-brands-head h2{font-family:"Archivo",sans-serif;font-weight:900;font-size:clamp(56px,6.4vw,120px);line-height:0.95;letter-spacing:-0.025em;color:#0A0A0A;}
.lwd-brands-head .heart{color:#E8358C;display:inline-block;animation:lwd-beat 1.4s ease-in-out infinite;}
.lwd-brands-head .sub{font-size:18px;max-width:360px;line-height:1.35;text-align:right;border-right:3px solid #0A0A0A;padding-right:18px;font-family:"Archivo",sans-serif;}
.lwd-logo-grid{display:grid;grid-template-columns:repeat(4,1fr);border:2px solid #0A0A0A;}
.lwd-logo-cell{aspect-ratio:16/9;border-right:2px solid #0A0A0A;border-bottom:2px solid #0A0A0A;display:grid;place-items:center;font-family:"Archivo Black",sans-serif;font-size:22px;letter-spacing:.02em;color:#0A0A0A;background:#FFE600;transition:background .2s ease,color .2s ease;position:relative;}
.lwd-logo-cell:nth-child(4n){border-right:none;}
.lwd-logo-grid>.lwd-logo-cell:nth-last-child(-n+4){border-bottom:none;}
.lwd-logo-cell:hover{background:#0A0A0A;color:#FFE600;}
.lwd-logo-cell .tag{position:absolute;top:10px;left:12px;font-family:"JetBrains Mono",monospace;font-size:10px;font-weight:500;letter-spacing:.06em;opacity:.5;}
@media(max-width:720px){.lwd-brands{padding:60px 32px;}.lwd-logo-grid{grid-template-columns:repeat(2,1fr);}.lwd-brands-head{flex-direction:column;}.lwd-brands-head .sub{text-align:left;border-right:none;border-left:3px solid #0A0A0A;padding-left:18px;padding-right:0;}}
</style>
<section class="lwd-brands" id="portafolio">
  <div class="lwd-brands-head">
    <h2>Falling in <span class="heart">♥</span><br>love with...</h2>
    <p class="sub">Marcas de las que seguimos enamorados desde que trabajamos juntos. <strong>Y vamos a por más.</strong></p>
  </div>
  <div class="lwd-logo-grid">
    <div class="lwd-logo-cell"><span class="tag">01</span>UNIVERSAL</div>
    <div class="lwd-logo-cell"><span class="tag">02</span>COMUNITAT VLC</div>
    <div class="lwd-logo-cell"><span class="tag">03</span>TOYS"R"US</div>
    <div class="lwd-logo-cell"><span class="tag">04</span>TELECINCO</div>
    <div class="lwd-logo-cell"><span class="tag">05</span>TANTANFAN</div>
    <div class="lwd-logo-cell"><span class="tag">06</span>NEBULOSSA</div>
    <div class="lwd-logo-cell"><span class="tag">07</span>CINEMA T5</div>
    <div class="lwd-logo-cell"><span class="tag">08</span>CUATRO</div>
    <div class="lwd-logo-cell"><span class="tag">09</span>CABAÑERO</div>
    <div class="lwd-logo-cell"><span class="tag">10</span>WAYNABOX</div>
    <div class="lwd-logo-cell"><span class="tag">11</span>TUAWA</div>
    <div class="lwd-logo-cell"><span class="tag">12</span>MA KHIN CAFÉ</div>
  </div>
</section>
""")

sec_brands = section([column(100, [brands_html])],
    {"background_background":"classic","background_color":"#FFE600",
     "padding":{"unit":"px","top":"0","right":"0","bottom":"0","left":"0","isLinked":False}})

# ─── CONTACT ─────────────────────────────────────────────────────────────────
contact_html = html_w("""
<style>
.lwd-contact{padding:120px 64px 140px;border-bottom:2px solid #0A0A0A;background:#FFE600;}
.lwd-contact-head{display:grid;grid-template-columns:2fr 1fr;gap:60px;align-items:end;margin-bottom:70px;}
.lwd-contact-head h2{font-family:"Archivo",sans-serif;font-weight:900;font-size:clamp(56px,6.6vw,120px);line-height:0.95;letter-spacing:-0.025em;color:#0A0A0A;}
.lwd-contact-head .sub{font-size:18px;line-height:1.35;border-left:3px solid #0A0A0A;padding-left:18px;font-family:"Archivo",sans-serif;}
.lwd-form-grid{display:grid;grid-template-columns:repeat(12,1fr);gap:24px 28px;}
.lwd-field{grid-column:span 6;display:flex;flex-direction:column;gap:8px;}
.lwd-field label{font-family:"JetBrains Mono",monospace;font-size:12px;letter-spacing:.06em;font-weight:500;}
.lwd-field input{background:transparent;border:none;border-bottom:2px solid #0A0A0A;padding:16px 4px;font-family:"Archivo",sans-serif;font-weight:600;font-size:18px;color:#0A0A0A;outline:none;transition:border-color .2s ease;width:100%;}
.lwd-field input::placeholder{color:rgba(0,0,0,.35);font-weight:400;}
.lwd-field input:focus{border-bottom-color:#E8358C;}
.lwd-options-row{grid-column:span 12;display:grid;grid-template-columns:repeat(3,1fr);gap:48px;margin-top:40px;}
.lwd-options-group h3{font-family:"Archivo Black",sans-serif;font-size:14px;letter-spacing:.16em;margin-bottom:18px;display:flex;align-items:center;gap:10px;}
.lwd-options-group h3 .num{background:#0A0A0A;color:#FFE600;padding:3px 8px;border-radius:5px;font-size:11px;font-family:"JetBrains Mono",monospace;}
.lwd-chip{display:inline-block;border:2px solid #0A0A0A;padding:10px 16px;border-radius:999px;margin:0 6px 8px 0;font-size:14px;font-weight:600;cursor:pointer;background:transparent;transition:background .15s ease,color .15s ease;font-family:"Archivo",sans-serif;}
.lwd-chip:hover{background:rgba(0,0,0,.06);}
.lwd-chip.is-on{background:#0A0A0A;color:#FFE600;}
.lwd-submit-row{grid-column:span 12;display:flex;align-items:center;justify-content:space-between;border-top:2px solid #0A0A0A;padding-top:28px;margin-top:30px;flex-wrap:wrap;gap:20px;}
.lwd-submit-row .note{font-family:"JetBrains Mono",monospace;font-size:13px;max-width:380px;line-height:1.4;}
.lwd-submit-btn{display:inline-flex;align-items:center;gap:14px;background:#0A0A0A;color:#FFE600;padding:22px 32px 22px 38px;border-radius:999px;font-family:"Archivo Black",sans-serif;font-size:18px;letter-spacing:.02em;border:none;cursor:pointer;transition:background .15s ease,color .15s ease;}
.lwd-submit-btn:hover{background:#E8358C;color:#fff;}
.lwd-submit-btn .arrow{width:36px;height:36px;border-radius:50%;background:#FFE600;color:#0A0A0A;display:grid;place-items:center;}
@media(max-width:720px){.lwd-contact{padding:60px 32px;}.lwd-contact-head{grid-template-columns:1fr;gap:20px;}.lwd-field{grid-column:span 12;}.lwd-options-row{grid-template-columns:1fr;gap:28px;}}
</style>
<section class="lwd-contact" id="contacto">
  <div class="lwd-contact-head">
    <h2>Hablemos de<br>tu proyecto.</h2>
    <p class="sub">Toda gran experiencia empieza con un buen briefing. <strong>Cuéntanos más</strong> y te respondemos en menos de 48 horas.</p>
  </div>
  <form class="lwd-form-grid" onsubmit="event.preventDefault();alert('¡Gracias! Te contactamos en menos de 48 horas.');">
    <div class="lwd-field">
      <label>01 / Nombre y apellidos</label>
      <input type="text" placeholder="¿Cómo te llamas?" />
    </div>
    <div class="lwd-field">
      <label>02 / Empresa &amp; Cargo</label>
      <input type="text" placeholder="Dónde haces magia" />
    </div>
    <div class="lwd-field">
      <label>03 / Email</label>
      <input type="email" placeholder="tu@email.com" />
    </div>
    <div class="lwd-field">
      <label>04 / Teléfono</label>
      <input type="tel" placeholder="+34" />
    </div>
    <div class="lwd-options-row">
      <div class="lwd-options-group">
        <h3><span class="num">05</span>TE INTERESA</h3>
        <button type="button" class="lwd-chip">Evento corporativo</button>
        <button type="button" class="lwd-chip is-on">Festival de música</button>
        <button type="button" class="lwd-chip">Activación experiencial</button>
        <button type="button" class="lwd-chip">Street marketing</button>
        <button type="button" class="lwd-chip">Lanzamiento · Unboxing</button>
        <button type="button" class="lwd-chip">Experiencia inmersiva VR</button>
        <button type="button" class="lwd-chip">Storytelling creativo</button>
      </div>
      <div class="lwd-options-group">
        <h3><span class="num">06</span>TU PRESUPUESTO</h3>
        <button type="button" class="lwd-chip">&lt; 10.000 €</button>
        <button type="button" class="lwd-chip">10–15K €</button>
        <button type="button" class="lwd-chip is-on">15–30K €</button>
        <button type="button" class="lwd-chip">30–45K €</button>
        <button type="button" class="lwd-chip">&gt; 45.000 €</button>
      </div>
      <div class="lwd-options-group">
        <h3><span class="num">07</span>TUS OBJETIVOS</h3>
        <button type="button" class="lwd-chip is-on">Visibilidad</button>
        <button type="button" class="lwd-chip">Captación de talento</button>
        <button type="button" class="lwd-chip">Publicity · PR</button>
        <button type="button" class="lwd-chip">Employer Branding</button>
        <button type="button" class="lwd-chip">Engagement interno</button>
        <button type="button" class="lwd-chip">Cultura corporativa</button>
      </div>
    </div>
    <div class="lwd-submit-row">
      <p class="note">→ Al enviar aceptas nuestra política de privacidad.<br>No spameamos. Solo cosas bonitas, lo prometemos.</p>
      <button type="submit" class="lwd-submit-btn">
        Enviar consulta
        <span class="arrow"><svg width="16" height="16" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      </button>
    </div>
  </form>
  <script>
  document.querySelectorAll('.lwd-chip').forEach(c=>{c.addEventListener('click',()=>c.classList.toggle('is-on'));});
  </script>
</section>
""")

sec_contact = section([column(100, [contact_html])],
    {"background_background":"classic","background_color":"#FFE600",
     "padding":{"unit":"px","top":"0","right":"0","bottom":"0","left":"0","isLinked":False}})

# ─── FOOTER ──────────────────────────────────────────────────────────────────
footer_html = html_w("""
<style>
.lwd-footer{background:#0A0A0A;color:#fff;padding:100px 64px 40px;}
.lwd-footer-top{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:60px;margin-bottom:80px;}
.lwd-footer h3{font-family:"Archivo Black",sans-serif;font-size:clamp(40px,4vw,64px);line-height:.95;margin-bottom:28px;}
.lwd-footer h3 .pink{color:#E8358C;}
.lwd-contact-list{display:flex;flex-direction:column;gap:10px;font-size:16px;font-weight:500;font-family:"Archivo",sans-serif;}
.lwd-contact-list .item{display:flex;align-items:center;gap:12px;padding:6px 0;border-bottom:1px solid rgba(255,255,255,.12);}
.lwd-contact-list .item:last-child{border-bottom:none;}
.lwd-col-title{font-family:"JetBrains Mono",monospace;font-size:12px;letter-spacing:.1em;color:rgba(255,255,255,.5);margin-bottom:16px;}
.lwd-footer .col ul{list-style:none;display:flex;flex-direction:column;gap:10px;font-weight:600;font-size:16px;padding:0;font-family:"Archivo",sans-serif;}
.lwd-footer .col ul a{display:inline-flex;align-items:center;gap:8px;color:#fff;text-decoration:none;transition:color .15s ease;}
.lwd-footer .col ul a:hover{color:#E8358C;}
.lwd-footer .col ul a .dot{width:5px;height:5px;background:#E8358C;border-radius:50%;display:inline-block;}
.lwd-footer-bottom{border-top:1px solid rgba(255,255,255,.15);padding-top:24px;display:flex;justify-content:space-between;align-items:center;font-family:"JetBrains Mono",monospace;font-size:12px;color:rgba(255,255,255,.5);flex-wrap:wrap;gap:16px;}
.lwd-socials{display:flex;gap:10px;}
.lwd-socials a{width:36px;height:36px;border-radius:50%;border:1px solid rgba(255,255,255,.25);display:grid;place-items:center;color:#fff;text-decoration:none;transition:background .15s ease,color .15s ease;}
.lwd-socials a:hover{background:#E8358C;border-color:#E8358C;color:#fff;}
.lwd-big-mark{margin-top:60px;font-family:"Archivo Black",sans-serif;font-size:clamp(120px,22vw,380px);line-height:.85;letter-spacing:-0.04em;color:#E8358C;text-align:center;border-top:1px solid rgba(255,255,255,.15);padding-top:40px;overflow:hidden;white-space:nowrap;}
@media(max-width:720px){.lwd-footer{padding:60px 32px 32px;}.lwd-footer-top{grid-template-columns:1fr;gap:28px;}}
</style>
<footer class="lwd-footer">
  <div class="lwd-footer-top">
    <div>
      <h3>Contacta<br>con <span class="pink">nosotros.</span></h3>
      <div class="lwd-contact-list">
        <span class="item">✉&nbsp; hola@lovewedo.es</span>
        <span class="item">☎&nbsp; (+34) 639 058 283</span>
        <span class="item">⌖&nbsp; C/ Carlos Cervera, 19 · 46006 Valencia</span>
      </div>
    </div>
    <div class="col">
      <div class="lwd-col-title">SERVICIOS</div>
      <ul>
        <li><a href="#"><span class="dot"></span>Brand Fest</a></li>
        <li><a href="#"><span class="dot"></span>The Unboxing Lab</a></li>
        <li><a href="#"><span class="dot"></span>Advertainment</a></li>
        <li><a href="#"><span class="dot"></span>Brands</a></li>
      </ul>
    </div>
    <div class="col">
      <div class="lwd-col-title">ESTUDIO</div>
      <ul>
        <li><a href="#"><span class="dot"></span>Manifiesto</a></li>
        <li><a href="#"><span class="dot"></span>Equipo</a></li>
        <li><a href="#"><span class="dot"></span>Diario</a></li>
        <li><a href="#"><span class="dot"></span>Prensa</a></li>
      </ul>
    </div>
    <div class="col">
      <div class="lwd-col-title">LEGAL</div>
      <ul>
        <li><a href="#"><span class="dot"></span>Aviso legal</a></li>
        <li><a href="#"><span class="dot"></span>Privacidad</a></li>
        <li><a href="#"><span class="dot"></span>Cookies</a></li>
      </ul>
    </div>
  </div>
  <div class="lwd-footer-bottom">
    <span>© 2026 LOVE WE DO · Hecho con ♥ desde Valencia</span>
    <div class="lwd-socials">
      <a href="#" aria-label="Instagram"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="0.8" fill="currentColor"/></svg></a>
      <a href="#" aria-label="LinkedIn"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5.001 2.5 2.5 0 0 1 0-5ZM3 9h4v12H3V9Zm6 0h3.8v1.7h.05c.53-1 1.83-2.06 3.77-2.06 4.03 0 4.78 2.65 4.78 6.1V21h-4v-5.4c0-1.29-.02-2.95-1.8-2.95-1.8 0-2.08 1.4-2.08 2.86V21H9V9Z"/></svg></a>
      <a href="#" aria-label="Behance"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M7.8 11c1 0 1.5-.5 1.5-1.4 0-.9-.5-1.4-1.5-1.4H4.5V11h3.3Zm.2 5.4c1.1 0 1.7-.5 1.7-1.6 0-1.1-.6-1.6-1.7-1.6H4.5v3.2H8Zm-6-10.4h6c2.6 0 4 1.2 4 3.2 0 1.1-.5 2-1.4 2.5 1.3.5 2 1.5 2 3 0 2.3-1.5 3.7-4.2 3.7H2V6Zm14.5 6.5h4.4c-.2-1.1-1-1.8-2.1-1.8-1.2 0-2 .7-2.3 1.8Zm6.6 1.6h-6.6c.2 1.3 1.1 2 2.5 2 1 0 1.7-.4 2-1h2c-.5 1.8-2 2.9-4 2.9-2.6 0-4.5-1.7-4.5-4.4 0-2.6 1.8-4.5 4.4-4.5 2.7 0 4.4 1.9 4.4 4.6 0 .1 0 .3-.2.4Zm-7.4-8h5.5v1.4h-5.5V6Z"/></svg></a>
    </div>
  </div>
  <div class="lwd-big-mark">LOVE WE DO</div>
</footer>
""")

sec_footer = section([column(100, [footer_html])],
    {"background_background":"classic","background_color":"#0A0A0A",
     "padding":{"unit":"px","top":"0","right":"0","bottom":"0","left":"0","isLinked":False}})

# ─── ASSEMBLE ────────────────────────────────────────────────────────────────
template = {
    "version": "0.4",
    "title": "Love We Do — Home",
    "type": "page",
    "content": [
        sec_global,
        sec_header,
        sec_marquee,
        sec_hero,
        sec_manifiesto,
        sec_services,
        sec_brands,
        sec_contact,
        sec_footer
    ],
    "page_settings": {
        "background_background": "classic",
        "background_color": "#FFE600",
        "custom_css": "body{background:#FFE600!important;}"
    }
}

output = json.dumps(template, ensure_ascii=False, indent=2)
with open("/home/user/lovewedo/lovewedo-elementor.json", "w", encoding="utf-8") as f:
    f.write(output)

print(f"Generated: {len(output):,} bytes")
print("Sections:", len(template["content"]))
