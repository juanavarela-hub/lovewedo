import json, random

PINK="#E8358C"; YELLOW="#FFE600"; INK="#0A0A0A"
GREEN="#4BE551"; CYAN="#2EE6F0"; MAGENTA="#FF2BD6"; WHITE="#FFFFFF"

def uid():
    return ''.join(random.choices('abcdef0123456789', k=8))

def px(top, right=None, bottom=None, left=None):
    if right is None: right=top
    if bottom is None: bottom=top
    if left is None: left=right
    return {"unit":"px","top":str(top),"right":str(right),"bottom":str(bottom),"left":str(left),"isLinked":False}

def sec(cols, bg=None, pad=None, border_bottom=False, is_inner=False, extra=None):
    s={"layout":"full_width","gap":"no","padding":pad or px(0)}
    if bg: s.update({"background_background":"classic","background_color":bg})
    if border_bottom: s.update({"border_border":"solid","border_width":px(0,0,2,0),"border_color":INK})
    if extra: s.update(extra)
    return {"id":uid(),"elType":"section","isInner":is_inner,"settings":s,"elements":cols}

def col(size, widgets, bg=None, pad=None, css=None, extra=None):
    s={"_column_size":size,"padding":pad or px(0)}
    if bg: s.update({"background_background":"classic","background_color":bg})
    if css: s["custom_css"]=css
    if extra: s.update(extra)
    return {"id":uid(),"elType":"column","settings":s,"elements":widgets}

def w(wtype, settings):
    return {"id":uid(),"elType":"widget","widgetType":wtype,"settings":settings,"elements":[]}

def html(h): return w("html",{"html":h})

def heading(title, level="h2", color=INK, size=64, weight="900", family="Archivo",
            align="left", ls=-0.025, lh=0.95, css=None, pad=None):
    s={"title":title,"header_size":level,"align":align,"title_color":color,
       "typography_typography":"custom","typography_font_family":family,
       "typography_font_size":{"unit":"px","size":size,"sizes":[]},
       "typography_font_weight":weight,
       "typography_line_height":{"unit":"em","size":lh,"sizes":[]},
       "typography_letter_spacing":{"unit":"em","size":ls,"sizes":[]}}
    if pad: s["_padding"]=pad
    if css: s["custom_css"]=css
    return w("heading",s)

def text(content, color=INK, size=18, weight="500", family="Archivo", lh=1.4, css=None, pad=None):
    s={"editor":content,"text_color":color,
       "typography_typography":"custom","typography_font_family":family,
       "typography_font_size":{"unit":"px","size":size,"sizes":[]},
       "typography_font_weight":weight,
       "typography_line_height":{"unit":"em","size":lh,"sizes":[]}}
    if pad: s["_padding"]=pad
    if css: s["custom_css"]=css
    return w("text-editor",s)

def btn(label, url="#", bg=INK, color=YELLOW, size=14, weight="800", family="Archivo",
        align="left", css=None):
    s={"text":label,"link":{"url":url,"is_external":False,"nofollow":False},
       "align":align,"background_color":bg,"button_text_color":color,
       "border_radius":{"unit":"px","top":"999","right":"999","bottom":"999","left":"999","isLinked":True},
       "typography_typography":"custom","typography_font_weight":weight,
       "typography_font_family":family,
       "typography_font_size":{"unit":"px","size":size,"sizes":[]},
       "text_padding":{"unit":"px","top":"14","right":"22","bottom":"14","left":"26","isLinked":False}}
    if css: s["custom_css"]=css
    return w("button",s)

def divider(color=INK, gap=0):
    return w("divider",{"color":{"color":color},"weight":{"unit":"px","size":2,"sizes":[]},"gap":{"unit":"px","size":gap,"sizes":[]}})

def spacer(h=24):
    return w("spacer",{"space":{"unit":"px","size":h,"sizes":[]}})

# ══════════════════════════════════════════════════════════════
# S0 — GLOBAL CSS
# ══════════════════════════════════════════════════════════════
s0 = sec([col(100,[html("""<style>
@import url('https://fonts.googleapis.com/css2?family=Archivo:ital,wght@0,400;0,500;0,600;0,700;0,800;0,900&family=Archivo+Black&family=JetBrains+Mono:wght@400;500&display=swap');
:root{--lwd-pink:#E8358C;--lwd-yellow:#FFE600;--lwd-ink:#0A0A0A;--lwd-green:#4BE551;--lwd-cyan:#2EE6F0;--lwd-magenta:#FF2BD6;}
@keyframes lwd-scroll{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@keyframes lwd-pulse{0%{box-shadow:0 0 0 0 rgba(232,53,140,.7)}100%{box-shadow:0 0 0 14px rgba(232,53,140,0)}}
@keyframes lwd-beat{0%,100%{transform:translateY(.06em) scale(1)}20%{transform:translateY(.06em) scale(1.15)}40%{transform:translateY(.06em) scale(.95)}}
</style>""")])],
extra={"height":"min-height","min_height":{"unit":"px","size":1}})

# ══════════════════════════════════════════════════════════════
# S1 — HEADER  (sticky nav — HTML widget, demasiado complejo para nativo)
# ══════════════════════════════════════════════════════════════
s1 = sec([col(100,[html("""
<style>
.lwd-hdr{background:#E8358C;color:#fff;border-bottom:2px solid #0A0A0A;position:sticky;top:0;z-index:9999;width:100%;}
.lwd-hi{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:32px;padding:14px 28px;}
.lwd-brand{display:flex;align-items:center;gap:14px;color:#fff;text-decoration:none;}
.lwd-bm{width:56px;height:56px;background:#fff;border-radius:12px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;place-items:center;color:#E8358C;font-family:"Archivo Black",sans-serif;font-size:18px;box-shadow:0 0 0 2px #0A0A0A;padding:6px;}
.lwd-bm>span{display:grid;place-items:center;width:100%;height:100%;}
.lwd-bn{font-family:"Archivo Black",sans-serif;letter-spacing:.02em;line-height:1;}
.lwd-bn .r1{display:block;font-size:12px;letter-spacing:.18em;opacity:.9;font-family:"JetBrains Mono",monospace;}
.lwd-bn .r2{display:block;font-size:22px;margin-top:4px;}
.lwd-nav{justify-self:center;display:flex;align-items:center;gap:4px;background:rgba(0,0,0,.18);padding:6px;border-radius:999px;border:1.5px solid rgba(255,255,255,.25);}
.lwd-nav a{padding:10px 18px;border-radius:999px;font-weight:600;font-size:14px;color:#fff;font-family:"Archivo",sans-serif;text-decoration:none;}
.lwd-nav a:hover{background:rgba(255,255,255,.18);}
.lwd-nav a.act{background:#fff;color:#E8358C;}
.lwd-cta{display:inline-flex;align-items:center;gap:12px;padding:14px 22px 14px 26px;background:#0A0A0A;color:#FFE600;border-radius:999px;font-weight:800;font-size:14px;font-family:"Archivo",sans-serif;border:2px solid #0A0A0A;text-decoration:none;}
.lwd-cta:hover{background:#FFE600;color:#0A0A0A;}
.lwd-carr{width:28px;height:28px;background:#FFE600;color:#0A0A0A;border-radius:50%;display:grid;place-items:center;}
</style>
<div class="lwd-hdr"><div class="lwd-hi">
  <a href="#" class="lwd-brand">
    <span class="lwd-bm"><span>L</span><span></span><span>W</span><span>D</span></span>
    <span class="lwd-bn"><span class="r1">EST. 2018 · VLC</span><span class="r2">LOVE WE DO</span></span>
  </a>
  <nav class="lwd-nav">
    <a href="#manifiesto" class="act">Manifiesto</a>
    <a href="#servicios">Servicios</a>
    <a href="#portafolio">Portafolio</a>
  </nav>
  <a href="#contacto" class="lwd-cta">Hablemos de tu proyecto
    <span class="lwd-carr"><svg width="14" height="14" viewBox="0 0 24 24" fill="none"><path d="M5 19L19 5M19 5H8M19 5V16" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
  </a>
</div></div>""")])],
bg=PINK, border_bottom=True)

# ══════════════════════════════════════════════════════════════
# S2 — MARQUEE BAR  (animación CSS — HTML widget)
# ══════════════════════════════════════════════════════════════
s2 = sec([col(100,[html("""
<style>
.lwd-mq{overflow:hidden;font-family:"Archivo Black",sans-serif;font-size:14px;letter-spacing:.06em;text-transform:uppercase;white-space:nowrap;padding:0;}
.lwd-mq-t{display:inline-flex;gap:36px;padding:10px 0;animation:lwd-scroll 38s linear infinite;}
.lwd-mq .it{display:inline-flex;align-items:center;gap:36px;}
.lwd-mq .sp{color:#E8358C;}
</style>
<div class="lwd-mq"><div class="lwd-mq-t">
  <span class="it"><span>Concepto</span><span class="sp">✦</span><span>Estrategia</span><span class="sp">✦</span><span>Narrativa Cultural</span><span class="sp">✦</span><span>Brand Experience</span><span class="sp">✦</span><span>Employer Branding</span><span class="sp">✦</span><span>Activaciones</span><span class="sp">✦</span></span>
  <span class="it"><span>Concepto</span><span class="sp">✦</span><span>Estrategia</span><span class="sp">✦</span><span>Narrativa Cultural</span><span class="sp">✦</span><span>Brand Experience</span><span class="sp">✦</span><span>Employer Branding</span><span class="sp">✦</span><span>Activaciones</span><span class="sp">✦</span></span>
</div></div>""")])],
bg=INK, border_bottom=True)

# ══════════════════════════════════════════════════════════════
# S3 — HERO
# ══════════════════════════════════════════════════════════════
hero_kicker = html("""
<style>
.lwd-kicker{display:inline-flex;align-items:center;gap:14px;font-family:"JetBrains Mono",monospace;font-size:13px;letter-spacing:.04em;background:#0A0A0A;color:#FFE600;padding:10px 18px;border-radius:999px;}
.lwd-pulse{width:8px;height:8px;border-radius:50%;background:#E8358C;animation:lwd-pulse 1.6s ease-out infinite;flex-shrink:0;}
</style>
<div class="lwd-kicker"><span class="lwd-pulse"></span>Estudio creativo · Brand Experience desde Valencia</div>""")

hero_h1 = heading("Creemos en el <em>branding</em>,<br>la <span class='lwd-u'>emoción</span> y lo físico.<br>Creamos experiencias<br>de marca.",
    level="h1", size=96, weight="900", family="Archivo", ls=-0.025, lh=0.95, pad=px(40,0,0,0),
    css="{{WRAPPER}} h1 em{font-style:normal;color:#E8358C;}"
        "{{WRAPPER}} h1 .lwd-u{position:relative;display:inline-block;}"
        "{{WRAPPER}} h1 .lwd-u::after{content:'';position:absolute;left:-2%;right:-2%;bottom:6%;height:14%;background:#E8358C;z-index:-1;transform:skew(-6deg,-1deg);}")

s3 = sec([col(100,[hero_kicker, hero_h1], pad=px(120,64,140,64))],
    bg=YELLOW, border_bottom=True)

# ══════════════════════════════════════════════════════════════
# S4 — MANIFIESTO  (2 columnas nativas)
# ══════════════════════════════════════════════════════════════
mani_label = html("""<div style="font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.18em;">
  <span style="display:inline-block;background:#0A0A0A;color:#FFE600;padding:4px 10px;border-radius:6px;margin-right:12px;font-family:'JetBrains Mono',monospace;font-size:12px;">01</span>MANIFIESTO
</div>""")

mani_h2 = heading("Ya está todo dicho<br>… o no.", level="h2", size=54, weight="900",
    family="Archivo", ls=-0.025, lh=1.0, pad=px(28,0,36,0))

mani_tagline = text(
    "<p>Entendemos el marketing experiencial y el employer branding como un mismo idioma: el de las marcas que se atreven a sentir.</p>",
    size=22, weight="500", lh=1.3,
    css="{{WRAPPER}}{border-top:2px solid #0A0A0A;padding-top:24px;max-width:460px;}")

mani_lines = html("""
<style>
.lwd-ln{font-family:"Archivo",sans-serif;font-size:clamp(26px,2.6vw,42px);line-height:1.25;font-weight:800;letter-spacing:-0.01em;color:#0A0A0A;}
.lwd-ln p{margin-bottom:6px;display:flex;flex-wrap:wrap;align-items:baseline;gap:.3em;}
.lwd-ln .s{position:relative;display:inline-block;}
.lwd-ln .s::after{content:"";position:absolute;left:-4%;right:-4%;top:48%;height:5px;background:#E8358C;transform:rotate(-3deg);}
.lwd-arr{display:inline-flex;align-items:center;gap:12px;background:#0A0A0A;color:#FFE600;padding:12px 20px;border-radius:999px;font-family:"JetBrains Mono",monospace;font-size:14px;letter-spacing:.05em;font-weight:500;margin-top:36px;text-decoration:none;}
</style>
<div class="lwd-ln">
  <p><span>De</span> <span class="s">consumidor</span> <span>a protagonista.</span></p>
  <p><span>De la</span> <span class="s">idea</span> <span>a la conexión real.</span></p>
  <p><span>De</span> <span class="s">impactar</span> <span>a implicar.</span></p>
  <p><span>De lo</span> <span class="s">racional</span> <span>a lo emocional.</span></p>
  <p><span>De lo</span> <span class="s">digital</span> <span>a lo real.</span></p>
  <p><span>Del</span> <span class="s">like</span> <span>al Wow.</span></p>
  <p><span>De los</span> <span class="s">Ads</span> <span>genéricos al Ad Hoc.</span></p>
  <p><span>De</span> <span class="s">clientes</span> <span>a partners.</span></p>
  <a href="#" class="lwd-arr">→ Léelo entero (15 min)</a>
</div>""")

s4 = sec([
    col(33, [mani_label, mani_h2, mani_tagline], pad=px(100,40,140,64)),
    col(67, [mani_lines], pad=px(100,64,140,40))
], bg=YELLOW, border_bottom=True)

# ══════════════════════════════════════════════════════════════
# S5 — SERVICIOS  (heading nativo + 3 columnas de tarjetas)
# ══════════════════════════════════════════════════════════════
svc_h2 = heading("Lo que amamos<br>hacer en Love We Do.", level="h2",
    size=80, weight="900", ls=-0.025, lh=0.95, pad=px(0,0,24,0))

svc_sub = text(
    "<p>Y honestamente, lo que mejor se nos da. Tres unidades, una sola obsesión: <strong>que tu marca se sienta</strong>.</p>",
    size=18, lh=1.35,
    css="{{WRAPPER}}{max-width:360px;border-left:3px solid #0A0A0A;padding-left:18px;}")

svc_head_inner = sec([
    col(64,[svc_h2]),
    col(36,[svc_sub],extra={"content_position":"bottom"})
], bg=YELLOW, pad=px(0,0,64,0), is_inner=True)

def card_col(num, title, subtitle, meta_l, meta_r, btn_label, glyph, bg_color):
    card_num = text(f"<p>SERVICIO / {num}</p>",
        size=13, weight="500", family="JetBrains Mono",
        css="{{WRAPPER}} p{letter-spacing:.08em;}")
    card_title = heading(title, level="h3", size=72, weight="900",
        family="Archivo Black", ls=-0.02, lh=0.92, pad=px(18,0,0,0))
    card_sub = text(f"<p>{subtitle}</p>", size=22, weight="800", lh=1.15, pad=px(18,0,0,0))
    card_meta = html(f"""
<style>
.lwd-meta{{font-family:"JetBrains Mono",monospace;font-size:12px;letter-spacing:.05em;display:flex;justify-content:space-between;border-top:1.5px solid rgba(0,0,0,.4);padding-top:14px;margin:18px 0 18px;}}
.lwd-cb{{display:inline-flex;align-items:center;gap:12px;background:#0A0A0A;color:#fff;padding:14px 20px 14px 24px;border-radius:999px;font-weight:700;font-size:14px;font-family:"Archivo",sans-serif;text-decoration:none;}}
.lwd-ca{{width:22px;height:22px;border-radius:50%;background:#fff;color:#0A0A0A;display:grid;place-items:center;flex-shrink:0;}}
.lwd-gl{{position:absolute;right:-10px;top:-10px;width:100px;height:100px;border:2px solid #0A0A0A;background:#0A0A0A;color:#fff;border-radius:50%;display:grid;place-items:center;font-family:"Archivo Black",sans-serif;font-size:18px;transform:rotate(12deg);}}
</style>
<div class="lwd-meta"><span>{meta_l}</span><span>{meta_r}</span></div>
<a href="#contacto" class="lwd-cb">{btn_label}
  <span class="lwd-ca"><svg width="12" height="12" viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 5l7 7-7 7" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
</a>
<span class="lwd-gl">{glyph}</span>""")
    return col(33,[card_num, card_title, card_sub, card_meta],
        bg=bg_color, pad=px(36,32,32,32),
        css="{{WRAPPER}}{border:2px solid #0A0A0A;position:relative;overflow:hidden;transition:transform .25s ease;}"
            "{{WRAPPER}}:hover{transform:translateY(-6px);}")

cards_inner = sec([
    card_col("01","BRAND<br>FEST","Tu marca es<br>cabeza de cartel.","FESTIVALES","EVENTOS","Quiero mi festival","FEST",GREEN),
    card_col("02","THE<br>UNBOXING<br>LAB","Marketing<br>que se toca.","UNBOXING","PACKAGING","Quiero mi Unboxing","LAB",CYAN),
    card_col("03","ADVER&shy;TAINMENT","Experiencias<br>que generan impacto.","ACTIVACIÓN","STREET","Quiero mi Activación","ADV",MAGENTA),
], bg=YELLOW, is_inner=True,
extra={"gap":"custom","gap_columns":{"unit":"px","size":24,"sizes":[]}})

s5 = sec([col(100,[svc_head_inner, cards_inner], pad=px(120,64,140,64))],
    bg=YELLOW, border_bottom=True)

# ══════════════════════════════════════════════════════════════
# S6 — BRANDS  (heading nativo + logo grid HTML)
# ══════════════════════════════════════════════════════════════
brands_h2 = heading(
    "Falling in <span class='lwd-heart'>♥</span><br>love with...",
    level="h2", size=80, weight="900", ls=-0.025, lh=0.95,
    css="{{WRAPPER}} .lwd-heart{color:#E8358C;display:inline-block;animation:lwd-beat 1.4s ease-in-out infinite;}")

brands_sub = text(
    "<p>Marcas de las que seguimos enamorados desde que trabajamos juntos. <strong>Y vamos a por más.</strong></p>",
    size=18, lh=1.35,
    css="{{WRAPPER}}{text-align:right;border-right:3px solid #0A0A0A;padding-right:18px;}")

brands_head_inner = sec([
    col(60,[brands_h2]),
    col(40,[brands_sub], pad=px(0,0,0,20), extra={"content_position":"bottom"})
], bg=YELLOW, pad=px(0,0,80,0), is_inner=True)

logo_grid = html("""
<style>
.lwd-lg{display:grid;grid-template-columns:repeat(4,1fr);border:2px solid #0A0A0A;}
.lwd-lc{aspect-ratio:16/9;border-right:2px solid #0A0A0A;border-bottom:2px solid #0A0A0A;display:grid;place-items:center;font-family:"Archivo Black",sans-serif;font-size:22px;letter-spacing:.02em;color:#0A0A0A;background:#FFE600;transition:background .2s,color .2s;position:relative;cursor:default;}
.lwd-lc:nth-child(4n){border-right:none;}
.lwd-lg>.lwd-lc:nth-last-child(-n+4){border-bottom:none;}
.lwd-lc:hover{background:#0A0A0A;color:#FFE600;}
.lwd-lt{position:absolute;top:10px;left:12px;font-family:"JetBrains Mono",monospace;font-size:10px;font-weight:500;letter-spacing:.06em;opacity:.5;}
@media(max-width:767px){.lwd-lg{grid-template-columns:repeat(2,1fr);}}
</style>
<div class="lwd-lg">
  <div class="lwd-lc"><span class="lwd-lt">01</span>UNIVERSAL</div>
  <div class="lwd-lc"><span class="lwd-lt">02</span>COMUNITAT VLC</div>
  <div class="lwd-lc"><span class="lwd-lt">03</span>TOYS"R"US</div>
  <div class="lwd-lc"><span class="lwd-lt">04</span>TELECINCO</div>
  <div class="lwd-lc"><span class="lwd-lt">05</span>TANTANFAN</div>
  <div class="lwd-lc"><span class="lwd-lt">06</span>NEBULOSSA</div>
  <div class="lwd-lc"><span class="lwd-lt">07</span>CINEMA T5</div>
  <div class="lwd-lc"><span class="lwd-lt">08</span>CUATRO</div>
  <div class="lwd-lc"><span class="lwd-lt">09</span>CABAÑERO</div>
  <div class="lwd-lc"><span class="lwd-lt">10</span>WAYNABOX</div>
  <div class="lwd-lc"><span class="lwd-lt">11</span>TUAWA</div>
  <div class="lwd-lc"><span class="lwd-lt">12</span>MA KHIN CAFÉ</div>
</div>""")

s6 = sec([col(100,[brands_head_inner, logo_grid], pad=px(120,64,140,64))],
    bg=YELLOW, border_bottom=True)

# ══════════════════════════════════════════════════════════════
# S7 — CONTACTO  (heading nativo + Form Pro + chips HTML)
# ══════════════════════════════════════════════════════════════
contact_h2 = heading("Hablemos de<br>tu proyecto.", level="h2",
    size=80, weight="900", ls=-0.025, lh=0.95)

contact_sub = text(
    "<p>Toda gran experiencia empieza con un buen briefing. <strong>Cuéntanos más</strong> y te respondemos en menos de 48 horas.</p>",
    size=18, lh=1.35,
    css="{{WRAPPER}}{border-left:3px solid #0A0A0A;padding-left:18px;}")

contact_head_inner = sec([
    col(60,[contact_h2],pad=px(0,40,0,0)),
    col(40,[contact_sub],extra={"content_position":"bottom"})
], bg=YELLOW, pad=px(0,0,70,0), is_inner=True)

contact_form = w("form",{
    "form_name":"Contacto Love We Do",
    "form_fields":[
        {"_id":uid(),"field_type":"text","field_label":"01 / Nombre y apellidos",
         "placeholder":"¿Cómo te llamas?","required":"true","width":"50"},
        {"_id":uid(),"field_type":"text","field_label":"02 / Empresa & Cargo",
         "placeholder":"Dónde haces magia","width":"50"},
        {"_id":uid(),"field_type":"email","field_label":"03 / Email",
         "placeholder":"tu@email.com","required":"true","width":"50"},
        {"_id":uid(),"field_type":"tel","field_label":"04 / Teléfono",
         "placeholder":"+34","width":"50"},
    ],
    "submit_actions":["email"],
    "email_to":"hola@lovewedo.es",
    "email_subject":"Nueva consulta desde lovewedo.es",
    "success_message":"¡Gracias! Te contactamos en menos de 48 horas.",
    "button_text":"Enviar consulta",
    "button_size":"lg",
    "button_background_color":INK,"button_text_color":YELLOW,
    "button_hover_background_color":PINK,"button_hover_text_color":WHITE,
    "button_border_radius":{"unit":"px","top":"999","right":"999","bottom":"999","left":"999","isLinked":True},
    "button_typography_typography":"custom",
    "button_typography_font_family":"Archivo Black","button_typography_font_weight":"900",
    "button_typography_font_size":{"unit":"px","size":18,"sizes":[]},
    "field_background_color":"transparent",
    "field_border_color":INK,"field_border_focus_color":PINK,
    "field_text_color":INK,"field_placeholder_color":"rgba(10,10,10,0.35)",
    "field_typography_typography":"custom","field_typography_font_family":"Archivo",
    "field_typography_font_size":{"unit":"px","size":18,"sizes":[]},
    "field_typography_font_weight":"600",
    "label_color":INK,"label_typography_typography":"custom",
    "label_typography_font_family":"JetBrains Mono",
    "label_typography_font_size":{"unit":"px","size":12,"sizes":[]},
    "label_typography_letter_spacing":{"unit":"em","size":0.06,"sizes":[]},
    "label_typography_font_weight":"500",
    "_padding":px(0,0,40,0)
})

chips = html("""
<style>
.lwd-opts{display:grid;grid-template-columns:repeat(3,1fr);gap:48px;}
.lwd-og h3{font-family:"Archivo Black",sans-serif;font-size:14px;letter-spacing:.16em;margin-bottom:18px;display:flex;align-items:center;gap:10px;}
.lwd-og h3 .n{background:#0A0A0A;color:#FFE600;padding:3px 8px;border-radius:5px;font-size:11px;font-family:"JetBrains Mono",monospace;}
.lwd-chip{display:inline-block;border:2px solid #0A0A0A;padding:10px 16px;border-radius:999px;margin:0 6px 8px 0;font-size:14px;font-weight:600;cursor:pointer;background:transparent;font-family:"Archivo",sans-serif;transition:background .15s,color .15s;}
.lwd-chip.on{background:#0A0A0A;color:#FFE600;}
@media(max-width:767px){.lwd-opts{grid-template-columns:1fr;gap:28px;}}
</style>
<div class="lwd-opts">
  <div class="lwd-og"><h3><span class="n">05</span>TE INTERESA</h3>
    <button class="lwd-chip">Evento corporativo</button>
    <button class="lwd-chip on">Festival de música</button>
    <button class="lwd-chip">Activación experiencial</button>
    <button class="lwd-chip">Street marketing</button>
    <button class="lwd-chip">Lanzamiento · Unboxing</button>
    <button class="lwd-chip">Experiencia inmersiva VR</button>
    <button class="lwd-chip">Storytelling creativo</button>
  </div>
  <div class="lwd-og"><h3><span class="n">06</span>TU PRESUPUESTO</h3>
    <button class="lwd-chip">&lt; 10.000 €</button>
    <button class="lwd-chip">10–15K €</button>
    <button class="lwd-chip on">15–30K €</button>
    <button class="lwd-chip">30–45K €</button>
    <button class="lwd-chip">&gt; 45.000 €</button>
  </div>
  <div class="lwd-og"><h3><span class="n">07</span>TUS OBJETIVOS</h3>
    <button class="lwd-chip on">Visibilidad</button>
    <button class="lwd-chip">Captación de talento</button>
    <button class="lwd-chip">Publicity · PR</button>
    <button class="lwd-chip">Employer Branding</button>
    <button class="lwd-chip">Engagement interno</button>
    <button class="lwd-chip">Cultura corporativa</button>
  </div>
</div>
<script>document.querySelectorAll('.lwd-chip').forEach(c=>c.addEventListener('click',()=>c.classList.toggle('on')));</script>""")

s7 = sec([col(100,[contact_head_inner, contact_form, chips], pad=px(120,64,140,64))],
    bg=YELLOW, border_bottom=True)

# ══════════════════════════════════════════════════════════════
# S8 — FOOTER  (4 columnas nativas + big mark)
# ══════════════════════════════════════════════════════════════
footer_h3 = heading(
    "Contacta<br>con <span style='color:#E8358C'>nosotros.</span>",
    level="h3", color=WHITE, size=52, weight="900", family="Archivo Black",
    ls=-0.01, lh=0.95, pad=px(0,0,28,0))

footer_contact = html("""
<style>
.lwd-fc{display:flex;flex-direction:column;gap:10px;font-family:"Archivo",sans-serif;font-size:16px;font-weight:500;color:#fff;}
.lwd-fc .it{display:flex;align-items:center;gap:12px;padding:6px 0;border-bottom:1px solid rgba(255,255,255,.12);}
.lwd-fc .it:last-child{border-bottom:none;}
.lwd-fc a{color:#fff;text-decoration:none;}
</style>
<div class="lwd-fc">
  <span class="it">✉&nbsp;<a href="mailto:hola@lovewedo.es">hola@lovewedo.es</a></span>
  <span class="it">☎&nbsp;(+34) 639 058 283</span>
  <span class="it">⌖&nbsp;C/ Carlos Cervera, 19 · 46006 Valencia</span>
</div>""")

def footer_nav_col(title, links):
    title_w = html(f'<div style="font-family:\'JetBrains Mono\',monospace;font-size:12px;letter-spacing:.1em;color:rgba(255,255,255,.5);margin-bottom:16px;">{title}</div>')
    items = "".join([
        f'<li><a href="#" style="display:inline-flex;align-items:center;gap:8px;color:#fff;text-decoration:none;font-size:16px;font-weight:600;font-family:\'Archivo\',sans-serif;transition:color .15s;"><span style="width:5px;height:5px;background:#E8358C;border-radius:50%;flex-shrink:0;display:inline-block;"></span>{lnk}</a></li>'
        for lnk in links])
    links_w = html(f'<ul style="list-style:none;padding:0;margin:0;display:flex;flex-direction:column;gap:10px;">{items}</ul>')
    return [title_w, links_w]

footer_inner = sec([
    col(34,[footer_h3, footer_contact], pad=px(0,40,80,0)),
    col(22, footer_nav_col("SERVICIOS",["Brand Fest","The Unboxing Lab","Advertainment","Brands"]), pad=px(0,20,80,0)),
    col(22, footer_nav_col("ESTUDIO",["Manifiesto","Equipo","Diario","Prensa"]), pad=px(0,20,80,0)),
    col(22, footer_nav_col("LEGAL",["Aviso legal","Privacidad","Cookies"]), pad=px(0,0,80,0)),
], bg=INK, is_inner=True)

footer_bottom = html("""
<style>
.lwd-fb{border-top:1px solid rgba(255,255,255,.15);padding-top:24px;display:flex;justify-content:space-between;align-items:center;font-family:"JetBrains Mono",monospace;font-size:12px;color:rgba(255,255,255,.5);flex-wrap:wrap;gap:16px;}
.lwd-soc{display:flex;gap:10px;}
.lwd-soc a{width:36px;height:36px;border-radius:50%;border:1px solid rgba(255,255,255,.25);display:grid;place-items:center;color:#fff;text-decoration:none;transition:background .15s,border-color .15s;}
.lwd-soc a:hover{background:#E8358C;border-color:#E8358C;}
</style>
<div class="lwd-fb">
  <span>© 2026 LOVE WE DO · Hecho con ♥ desde Valencia</span>
  <div class="lwd-soc">
    <a href="#" aria-label="Instagram"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/></svg></a>
    <a href="#" aria-label="LinkedIn"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9h4v12H3Zm6 0h3.8v1.7h.05C13.38 9.7 14.68 8.64 16.62 8.64 20.65 8.64 21.4 11.29 21.4 14.74V21h-4v-5.4c0-1.29-.02-2.95-1.8-2.95-1.8 0-2.08 1.4-2.08 2.86V21H9Z"/></svg></a>
    <a href="#" aria-label="Behance"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M7.8 11c1 0 1.5-.5 1.5-1.4S8.8 8.2 7.8 8.2H4.5V11h3.3Zm.2 5.4c1.1 0 1.7-.5 1.7-1.6S9.1 13.2 8 13.2H4.5v3.2H8Zm-6-10.4h6c2.6 0 4 1.2 4 3.2 0 1.1-.5 2-1.4 2.5 1.3.5 2 1.5 2 3C12.6 17.1 11.1 18.5 8.4 18.5H2V6Zm14.5 6.5h4.4c-.2-1.1-1-1.8-2.1-1.8-1.2 0-2 .7-2.3 1.8Zm6.6 1.6h-6.6c.2 1.3 1.1 2 2.5 2 1 0 1.7-.4 2-1h2c-.5 1.8-2 2.9-4 2.9C15.9 18 14 16.3 14 13.6c0-2.6 1.8-4.5 4.4-4.5 2.7 0 4.4 1.9 4.4 4.6 0 .1 0 .3-.2.4ZM15.1 6h5.5v1.4h-5.5V6Z"/></svg></a>
  </div>
</div>""")

footer_bigmark = html("""<div style="font-family:'Archivo Black',sans-serif;font-size:clamp(80px,18vw,340px);line-height:.85;letter-spacing:-0.04em;color:#E8358C;text-align:center;border-top:1px solid rgba(255,255,255,.15);padding-top:40px;margin-top:60px;overflow:hidden;white-space:nowrap;">LOVE WE DO</div>""")

s8 = sec([col(100,[footer_inner, footer_bottom, footer_bigmark], pad=px(100,64,40,64))],
    bg=INK)

# ══════════════════════════════════════════════════════════════
# ASSEMBLE & WRITE
# ══════════════════════════════════════════════════════════════
template = {
    "version":"0.4",
    "title":"Love We Do — Home",
    "type":"page",
    "content":[s0,s1,s2,s3,s4,s5,s6,s7,s8],
    "page_settings":{"background_background":"classic","background_color":YELLOW}
}

out = json.dumps(template, ensure_ascii=False, indent=2)
with open("/home/user/lovewedo/lovewedo-elementor.json","w",encoding="utf-8") as f:
    f.write(out)

print(f"Generated: {len(out):,} bytes")
print(f"Sections: {len(template['content'])}")
for i,s in enumerate(template['content']):
    def count(el, depth=0):
        t = 1
        for c in el.get('elements',[]):
            t += count(c, depth+1)
        return t
    print(f"  [{i}] {s['elType']} — {count(s)} elementos totales")
