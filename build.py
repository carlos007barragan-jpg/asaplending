#!/usr/bin/env python3
"""ASAP Lending site generator.
One template per page, both languages inline as [[English||Español]].
Every page gets the same header/footer, so the nav is identical everywhere.
Usage: python3 build.py <output_dir>
"""
import json, os, re, sys

OUT = sys.argv[1]
BASE = "https://asaplendinggroup.com/"
EMAIL = "funding@asaplendinggroup.com"
SHOW_EMAIL = True    # funding@ is a Google group that delivers to Carlos and Laylani
GTAG_ID = "GTM-KSK744XC"         # Google tag id (AW-... or G-...). Empty = no tag on the pages.
PHONE_D, PHONE_T = "(844) 753-2727", "+18447532727"   # toll-free main line; the CRM number is internal and never shown on the site
STREET, CITY = "7017 Oak Street", "Kansas City, MO"
LANG = "en"
LD = []


def tr(s):
    return re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", lambda m: m.group(1 if LANG == "en" else 2), s, flags=re.S)


def strip(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()


NAV = [
    ("hard-money-loans", "[[Hard Money||Dinero Privado]]"),
    ("fix-and-flip", "[[Fix &amp; Flip||Fix &amp; Flip]]"),
    ("construction", "[[Construction||Construcción]]"),
    ("calculator", "[[Calculator||Calculadora]]"),
    ("about", "[[About||Nosotros]]"),
    ("contact", "[[Contact||Contacto]]"),
]


def logo(light=False):
    return ('<a class="logo" href="index.html" aria-label="ASAP Lending"><img src="@@A@@logo-on-%s.svg" alt="ASAP Lending" width="%d" height="%d"></a>'
            % ("black" if light else "white", 114, 46) if not light else
            '<a class="logo" href="index.html" aria-label="ASAP Lending"><img src="@@A@@logo-on-black.svg" alt="ASAP Lending" width="133" height="54"></a>')


def header(slug):
    twin = ("es/" if LANG == "en" else "../") + slug + ".html"
    pill = ('<span class="on">EN</span><a href="%s" lang="es" hreflang="es">ES</a>' % twin if LANG == "en"
            else '<a href="%s" lang="en" hreflang="en">EN</a><span class="on">ES</span>' % twin)
    links = "".join('<a href="%s.html"%s>%s</a>' % (s, ' class="on" aria-current="page"' if s == slug else "", l) for s, l in NAV)
    return """
<div class="topbar"><div class="wrap">
  <span class="tb-states">MO · KS · FL · TX · AR · NE</span>
  <span class="sp">[[Call toll-free||Llame gratis]] <a href="tel:%s">%s</a></span>
  <span class="langpill" aria-label="[[Language||Idioma]]">%s</span>
</div></div>
<header class="nav"><div class="wrap">
  %s
  <button class="burger" aria-label="[[Menu||Menú]]" aria-expanded="false"><span></span></button>
  <nav class="links" aria-label="[[Main||Principal]]">%s<a class="cta" href="apply.html">[[Apply Now||Aplicar]]</a></nav>
</div></header>
<div class="stripe" aria-hidden="true"></div>
""" % (PHONE_T, PHONE_D, pill, logo(), links)


def footer():
    return """
<footer><div class="wrap">
  <div class="cols">
    <div>%s
      <p style="margin-top:16px;max-width:34ch">[[Hard money and fix and flip loans for real estate investors, arranged from an office you can walk into in Kansas City.||Préstamos de dinero privado y fix &amp; flip para inversionistas, gestionados desde una oficina que usted puede visitar en Kansas City.]]</p>
    </div>
    <div><h4>[[Programs||Programas]]</h4><ul>
      <li><a href="hard-money-loans.html">[[Hard money loans||Préstamos de dinero privado]]</a></li>
      <li><a href="fix-and-flip.html">[[Fix &amp; flip loans||Préstamos fix &amp; flip]]</a></li>
      <li><a href="construction.html">[[Construction loans||Préstamos de construcción]]</a></li>
      <li><a href="hard-money-loans.html#transactional">[[Transactional funding||Fondeo transaccional]]</a></li>
    </ul></div>
    <div><h4>[[Company||Empresa]]</h4><ul>
      <li><a href="hard-money-loans.html">[[Hard money explained||Qué es el dinero privado]]</a></li>
      <li><a href="guides.html">[[Investor guides||Guías para inversionistas]]</a></li>
      <li><a href="calculator.html">[[Deal calculators||Calculadoras]]</a></li>
      <li><a href="about.html">[[About us||Nosotros]]</a></li>
      <li><a href="about.html#partners">[[Referral partners||Socios de referidos]]</a></li>
      <li><a href="privacy.html">[[Privacy||Privacidad]]</a></li>
      <li><a href="terms.html">[[Terms||Términos]]</a></li>
    </ul></div>
    <div><h4>[[Contact||Contacto]]</h4><ul>
      <li><a href="tel:%s">%s</a></li>
      <li><a href="mailto:funding@asaplendinggroup.com">funding@asaplendinggroup.com</a></li>
      <li>%s<br>%s</li>
      <li><a href="apply.html">[[Start an application||Iniciar una solicitud]]</a></li>
    </ul></div>
  </div>
  <div class="legal">
    <p>[[ASAP Lending is an independent broker. We arrange business-purpose financing, secured by non-owner-occupied investment real estate in Missouri, Kansas, Florida, Texas, Arkansas and Nebraska, with lenders and capital partners who make the lending decision and fund the loan. Our broker fee is shown on your term sheet before you commit. We do not arrange consumer loans or loans on a home you live in.||ASAP Lending es un bróker independiente. Gestionamos financiamiento con fines comerciales, garantizado con propiedades de inversión no ocupadas por el dueño en Missouri, Kansas, Florida, Texas, Arkansas y Nebraska, con prestamistas y socios de capital que toman la decisión de crédito y fondean el préstamo. Nuestro honorario aparece en su hoja de términos antes de que usted se comprometa. No gestionamos préstamos de consumo ni préstamos sobre la casa donde usted vive.]]</p>
    <p>[[Nothing on this site is a commitment to lend or a quote. All financing is subject to underwriting, valuation and title review. Calculator results are estimates from the numbers you enter.||Nada en este sitio es un compromiso de préstamo ni una cotización. Todo financiamiento está sujeto a evaluación, avalúo y revisión de título. Los resultados de las calculadoras son estimaciones basadas en los números que usted ingresa.]]</p>
    <p>© <span id="yr">2026</span> ASAP Lending · %s, %s</p>
  </div>
</div></footer>
<div class="mbar"><a href="tel:%s" aria-label="%s">[[Call||Llamar]]</a><a class="go" href="apply.html">[[Apply Now||Aplicar ahora]]</a></div>
""" % (logo(True), PHONE_T, PHONE_D, STREET, CITY, STREET, CITY, PHONE_T, PHONE_D)


STATES = [("MO", "Missouri", "Missouri"), ("KS", "Kansas", "Kansas"), ("FL", "Florida", "Florida"),
          ("TX", "Texas", "Texas"), ("AR", "Arkansas", "Arkansas"), ("NE", "Nebraska", "Nebraska")]
STATE_OPTS = "".join('<option value="%s">%s</option>' % (a, n) for a, n, _ in STATES)


def lead_form(src, fid, title, tagtxt, button, interest=None):
    opts = [("Investor lending — Fix & Flip", "[[Fix &amp; flip||Fix &amp; flip]]"),
            ("Investor lending — Construction", "[[Construction or heavy rehab||Construcción o remodelación mayor]]"),
            ("Investor lending — Transactional", "[[Transactional funding||Fondeo transaccional]]"),
            ("Investor lending — Other", "[[Something else||Otro]]")]
    if interest:
        sel = '<input type="hidden" name="interest" value="%s">' % interest
    else:
        sel = ('<label for="%s-int">[[Loan type||Tipo de préstamo]]<select id="%s-int" name="interest">%s</select></label>'
               % (fid, fid, "".join('<option value="%s">%s</option>' % o for o in opts)))
    st = ('<label for="%s-state">[[Property state||Estado de la propiedad]]<select id="%s-state" name="state"><option value="">[[Choose||Elija]]</option>%s</select></label>'
          % (fid, fid, STATE_OPTS))
    selrow = (sel + st) if interest else '<div class="row">%s%s</div>' % (sel, st)
    return """
<div class="fcard" id="%(f)s-card">
  <div class="ftop"><h2>%(title)s</h2><span class="tag">%(tag)s</span></div>
  <form data-lead="%(src)s" id="%(f)s" novalidate-off>
    <div class="row">
      <label for="%(f)s-name">[[Your name||Su nombre]]<input id="%(f)s-name" name="name" autocomplete="name" required></label>
      <label for="%(f)s-phone">[[Cell phone||Celular]]<input id="%(f)s-phone" name="phone" type="tel" autocomplete="tel" required></label>
    </div>
    <label for="%(f)s-email">[[Email||Correo electrónico]] <span class="opt">([[optional||opcional]])</span><input id="%(f)s-email" name="email" type="email" autocomplete="email"></label>
    %(selrow)s
    <label for="%(f)s-msg">[[The deal||El proyecto]] <span class="opt">([[address, price, rehab budget, exit||dirección, precio, presupuesto, salida]])</span><textarea id="%(f)s-msg" name="msg" rows="3"></textarea></label>
    <input class="hp" name="company" tabindex="-1" autocomplete="off" aria-hidden="true">
    <label class="agree sms" for="%(f)s-sms"><input id="%(f)s-sms" name="sms_consent" type="checkbox" value="yes"><span>[[I agree to receive text messages from ASAP Lending about my request at the number above. Message frequency varies. Message and data rates may apply. Reply STOP to opt out, HELP for help. Consent is not a condition of financing.||Acepto recibir mensajes de texto de ASAP Lending sobre mi solicitud al número indicado. La frecuencia de los mensajes varía. Pueden aplicar cargos de mensajes y datos. Responda STOP para cancelar, HELP para ayuda. Aceptar no es condición para obtener financiamiento.]]</span></label>
    <button class="btn wide arrow" type="submit">%(button)s</button>
    <div class="fmsg" role="status"></div>
    <p class="fine">[[By sending this you agree we may call the number you gave about your request. See our <a href="privacy.html">Privacy Policy</a> and <a href="terms.html">Terms</a>.||Al enviar acepta que le llamemos al número indicado sobre su solicitud. Vea nuestra <a href="privacy.html">Política de Privacidad</a> y nuestros <a href="terms.html">Términos</a>.]]</p>
  </form>
</div>""".replace(" novalidate-off", "") % dict(f=fid, title=title, tag=tagtxt, src=src, selrow=selrow, button=button)


def faq(items):
    out = ['<div class="faq">']
    ents = []
    for q, a in items:
        out.append("<details><summary>%s</summary><p>%s</p></details>" % (q, a))
        ents.append({"@type": "Question", "name": strip(tr(q)), "acceptedAnswer": {"@type": "Answer", "text": strip(tr(a))}})
    out.append("</div>")
    LD.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": ents})
    return "\n".join(out)


def band(h="[[Have a deal under contract? Send it today.||¿Tiene una propiedad bajo contrato? Envíela hoy.]]",
         p="[[Send a complete submission and we return your ARV in 24 to 48 hours, at no charge.||Envíe una solicitud completa y le devolvemos su ARV en 24 a 48 horas, sin costo.]]"):
    return """
<div class="stripe" aria-hidden="true"></div>
<section class="band" style="padding:64px 0"><div class="wrap">
  <div><h2>%s</h2><p>%s</p></div>
  <div class="acts"><a class="btn yellow arrow" href="apply.html">[[Start my application||Iniciar mi solicitud]]</a><a class="btn ghost" href="tel:%s">[[Call||Llamar]] %s</a></div>
</div></section>""" % (h, p, PHONE_T, PHONE_D)


def subhero(crumb, eyebrow, h1, lead, acts=""):
    # eyebrow doubles as the hero background key: a photo (and a video, when assets/video/<key>.mp4 exists)
    key = eyebrow or ""
    cls = (" hero-photo hp-%s" % key) if key else ""
    vid = ""
    sty = ""
    if key and os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "site", "assets", "video", key + ".mp4")):
        cls += " has-vid"
        # the still behind the video is the video's own first frame, so nothing else flashes while it loads
        sty = ' style="background-image:url(@@A@@video/%s.jpg);background-position:center"' % key
        vid = '<video class="hero-vid" autoplay muted loop playsinline preload="auto" poster="@@A@@video/%s.jpg" aria-hidden="true"><source src="@@A@@video/%s.mp4" type="video/mp4"></video>' % (key, key)
    return """
<section class="hero sub-hero%s"%s>%s<div class="wrap">
  <div class="crumbs"><a href="index.html">[[Home||Inicio]]</a><span>/</span><span>%s</span></div>
  <h1>%s</h1>
  <p class="lead">%s</p>
  %s
</div></section>""" % (cls, sty, vid, crumb, h1, lead, ('<div class="acts">%s</div>' % acts) if acts else "")


APPLY_BTN = '<a class="btn arrow" href="apply.html">[[Apply now||Aplicar ahora]]</a>'
CALC_BTN = '<a class="btn ghost" href="calculator.html">[[Run the numbers||Haga los números]]</a>'

STATES_HTML = '<div class="states">' + "".join(
    '<div class="state%s"><b>%s</b><span>[[%s||%s]]</span>%s</div>' % (
        " hq" if a == "MO" else "", a, en, es, "<em>[[HEADQUARTERS||SEDE]]</em>" if a == "MO" else "")
    for a, en, es in STATES) + "</div>"

ICON = {
    "flip": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 11 12 3l9 8"/><path d="M5 10v10h14V10"/><path d="M9 20v-6h6v6"/></svg>',
    "rent": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="8" cy="15" r="4"/><path d="m11 12 9-9"/><path d="m16 7 3 3"/></svg>',
    "build": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V4h10"/><path d="M4 8h14l2 3"/><path d="M14 8v6"/><rect x="11" y="14" width="6" height="4"/><path d="M2 21h20"/></svg>',
    "swap": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 8h15l-4-4"/><path d="M20 16H5l4 4"/></svg>',
}

# ───────────────────────── pages ─────────────────────────

def p_index():
    form = lead_form("Homepage quick request", "q", "[[Get my terms||Obtener mis términos]]", "[[ARV in 24 to 48 hrs||ARV en 24 a 48 h]]", "[[Send my deal||Enviar mi proyecto]]")
    fq = faq([
        ("[[What kinds of financing do you offer?||¿Qué tipos de financiamiento ofrecen?]]",
         "[[Hard money fix and flip loans that cover purchase and rehab, construction and heavy-rehab loans funded in stages (new builds depend on borrower and state), and transactional funding for double closings. If your deal does not fit one of those, send it anyway and we will tell you what we can structure.||Préstamos de dinero privado fix &amp; flip que cubren compra y remodelación, préstamos de construcción y remodelación mayor por etapas (la obra nueva depende del prestatario y del estado), y fondeo transaccional para cierres dobles. Si su proyecto no encaja en uno de esos, envíelo de todos modos y le diremos qué podemos estructurar.]]"),
        ("[[What does a fix and flip loan cost?||¿Cuánto cuesta un préstamo fix &amp; flip?]]",
         "[[You choose between two options on a 6-month, interest-only loan: 18% with no lender points, or 11% with 4 lender points paid at closing. ASAP's broker fee is 2.5 points of the purchase price on your first loan, 1.5 on your second and 1 point from the third on. The full fee schedule and a calculator are on the fix and flip page.||Usted elige entre dos opciones en un préstamo de 6 meses de solo intereses: 18% sin puntos del prestamista, o 11% con 4 puntos del prestamista pagados al cierre. El honorario de ASAP es de 2.5 puntos del precio de compra en su primer préstamo, 1.5 en el segundo y 1 punto desde el tercero. La lista completa de cargos y una calculadora están en la página de fix &amp; flip.]]"),
        ("[[How much can I borrow on a flip?||¿Cuánto puedo pedir prestado en un flip?]]",
         "[[Up to 65% of the after repair value, covering up to 100% of your cost and up to 100% of the rehab budget. If the deal needs more, you bring the difference to closing.||Hasta 65% del valor después de reparar, cubriendo hasta 100% de su costo y hasta 100% del presupuesto de obra. Si el proyecto necesita más, usted aporta la diferencia al cierre.]]"),
        ("[[Do you check credit or income?||¿Revisan crédito o ingresos?]]",
         "[[The deal carries the weight. Our asset-based loans have no credit requirement, and we do not ask for W-2s or tax returns on them. Some other loan types do need a credit check. Applying never pulls your credit: we walk you through the programs first, and credit is only pulled if the program needs it or you choose one that does, before your term sheet is written.||El proyecto es lo que más pesa. Nuestros préstamos basados en el activo no tienen requisito de crédito, y en ellos no pedimos W-2 ni declaraciones de impuestos. Otros tipos de préstamo sí requieren revisar el crédito. Aplicar nunca consulta su crédito: primero le explicamos los programas, y el crédito solo se consulta si el programa lo requiere o si usted elige uno que lo requiera, antes de preparar su hoja de términos.]]"),
        ("[[I have never done a flip. Will you look at my deal?||Nunca he hecho un flip. ¿Revisan mi proyecto?]]",
         "[[Yes. We fund first-time investors when the deal's underwriting is sound.||Sí. Financiamos a inversionistas nuevos cuando la evaluación del proyecto es sólida.]]"),
        ("[[How fast can you close?||¿Qué tan rápido pueden cerrar?]]",
         "[[Days on a clean deal, not weeks. Timing depends on title work and valuation, and we tell you the realistic date up front.||Días en un proyecto limpio, no semanas. El tiempo depende del trabajo de título y del avalúo, y le decimos la fecha realista desde el principio.]]"),
        ("[[Where do you lend?||¿Dónde prestan?]]",
         "[[Missouri, Kansas, Florida, Texas, Arkansas and Nebraska. Our office is in Kansas City.||Missouri, Kansas, Florida, Texas, Arkansas y Nebraska. Nuestra oficina está en Kansas City.]]"),
        ("[[Do you lend on a home I plan to live in?||¿Prestan para una casa donde voy a vivir?]]",
         "[[No. We finance investment property for business purposes only.||No. Solo financiamos propiedades de inversión con fines comerciales.]]"),
    ])
    return """
<section class="hero hero-photo hp-home"><video class="hero-vid" autoplay muted loop playsinline preload="auto" poster="@@A@@video/home.jpg" aria-hidden="true"><source src="@@A@@video/home.mp4" type="video/mp4"></video><div class="wrap split">
  <div>
    <span class="eyebrow">[[Hard money · Fix &amp; flip · Construction||Dinero privado · Fix &amp; flip · Construcción]]</span>
    <h1>[[Hard money loans in Kansas City, with the <span class="hl">terms published</span>.||Dinero privado en Kansas City, con los <span class="hl">términos publicados</span>.]]</h1>
    <p class="lead">[[Fix and flip financing for investors: up to 65%% of the after repair value and up to 100%% of the rehab, on a 6-month loan at 18%% with no lender points or 11%% with 4. Send the address and we return your ARV in 24 to 48 hours.||Financiamiento fix &amp; flip para inversionistas: hasta 65%% del valor después de reparar y hasta 100%% de la obra, en un préstamo de 6 meses al 18%% sin puntos del prestamista o al 11%% con 4. Envíe la dirección y le devolvemos su ARV en 24 a 48 horas.]]</p>
    <ul class="ticks">
      <li>[[No W-2s or tax returns||Sin W-2 ni declaraciones]]</li>
      <li>[[LLC friendly||Aceptamos LLC]]</li>
      <li>[[First-time flippers welcome||Inversionistas nuevos bienvenidos]]</li>
    </ul>
    <div class="acts">
      <a class="btn arrow" href="apply.html">[[Start the full application||Iniciar la solicitud completa]]</a>
      <a class="btn ghost" href="fix-and-flip.html#program-calculator">[[Run my numbers||Hacer mis números]]</a>
    </div>
  </div>
  %(form)s
</div></section>

<div class="facts"><div class="wrap">
  <div class="fact"><b>[[24 to 48 hrs||24 a 48 h]]</b><span>[[to get your ARV back on a complete submission||para recibir su ARV con una solicitud completa]]</span></div>
  <div class="fact"><b>[[6 states||6 estados]]</b><span>[[one phone call, one office in Kansas City||una llamada, una oficina en Kansas City]]</span></div>
  <div class="fact"><b>[[1st position||1.ª posición]]</b><span>[[closed at a title company, title insured||cierre en compañía de títulos, con seguro de título]]</span></div>
  <div class="fact"><b>$30M+</b><span>[[in real estate closed by our principals' companies||en bienes raíces cerrados por las empresas de nuestros socios]]</span></div>
</div></div>

<section><div class="wrap">
  <div class="shead"><span class="eyebrow">[[Loan programs||Programas de préstamo]]</span>
    <h2>[[Four ways we put capital into a deal||Cuatro formas de poner capital en un proyecto]]</h2>
    <p class="lead">[[Pick the one that matches your exit. If you are not sure, apply and we will match it for you.||Elija el que corresponde a su salida. Si no está seguro, aplique y nosotros lo ubicamos.]]</p></div>
  <div class="grid g4">
    <article class="card feature"><img class="card-img" src="@@A@@photos/art/flip.jpg" alt="[[House in the middle of a renovation||Casa a media remodelación]]" loading="lazy" width="900" height="560"><div class="ico">%(i_flip)s</div><h3>[[Fix &amp; flip loans||Préstamos fix &amp; flip]]</h3>
      <p>[[Purchase and rehab in one loan.||Compra y remodelación en un solo préstamo.]]</p>
      <ul><li>[[Up to 65%% of ARV, 100%% of rehab||Hasta 65%% del ARV, 100%% de la obra]]</li><li>[[18%% with 0 points, or 11%% with 4||18%% con 0 puntos, u 11%% con 4]]</li><li>[[6 months, interest only||6 meses, solo intereses]]</li></ul>
      <div class="more"><a class="tlink" href="fix-and-flip.html">[[Rates, fees and calculator||Tasas, cargos y calculadora]] →</a></div></article>
    <article class="card"><img class="card-img" src="@@A@@photos/art/keys.jpg" alt="[[House keys on a closing folder||Llaves sobre una carpeta de cierre]]" loading="lazy" width="900" height="560"><div class="ico">%(i_rent)s</div><h3>[[Hard money loans||Préstamos de dinero privado]]</h3>
      <p>[[Short-term, asset-based capital.||Capital de corto plazo, basado en el activo.]]</p>
      <ul><li>[[Approved on the property and the plan||Aprobado por la propiedad y el plan]]</li><li>[[Loans made to your LLC||Préstamos a su LLC]]</li><li>[[No W-2s or tax returns||Sin W-2 ni declaraciones]]</li></ul>
      <div class="more"><a class="tlink" href="hard-money-loans.html">[[How hard money works||Cómo funciona]] →</a></div></article>
    <article class="card"><img class="card-img" src="@@A@@photos/art/frame.jpg" alt="[[Wood-framed house under construction||Casa en estructura de madera en construcción]]" loading="lazy" width="900" height="560"><div class="ico">%(i_build)s</div><h3>[[Construction loans||Préstamos de construcción]]</h3>
      <p>[[Ground-up builds and heavy rehab.||Obra nueva y remodelación mayor.]]</p>
      <ul><li>[[Funded in stages as work is verified||Fondeado por etapas al verificar avances]]</li><li>[[Reviewed deal by deal||Revisado caso por caso]]</li><li>[[Ground-up depends on borrower and state||Obra nueva depende del prestatario y del estado]]</li></ul>
      <div class="more"><a class="tlink" href="construction.html">[[How draws work||Cómo funcionan los desembolsos]] →</a></div></article>
    <article class="card"><img class="card-img" src="@@A@@photos/art/shake.jpg" alt="[[Handshake over a purchase contract||Apretón de manos sobre un contrato de compra]]" loading="lazy" width="900" height="560"><div class="ico">%(i_swap)s</div><h3>[[Transactional funding||Fondeo transaccional]]</h3>
      <p>[[Short capital for a double close.||Capital corto para un cierre doble.]]</p>
      <ul><li>[[Built for wholesalers||Hecho para mayoristas]]</li><li>[[A-to-B funded, B-to-C repays||A-B se fondea, B-C lo paga]]</li><li>[[Acquisition only, no rehab||Solo adquisición, sin remodelación]]</li></ul>
      <div class="more"><a class="tlink" href="hard-money-loans.html#transactional">[[When to use it||Cuándo usarlo]] →</a></div></article>
  </div>
</div></section>

<section class="paper"><div class="wrap split">
  <div>
    <div class="shead" style="margin-bottom:26px"><span class="eyebrow">[[What we underwrite||Qué evaluamos]]</span>
      <h2>[[Three numbers drive every flip loan||Tres números mueven cada préstamo fix &amp; flip]]</h2>
      <p class="lead">[[Purchase price, rehab budget and after-repair value. Bring those and a plan to get out, and we can size the loan.||Precio de compra, presupuesto de remodelación y valor después de reparaciones (ARV). Traiga eso y un plan de salida, y podemos dimensionar el préstamo.]]</p></div>
    <ul class="check">
      <li><b>[[Purchase contract||Contrato de compra]]</b><span>[[Signed, or the offer you are about to make.||Firmado, o la oferta que está por hacer.]]</span></li>
      <li><b>[[Scope of work||Alcance de obra]]</b><span>[[Line items with costs. A clear scope supports a stronger ARV.||Partidas con costos. Un alcance claro respalda un mejor ARV.]]</span></li>
      <li><b>[[Your ARV estimate||Su estimado de ARV]]</b><span>[[We check it against renovated comps near the property at no charge.||Lo comparamos sin costo con ventas remodeladas cerca de la propiedad.]]</span></li>
      <li><b>[[Entity documents and insurance||Documentos de la entidad y seguro]]</b><span>[[Loans are made to your LLC.||Los préstamos se hacen a su LLC.]]</span></li>
    </ul>
  </div>
  <div class="ticket" aria-label="[[Example deal file||Ejemplo de expediente]]">
    <div class="th"><span>[[Deal file · example||Expediente · ejemplo]]</span><b>[[Terms issued||Términos emitidos]]</b></div>
    <dl>
      <div><dt>[[Property||Propiedad]]</dt><dd>4418 Example Ave, KCMO</dd></div>
      <div><dt>[[Purchase price||Precio de compra]]</dt><dd>$118,000</dd></div>
      <div><dt>[[Rehab budget||Presupuesto de obra]]</dt><dd>$46,500</dd></div>
      <div><dt>[[ARV, checked against comps||ARV, verificado con comparables]]</dt><dd>$242,000</dd></div>
      <div><dt>[[Exit||Salida]]</dt><dd>[[Sell, list in month 5||Venta, listar en mes 5]]</dd></div>
      <div><dt>[[Rehab funding||Fondos de obra]]</dt><dd>[[4 draws||4 desembolsos]]</dd></div>
    </dl>
    <div class="tf">[[Illustration only. Your terms are written for your deal.||Solo ilustrativo. Sus términos se escriben para su proyecto.]]</div>
  </div>
</div></section>

<section class="ink has-bgvid"><video class="bg-vid" autoplay muted loop playsinline preload="none" poster="@@A@@video/closing.jpg" aria-hidden="true"><source src="@@A@@video/closing.mp4" type="video/mp4"></video><div class="wrap">
  <div class="shead"><span class="eyebrow">[[From submission to payoff||De la solicitud al pago final]]</span>
    <h2>[[How a deal moves through ASAP||Cómo avanza un proyecto en ASAP]]</h2></div>
  <div class="steps">
    <div class="step"><span class="num">01</span><h3>[[Submit||Envíe]]</h3><p>[[Address, numbers and exit. Five minutes online.||Dirección, números y salida. Cinco minutos en línea.]]</p></div>
    <div class="step"><span class="num">02</span><h3>[[Review||Revisión]]</h3><p>[[We order the ARV and you hear back in 24 to 48 hours.||Pedimos el ARV y usted recibe respuesta en 24 a 48 horas.]]</p></div>
    <div class="step"><span class="num">03</span><h3>[[Written terms||Términos por escrito]]</h3><p>[[A term sheet for this deal: the loan, your cash to close and our fee.||Una hoja de términos para este proyecto: el préstamo, su efectivo al cierre y nuestro honorario.]]</p></div>
    <div class="step"><span class="num">04</span><h3>[[Value and title||Valor y título]]</h3><p>[[We confirm value; the title company clears the file.||Confirmamos el valor; la compañía de títulos limpia el expediente.]]</p></div>
    <div class="step"><span class="num">05</span><h3>[[Close||Cierre]]</h3><p>[[Sign at title. Purchase funds go out.||Firma en títulos. Sale el dinero de la compra.]]</p></div>
    <div class="step"><span class="num">06</span><h3>[[Draws, then payoff||Desembolsos y pago final]]</h3><p>[[Rehab money releases as work is verified. Sell or refinance to pay off.||El dinero de obra se libera al verificar avances. Venda o refinancie para liquidar.]]</p></div>
  </div>
</div></section>

<section><div class="wrap split even">
  <div>
    <span class="eyebrow">[[Why ASAP||Por qué ASAP]]</span>
    <h2 style="margin:14px 0 18px">[[We flip and build the same kind of houses we finance||Remodelamos y construimos el mismo tipo de casas que financiamos]]</h2>
    <p class="lead">[[Our principals buy, renovate and sell property across the Kansas City metro. That is why our questions sound like a contractor's.||Nuestros socios compran, remodelan y venden propiedades en el área de Kansas City. Por eso nuestras preguntas suenan a las de un contratista.]]</p>
    <p style="margin-top:22px"><a class="tlink" href="about.html">[[Meet the company||Conozca la empresa]] →</a></p>
    <ul class="check" style="margin-top:30px">
    <li><b>[[Structure||Estructura]]</b><span>[[First-position loans, clear documents, closings at a title company.||Préstamos en primera posición, documentos claros, cierres en compañía de títulos.]]</span></li>
    <li><b>[[Transparency||Transparencia]]</b><span>[[Your costs are on the term sheet before you commit.||Sus costos están en la hoja de términos antes de comprometerse.]]</span></li>
    <li><b>[[Execution||Ejecución]]</b><span>[[We do what the term sheet says, on the date it says.||Hacemos lo que dice la hoja de términos, en la fecha que dice.]]</span></li>
    <li><b>[[A real office||Una oficina real]]</b><span>%(street)s, %(city)s.</span></li>
    </ul>
  </div>
  <figure class="media-vid"><video autoplay muted loop playsinline preload="none" poster="@@A@@video/walk.jpg" aria-label="[[Contractor reviewing plans inside a house under renovation||Contratista revisando planos dentro de una casa en remodelación]]"><source src="@@A@@video/walk.mp4" type="video/mp4"></video></figure>
</div></section>

<section class="paper"><div class="wrap">
  <div class="shead"><span class="eyebrow">[[Free tools||Herramientas gratis]]</span>
    <h2>[[Run the deal before you send it||Haga los números antes de enviarlo]]</h2></div>
  <div class="grid g3">
    <a class="card" href="fix-and-flip.html#program-calculator" style="text-decoration:none;color:inherit"><span class="num">A</span><h3>[[Fix and flip loan calculator||Calculadora de préstamo fix &amp; flip]]</h3><p>[[Your loan, monthly interest and cash at closing on both options.||Su préstamo, interés mensual y efectivo al cierre en las dos opciones.]]</p><div class="more"><span class="tlink">[[Open||Abrir]] →</span></div></a>
    <a class="card" href="calculator.html#offer" style="text-decoration:none;color:inherit"><span class="num">B</span><h3>[[Maximum offer||Oferta máxima]]</h3><p>[[Work back from ARV to the most you should pay.||Parta del ARV para saber lo máximo que debe pagar.]]</p><div class="more"><span class="tlink">[[Open||Abrir]] →</span></div></a>
    <a class="card" href="calculator.html#dscr" style="text-decoration:none;color:inherit"><span class="num">C</span><h3>[[Rental check (DSCR)||Revisión de renta (DSCR)]]</h3><p>[[Keeping it? See whether the rent covers the payment.||¿La conserva? Vea si la renta cubre el pago.]]</p><div class="more"><span class="tlink">[[Open||Abrir]] →</span></div></a>
  </div>
</div></section>

%(projects)s

<section><div class="wrap">
  <div class="shead"><span class="eyebrow">[[Where we work||Dónde trabajamos]]</span>
    <h2>[[Six states, underwritten from Kansas City||Seis estados, evaluados desde Kansas City]]</h2></div>
  %(states)s
</div></section>

<section class="paper"><div class="wrap">
  <div class="shead"><span class="eyebrow">[[Questions||Preguntas]]</span><h2>[[What investors ask us first||Lo que los inversionistas preguntan primero]]</h2></div>
  %(faq)s
</div></section>
%(band)s
""" % dict(form=form, i_flip=ICON["flip"], i_rent=ICON["rent"], i_build=ICON["build"], i_swap=ICON["swap"],
           street=STREET, city=CITY, states=STATES_HTML, faq=fq, band=areas_block() + band(),
           projects=FLIP_PROGRAM[FLIP_PROGRAM.index('<section class="paper" id="projects">'):].replace('<section class="paper" id="projects">', '<section id="projects">'))


FLIP_PROGRAM = '\n<section class="statsec"><div class="wrap"><div class="statbar">\n  <div><b>65%</b><span>[[Maximum loan to ARV||Préstamo máximo sobre ARV]]</span></div>\n  <div><b>100%</b><span>[[Potential rehab funding||Posible fondeo de obra]]</span></div>\n  <div><b>[[6 months||6 meses]]</b><span>[[Initial loan term||Plazo inicial]]</span></div>\n  <div><b>[[1 to 4 units||1 a 4 unidades]]</b><span>[[Residential investment property||Propiedad residencial de inversión]]</span></div>\n</div>\n<nav class="jump" aria-label="[[On this page||En esta página]]"><a href="#programs">[[Programs||Programas]]</a><a href="#program-calculator">[[Calculator||Calculadora]]</a><a href="#terms">[[Loan terms||Términos]]</a><a href="#fees">[[Fees||Cargos]]</a><a href="apply.html">[[Apply||Aplicar]]</a></nav>\n</div></section>\n\n<section id="programs"><div class="wrap">\n  <div class="shead"><span class="eyebrow">[[Two ways to structure it||Dos formas de estructurarlo]]</span><h2>[[Less cash at closing, or a lower monthly payment||Menos efectivo al cierre, o un pago mensual más bajo]]</h2>\n  <p class="lead">[[Both options lend the same amount on the same deal. You choose where the cost sits: in the monthly interest, or in points paid at closing.||Las dos opciones prestan lo mismo sobre el mismo proyecto. Usted elige dónde queda el costo: en el interés mensual o en puntos pagados al cierre.]]</p></div>\n  <div class="grid g2"><article class="prog"><img src="@@A@@photos/projects/n37th-2.jpg" alt="[[Renovated house exterior||Exterior de casa remodelada]]" loading="lazy"><div class="prog-b"><span class="num">[[OPTION 1||OPCIÓN 1]]</span><h3>[[Low cash at closing||Poco efectivo al cierre]]</h3><p>[[No lender points up front. A higher monthly interest payment.||Sin puntos del prestamista al inicio. Un pago mensual de interés más alto.]]</p><div class="prog-k"><div><span>[[INTEREST RATE||TASA DE INTERÉS]]</span><b>18%</b></div><div><span>[[LENDER ORIGINATION||ORIGINACIÓN DEL PRESTAMISTA]]</span><b>[[0 points||0 puntos]]</b></div></div><div class="spec"><span>[[Loan structure||Estructura]]</span><b>[[Interest only||Solo intereses]]</b></div><div class="spec"><span>[[Loan term||Plazo]]</span><b>[[6 months||6 meses]]</b></div><div class="spec"><span>[[Maximum loan||Préstamo máximo]]</span><b>[[Up to 65% of ARV||Hasta 65% del ARV]]</b></div><div class="spec"><span>[[Maximum advance||Anticipo máximo]]</span><b>[[Up to 100% of cost and 90% of as-is value||Hasta 100% del costo y 90% del valor actual]]</b></div><div class="spec"><span>[[Rehab funds||Fondos de obra]]</span><b>[[Up to 100% of rehab budget||Hasta 100% del presupuesto de obra]]</b></div><div class="spec"><span>[[Lender admin fee at closing||Cargo administrativo al cierre]]</span><b>[[$750||$750]]</b></div><div class="spec"><span>[[Lender admin fee at payoff||Cargo administrativo al liquidar]]</span><b>[[$750||$750]]</b></div><div class="spec"><span>[[ASAP broker fee||Honorario de ASAP]]</span><b>[[1 to 2.5 points||1 a 2.5 puntos]]</b></div></div></article><article class="prog"><img src="@@A@@photos/projects/hawthorne-2.jpg" alt="[[Finished living room||Sala terminada]]" loading="lazy"><div class="prog-b"><span class="num">[[OPTION 2||OPCIÓN 2]]</span><h3>[[Low monthly payment||Pago mensual bajo]]</h3><p>[[Points paid at closing in exchange for a lower rate while you work.||Puntos pagados al cierre a cambio de una tasa más baja durante la obra.]]</p><div class="prog-k"><div><span>[[INTEREST RATE||TASA DE INTERÉS]]</span><b>11%</b></div><div><span>[[LENDER ORIGINATION||ORIGINACIÓN DEL PRESTAMISTA]]</span><b>[[4 points||4 puntos]]</b></div></div><div class="spec"><span>[[Loan structure||Estructura]]</span><b>[[Interest only||Solo intereses]]</b></div><div class="spec"><span>[[Loan term||Plazo]]</span><b>[[6 months||6 meses]]</b></div><div class="spec"><span>[[Maximum loan||Préstamo máximo]]</span><b>[[Up to 65% of ARV||Hasta 65% del ARV]]</b></div><div class="spec"><span>[[Maximum advance||Anticipo máximo]]</span><b>[[Up to 100% of cost and 90% of as-is value||Hasta 100% del costo y 90% del valor actual]]</b></div><div class="spec"><span>[[Rehab funds||Fondos de obra]]</span><b>[[Up to 100% of rehab budget||Hasta 100% del presupuesto de obra]]</b></div><div class="spec"><span>[[Lender admin fee at closing||Cargo administrativo al cierre]]</span><b>[[$750||$750]]</b></div><div class="spec"><span>[[Lender admin fee at payoff||Cargo administrativo al liquidar]]</span><b>[[$750||$750]]</b></div><div class="spec"><span>[[ASAP broker fee||Honorario de ASAP]]</span><b>[[1 to 2.5 points||1 a 2.5 puntos]]</b></div></div></article></div>\n  <div class="tiers">\n    <div class="tiers-h"><span class="eyebrow">[[ASAP broker fee||Honorario de ASAP]]</span><p>[[ASAP Lending arranges this loan as your broker. Our fee is charged in points on the purchase price, paid at closing, and it drops as you do more loans with us.||ASAP Lending gestiona este préstamo como su bróker. Nuestro honorario se cobra en puntos sobre el precio de compra, se paga al cierre y baja conforme hace más préstamos con nosotros.]]</p></div>\n    <div class="tier"><b>2.5</b><span>[[points on your first loan||puntos en su primer préstamo]]</span></div>\n    <div class="tier"><b>1.5</b><span>[[points on your second loan||puntos en su segundo préstamo]]</span></div>\n    <div class="tier"><b>1</b><span>[[point from your third loan on||punto desde su tercer préstamo]]</span></div>\n  </div>\n</div></section>\n\n<section class="paper" id="program-calculator"><div class="wrap">\n  <div class="pc-head"><span class="eyebrow">ASAP Lending</span><h2>[[Loan program calculator||Calculadora del programa]]</h2><p>[[Enter your deal and compare both options side by side, with our broker fee included.||Ingrese su proyecto y compare las dos opciones lado a lado, con nuestro honorario incluido.]]</p></div>\n  <div class="pc-in">\n    <h3>[[Enter your deal||Ingrese su proyecto]]</h3>\n    <div class="pc-fields">\n      <label for="pc-price">[[Purchase price ($)||Precio de compra ($)]]<input id="pc-price" inputmode="numeric" value="100000"></label>\n      <label for="pc-rehab">[[Rehab budget ($)||Presupuesto de obra ($)]]<input id="pc-rehab" inputmode="numeric" value="50000"></label>\n      <label for="pc-arv">[[After repair value, ARV ($)||Valor después de reparar, ARV ($)]]<input id="pc-arv" inputmode="numeric" value="300000"></label>\n      <label for="pc-asis">[[As-is value ($)||Valor actual ($)]]<input id="pc-asis" inputmode="numeric" value="125000"></label>\n      <label for="pc-tier">[[Your loans with ASAP||Sus préstamos con ASAP]]<select id="pc-tier"><option value="2.5">[[First loan, 2.5 pts||Primero, 2.5 pts]]</option><option value="1.5">[[Second loan, 1.5 pts||Segundo, 1.5 pts]]</option><option value="1">[[Third or later, 1 pt||Tercero o más, 1 pt]]</option></select></label>\n    </div>\n    <div class="pc-ltv"><span>[[Deal loan to ARV (purchase + rehab, divided by ARV)||Préstamo sobre ARV (compra + obra, entre ARV)]]</span><b id="pc-ltarv">-</b></div>\n    <p class="fine">[[Assumes a 6-month term, interest-only payments, a maximum of 65% of ARV, up to 100% of cost, up to 90% of as-is value and up to 100% of the rehab budget. Title and closing costs are separate.||Supone plazo de 6 meses, pagos de solo intereses, máximo de 65% del ARV, hasta 100% del costo, hasta 90% del valor actual y hasta 100% del presupuesto de obra. Los costos de título y cierre son aparte.]]</p>\n  </div>\n  <div class="grid g2" style="margin-top:18px"><div class="prog pc-out"><div class="prog-b"><span class="num">[[OPTION 1||OPCIÓN 1]]</span><h3>[[Low cash at closing||Poco efectivo al cierre]]</h3><span class="pc-lab">[[ESTIMATED MAXIMUM LOAN||PRÉSTAMO MÁXIMO ESTIMADO]]</span><div class="pc-big" id="pc-1-loan">-</div><div class="spec"><span>[[Interest rate||Tasa de interés]]</span><b id="pc-1-rate">-</b></div><div class="spec"><span>[[Estimated monthly interest||Interés mensual estimado]]</span><b id="pc-1-mo">-</b></div><div class="spec"><span>[[Lender origination||Originación del prestamista]]</span><b id="pc-1-orig">-</b></div><div class="spec"><span>[[Lender admin fee at closing||Cargo administrativo al cierre]]</span><b id="pc-1-adm">-</b></div><div class="spec"><span>[[ASAP broker fee||Honorario de ASAP]]</span><b id="pc-1-brk">-</b></div><div class="spec"><span>[[Cash toward purchase and rehab||Efectivo para compra y obra]]</span><b id="pc-1-gap">-</b></div><div class="spec"><span>[[Estimated cash at closing||Efectivo estimado al cierre]]</span><b id="pc-1-cash">-</b></div><div class="spec"><span>[[Estimated interest, 6 months||Interés estimado, 6 meses]]</span><b id="pc-1-int">-</b></div></div></div><div class="prog pc-out"><div class="prog-b"><span class="num">[[OPTION 2||OPCIÓN 2]]</span><h3>[[Low monthly payment||Pago mensual bajo]]</h3><span class="pc-lab">[[ESTIMATED MAXIMUM LOAN||PRÉSTAMO MÁXIMO ESTIMADO]]</span><div class="pc-big" id="pc-2-loan">-</div><div class="spec"><span>[[Interest rate||Tasa de interés]]</span><b id="pc-2-rate">-</b></div><div class="spec"><span>[[Estimated monthly interest||Interés mensual estimado]]</span><b id="pc-2-mo">-</b></div><div class="spec"><span>[[Lender origination||Originación del prestamista]]</span><b id="pc-2-orig">-</b></div><div class="spec"><span>[[Lender admin fee at closing||Cargo administrativo al cierre]]</span><b id="pc-2-adm">-</b></div><div class="spec"><span>[[ASAP broker fee||Honorario de ASAP]]</span><b id="pc-2-brk">-</b></div><div class="spec"><span>[[Cash toward purchase and rehab||Efectivo para compra y obra]]</span><b id="pc-2-gap">-</b></div><div class="spec"><span>[[Estimated cash at closing||Efectivo estimado al cierre]]</span><b id="pc-2-cash">-</b></div><div class="spec"><span>[[Estimated interest, 6 months||Interés estimado, 6 meses]]</span><b id="pc-2-int">-</b></div></div></div></div>\n  <div class="pc-cmp">\n    <h3>[[Quick comparison||Comparación rápida]]</h3>\n    <div class="pc-cmp-g">\n      <div><span>[[Monthly payment difference||Diferencia en pago mensual]]</span><b id="pc-d-mo">-</b></div>\n      <div><span>[[Extra cash at closing for option 2||Efectivo adicional al cierre en la opción 2]]</span><b id="pc-d-up">-</b></div>\n      <div><span>[[Interest saved over 6 months with option 2||Interés ahorrado en 6 meses con la opción 2]]</span><b id="pc-d-int">-</b></div>\n    </div>\n  </div>\n  <div class="pc-cta"><h3>[[Want these numbers confirmed?||¿Quiere confirmar estos números?]]</h3><p>[[Send this deal exactly as you entered it. We review it and call you back with terms.||Envíe este proyecto tal como lo ingresó. Lo revisamos y le llamamos con los términos.]]</p><form data-lead="Calculator deal" id="pcf" class="pc-form"><div class="row"><label for="pcf-name">[[Your name||Su nombre]]<input id="pcf-name" name="name" autocomplete="name" required></label><label for="pcf-phone">[[Cell phone||Celular]]<input id="pcf-phone" name="phone" type="tel" autocomplete="tel" required></label></div><input type="hidden" name="interest" value="Investor lending — Fix & Flip"><input type="hidden" name="msg" id="pc-msg"><input class="hp" name="company" tabindex="-1" autocomplete="off" aria-hidden="true"><label class="agree sms" for="pcf-sms"><input id="pcf-sms" name="sms_consent" type="checkbox" value="yes"><span>[[I agree to receive text messages from ASAP Lending about my request at the number above. Message frequency varies. Message and data rates may apply. Reply STOP to opt out, HELP for help. Consent is not a condition of financing.||Acepto recibir mensajes de texto de ASAP Lending sobre mi solicitud al número indicado. La frecuencia de los mensajes varía. Pueden aplicar cargos de mensajes y datos. Responda STOP para cancelar, HELP para ayuda. Aceptar no es condición para obtener financiamiento.]]</span></label><button class="btn wide arrow" type="submit">[[Send me these terms||Envíenme estos términos]]</button><div class="fmsg" role="status"></div><p class="fine">[[By sending this you agree we may call the number you gave about your request. See our <a href="privacy.html">Privacy Policy</a> and <a href="terms.html">Terms</a>.||Al enviar acepta que le llamemos al número indicado sobre su solicitud. Vea nuestra <a href="privacy.html">Política de Privacidad</a> y nuestros <a href="terms.html">Términos</a>.]]</p></form><div class="acts"><a class="tlink" href="apply.html">[[Or start the full application||O inicie la solicitud completa]] →</a><a class="tlink" href="tel:%(pt)s">[[Call||Llamar]] %(pd)s</a></div></div>\n  <p class="fine" style="text-align:center">[[This calculator is an illustration, not a loan approval, term sheet or commitment to lend. Loan amount, pricing, fees and cash required are subject to underwriting, valuation, title review and final lender approval.||Esta calculadora es ilustrativa; no es una aprobación, hoja de términos ni compromiso de préstamo. El monto, precio, cargos y efectivo requerido están sujetos a evaluación, avalúo, revisión de título y aprobación final del prestamista.]]</p>\n</div></section>\n\n<section class="ink" id="terms"><div class="wrap split even">\n  <img class="terms-img" src="@@A@@photos/rehab.jpg" alt="[[Interior framing during a rehab||Estructura interior durante una remodelación]]">\n  <div>\n    <span class="eyebrow">[[Standard loan terms||Términos estándar]]</span>\n    <h2 style="margin:14px 0 22px">[[The rules, before you apply||Las reglas, antes de aplicar]]</h2>\n    <ul class="check">\n      <li><b>[[Automatic monthly payments||Pagos mensuales automáticos]]</b><span>[[Interest is drafted by ACH on the 5th of each month.||El interés se cobra por ACH el día 5 de cada mes.]]</span></li>\n      <li><b>[[Personal guaranty||Garantía personal]]</b><span>[[Every principal of the borrowing entity guarantees the loan.||Cada socio principal de la entidad garantiza el préstamo.]]</span></li>\n      <li><b>[[Prepayment||Pago anticipado]]</b><span>[[The loan earns at least one month of interest. After the first month there is no prepayment penalty.||El préstamo genera al menos un mes de interés. Después del primer mes no hay penalidad por pago anticipado.]]</span></li>\n      <li><b>[[Eligible property||Propiedad elegible]]</b><span>[[Residential, 1 to 4 units, held for investment.||Residencial, de 1 a 4 unidades, para inversión.]]</span></li>\n    </ul>\n  </div>\n</div></section>\n\n<section id="fees"><div class="wrap">\n  <div class="shead"><span class="eyebrow">[[Fee schedule||Lista de cargos]]</span><h2>[[What it costs, and when||Cuánto cuesta, y cuándo]]</h2><p class="lead">[[Every fee by amount and by the stage of the loan where it comes due.||Cada cargo por monto y por la etapa del préstamo en que se paga.]]</p></div>\n  <div class="tablewrap"><table class="fees"><thead><tr><th>[[Fee||Cargo]]</th><th>[[Amount||Monto]]</th><th>[[When due||Cuándo se paga]]</th></tr></thead><tbody><tr><td>[[ASAP broker fee||Honorario de ASAP]]</td><td><b>[[2.5, 1.5 or 1 point of the purchase price||2.5, 1.5 o 1 punto del precio de compra]]</b></td><td>[[Loan closing||Cierre del préstamo]]</td></tr><tr><td>[[Lender origination||Originación del prestamista]]</td><td><b>[[0 points (18%) or 4 points (11%)||0 puntos (18%) o 4 puntos (11%)]]</b></td><td>[[Loan closing||Cierre del préstamo]]</td></tr><tr><td>[[Lender admin fee||Cargo administrativo]]</td><td><b>[[$750||$750]]</b></td><td>[[Loan closing||Cierre del préstamo]]</td></tr><tr><td>[[Draw fee||Cargo por desembolsos]]</td><td><b>[[$250, covers up to 5 draws||$250, cubre hasta 5 desembolsos]]</b></td><td>[[Loan closing||Cierre del préstamo]]</td></tr><tr><td>[[Additional draws||Desembolsos adicionales]]</td><td><b>[[$100 per draw after the 5th||$100 por desembolso después del 5.º]]</b></td><td>[[At draw||Al desembolso]]</td></tr><tr><td>[[Same-day draw||Desembolso el mismo día]]</td><td><b>[[$100||$100]]</b></td><td>[[At draw||Al desembolso]]</td></tr><tr><td>[[3-month extension||Extensión de 3 meses]]</td><td><b>[[$900||$900]]</b></td><td>[[At extension||Al extender]]</td></tr><tr><td>[[6-month extension||Extensión de 6 meses]]</td><td><b>[[$1,500||$1,500]]</b></td><td>[[At extension||Al extender]]</td></tr><tr><td>[[Lender admin fee||Cargo administrativo]]</td><td><b>[[$750||$750]]</b></td><td>[[Loan payoff||Al liquidar]]</td></tr></tbody></table></div>\n  <p class="fine">[[ASAP Lending acts as a broker and arranges this financing with a capital partner that funds and services the loan. Title and closing costs are set by the title company and are not included above.||ASAP Lending actúa como bróker y gestiona este financiamiento con un socio de capital que fondea y administra el préstamo. Los costos de título y cierre los fija la compañía de título y no están incluidos arriba.]]</p>\n</div></section>\n\n<section class="paper" id="projects"><div class="wrap">\n  <div class="shead"><span class="eyebrow">[[Real projects, Kansas City area||Proyectos reales, área de Kansas City]]</span><h2>[[The kind of projects we fund||El tipo de proyectos que financiamos]]</h2>\n  <p class="lead">[[Dated houses bought right, rebuilt inside and out, and finished to sell or rent.||Casas anticuadas bien compradas, renovadas por dentro y por fuera, y terminadas para vender o rentar.]]</p></div>\n  <article class="proj">\n    <div class="proj-g land"><img class="big" src="@@A@@photos/projects/hawthorne-1.jpg" alt="[[Renovated ranch house at sunset||Casa remodelada al atardecer]]" loading="lazy"><img src="@@A@@photos/projects/hawthorne-2.jpg" alt="[[New living room with plank flooring||Sala nueva con piso de tablón]]" loading="lazy"><img src="@@A@@photos/projects/hawthorne-5.jpg" alt="[[Bathroom with marble-look tile and lit mirror||Baño con azulejo tipo mármol y espejo iluminado]]" loading="lazy"><img src="@@A@@photos/projects/hawthorne-3.jpg" alt="[[Bedroom with new carpet and windows||Recámara con alfombra y ventanas nuevas]]" loading="lazy"><img src="@@A@@photos/projects/hawthorne-4.jpg" alt="[[Second bedroom with ceiling fan||Segunda recámara con ventilador]]" loading="lazy"></div>\n    <div class="proj-c"><h3>Independence, MO</h3><span>[[3 bed · 2 bath · 1,025 sq ft · Full renovation||3 recámaras · 2 baños · 1,025 pies² · Renovación completa]]</span></div>\n  </article>\n  <article class="proj">\n    <div class="proj-g port"><img src="@@A@@photos/projects/n37th-2.jpg" alt="[[Renovated house exterior with new siding||Exterior remodelado con revestimiento nuevo]]" loading="lazy"><img src="@@A@@photos/projects/n37th-5.jpg" alt="[[New kitchen with white cabinets and stainless appliances||Cocina nueva con gabinetes blancos y electrodomésticos de acero]]" loading="lazy"><img src="@@A@@photos/projects/n37th-3.jpg" alt="[[Bathroom with marble-look tile||Baño con azulejo tipo mármol]]" loading="lazy"><img src="@@A@@photos/projects/n37th-4.jpg" alt="[[Second bathroom with walk-in shower||Segundo baño con regadera]]" loading="lazy"><img src="@@A@@photos/projects/n37th-1.jpg" alt="[[Front yard view of the finished house||Vista del frente de la casa terminada]]" loading="lazy"></div>\n    <div class="proj-c"><h3>Kansas City, KS</h3><span>[[3 bed · 2 bath · 1,119 sq ft · Full renovation||3 recámaras · 2 baños · 1,119 pies² · Renovación completa]]</span></div>\n  </article>\n</div></section>\n'


def p_flip():
    form = lead_form("Fix & flip page", "ff", "[[Send a flip||Envíe un flip]]", "[[Free ARV review||Revisión de ARV gratis]]", "[[Get my terms||Obtener mis términos]]", "Investor lending — Fix & Flip")
    fq = faq([
        ("[[How much can I borrow?||¿Cuánto puedo pedir prestado?]]", "[[Up to 65% of the after repair value, covering up to 100% of your cost and up to 100% of the rehab budget. If the deal needs more than that, you bring the difference to closing. The calculator above shows it for your numbers.||Hasta 65% del valor después de reparar, cubriendo hasta 100% de su costo y hasta 100% del presupuesto de obra. Si el proyecto necesita más, usted aporta la diferencia al cierre. La calculadora de arriba lo muestra con sus números.]]"),
        ("[[How do rehab draws work?||¿Cómo funcionan los desembolsos de obra?]]", "[[Your rehab budget is set aside at closing. Finish a phase, a quick inspection verifies it, and that phase's money is released. You never front the whole rehab.||Su presupuesto de obra se aparta al cierre. Termine una etapa, una inspección rápida la verifica y se libera el dinero de esa etapa. Usted nunca adelanta toda la remodelación.]]"),
        ("[[Can I close in my LLC?||¿Puedo cerrar con mi LLC?]]", "[[Yes. Loans are made to LLCs and other business entities.||Sí. Los préstamos se hacen a LLC y otras entidades de negocio.]]"),
        ("[[What if I decide to keep the house?||¿Y si decido quedarme con la casa?]]", "[[Finish the rehab on the flip loan, then pay it off by refinancing into a long-term rental loan. We work with preferred partners for that and can refer you. Tell us early so the timing works.||Termine la remodelación con el préstamo de flip y luego liquídelo refinanciando a un préstamo de renta de largo plazo. Para eso trabajamos con socios preferidos y podemos referirlo. Avísenos pronto para que los tiempos funcionen.]]"),
        ("[[What happens if the rehab runs long?||¿Qué pasa si la obra se alarga?]]", "[[The loan starts with a 6-month term. If you need more time, a 3-month extension is $900 and a 6-month extension is $1,500. Tell us early.||El préstamo inicia con un plazo de 6 meses. Si necesita más tiempo, una extensión de 3 meses cuesta $900 y una de 6 meses $1,500. Avísenos pronto.]]"),
    ])
    return subhero("[[Fix &amp; flip loans||Préstamos fix &amp; flip]]", "flip", "[[Fix and flip loans with the rates and fees in the open||Préstamos fix &amp; flip con tasas y cargos a la vista]]",
                   "[[One loan for the purchase and the rehab: up to 65% of ARV and up to 100% of the rehab budget, 6 months, interest only. No W-2s or tax returns.||Un préstamo para la compra y la remodelación: hasta 65% del ARV y hasta 100% del presupuesto de obra, 6 meses, solo intereses. Sin W-2 ni declaraciones de impuestos.]]",
                   APPLY_BTN + '<a class="btn ghost" href="#program-calculator">[[Run the numbers||Haga los números]]</a>') + FLIP_PROGRAM.replace("%(pt)s", PHONE_T).replace("%(pd)s", PHONE_D) + """
<section><div class="wrap">
  <div class="shead"><span class="eyebrow">[[How it works||Cómo funciona]]</span><h2>[[Four parts to every flip loan||Cuatro partes de cada préstamo de flip]]</h2></div>
  <div class="steps">
    <div class="step"><span class="num">01 · [[THE DEAL||EL PROYECTO]]</span><h3>[[We underwrite the asset||Evaluamos el activo]]</h3><p>[[Purchase price, rehab budget and ARV, set by what renovated homes near yours actually sold for.||Precio de compra, presupuesto de obra y ARV, según lo que realmente se vendieron casas remodeladas cerca de la suya.]]</p></div>
    <div class="step"><span class="num">02 · [[THE SCOPE||EL ALCANCE]]</span><h3>[[Your scope sets your ARV||Su alcance define su ARV]]</h3><p>[[A line-item plan lets us comp your house against homes finished to the same standard.||Un plan por partidas nos permite comparar su casa con otras terminadas al mismo nivel.]]</p></div>
    <div class="step"><span class="num">03 · [[THE DRAWS||LOS DESEMBOLSOS]]</span><h3>[[Rehab funded in stages||Obra fondeada por etapas]]</h3><p>[[Finish a phase, pass a quick inspection, get the next draw. Crews keep moving.||Termine una etapa, pase una inspección rápida y reciba el siguiente desembolso. La cuadrilla no se detiene.]]</p></div>
    <div class="step"><span class="num">04 · [[THE EXIT||LA SALIDA]]</span><h3>[[Sell it or hold it||Véndala o consérvela]]</h3><p>[[Interest-only during the project. Pay off by selling, or by refinancing into long-term financing.||Solo intereses durante la obra. Liquide al vender, o al refinanciar a un financiamiento de largo plazo.]]</p></div>
  </div>
</div></section>

<section><div class="wrap split">
  <div>
    <span class="eyebrow">[[What to send||Qué enviar]]</span>
    <h2 style="margin:14px 0 24px">[[Send these and we return your ARV in 24 to 48 hours||Envíe esto y le devolvemos su ARV en 24 a 48 horas]]</h2>
    <ul class="check">
      <li><b>[[Purchase contract||Contrato de compra]]</b><span>[[Or the address and your offer price.||O la dirección y su precio de oferta.]]</span></li>
      <li><b>[[Scope of work with costs||Alcance de obra con costos]]</b><span>[[Line items, not one lump number.||Por partidas, no un solo número.]]</span></li>
      <li><b>[[Your ARV and the comps behind it||Su ARV y los comparables]]</b><span>[[We verify it free.||Lo verificamos gratis.]]</span></li>
      <li><b>[[Entity documents and insurance||Documentos de la entidad y seguro]]</b><span>[[Articles, operating agreement, EIN, builder's risk or hazard policy.||Acta constitutiva, acuerdo operativo, EIN, póliza de riesgo de obra.]]</span></li>
      <li><b>[[Your exit||Su salida]]</b><span>[[Sell or refinance, and roughly when.||Venta o refinanciamiento, y más o menos cuándo.]]</span></li>
    </ul>
    <p class="muted" style="margin-top:22px">[[No W-2s. No tax returns. Investment property only.||Sin W-2. Sin declaraciones de impuestos. Solo propiedades de inversión.]]</p>
  </div>
  %(form)s
</div></section>

<section class="paper"><div class="wrap"><div class="shead"><span class="eyebrow">[[Questions||Preguntas]]</span><h2>[[Fix and flip loan questions||Preguntas sobre préstamos fix &amp; flip]]</h2></div>%(faq)s</div></section>
%(band)s""" % dict(form=form, faq=fq, band=band())


DSCR_CALC = """
<div class="calc" id="dscr">
  <div class="in">
    <h3>[[DSCR check||Revisión DSCR]]</h3>
    <div class="note">[[The rates in the table are examples for the math, not a quote.||Las tasas de la tabla son ejemplos para el cálculo, no una cotización.]]</div>
    <label for="dr-loan">[[Loan amount ($)||Monto del préstamo ($)]]<input id="dr-loan" inputmode="numeric" value="160000"></label>
    <label for="dr-rent">[[Monthly rent ($)||Renta mensual ($)]]<input id="dr-rent" inputmode="numeric" value="1750"></label>
    <label for="dr-ti">[[Taxes + insurance per month ($)||Impuestos + seguro al mes ($)]]<input id="dr-ti" inputmode="numeric" value="290"></label>
    <p class="fine">[[30-year amortization. DSCR = rent ÷ (principal, interest, taxes, insurance).||Amortización a 30 años. DSCR = renta ÷ (capital, interés, impuestos, seguro).]]</p>
  </div>
  <div class="out">
    <div class="tablewrap"><table style="min-width:420px"><thead><tr><th>[[Rate||Tasa]]</th><th>P&amp;I</th><th>PITI</th><th>DSCR</th><th></th></tr></thead><tbody id="dr-body"></tbody></table></div>
  </div>
</div>"""


def p_dscr():
    form = lead_form("DSCR page", "ds", "[[Send a rental||Envíe una renta]]", "DSCR", "[[Get my terms||Obtener mis términos]]", "Investor lending — DSCR")
    fq = faq([
        ("[[What DSCR do I need?||¿Qué DSCR necesito?]]", "[[At 1.0 the rent covers the full payment. Stronger coverage earns better terms. We look at each property on its own numbers.||En 1.0 la renta cubre el pago completo. Una mejor cobertura obtiene mejores términos. Vemos cada propiedad con sus propios números.]]"),
        ("[[Do you verify my personal income?||¿Verifican mis ingresos personales?]]", "[[No. The property's rent qualifies the loan, which is why DSCR works for self-employed and full-time investors.||No. La renta de la propiedad califica el préstamo, por eso DSCR funciona para inversionistas independientes y de tiempo completo.]]"),
        ("[[Can my LLC be the borrower?||¿Mi LLC puede ser el prestatario?]]", "[[Yes. The loan is made directly to your LLC.||Sí. El préstamo se hace directamente a su LLC.]]"),
        ("[[Is this for purchases or refinances?||¿Es para compras o refinanciamientos?]]", "[[Both. Buy a rental, or refinance a flip you finished and want to keep.||Ambos. Compre una renta, o refinancie un flip que terminó y quiere conservar.]]"),
        ("[[The house is vacant. How do you count rent?||La casa está vacía. ¿Cómo cuentan la renta?]]", "[[With market-rent support for the property in place of a lease.||Con un sustento de renta de mercado para la propiedad en lugar de un contrato.]]"),
    ])
    return subhero("[[DSCR rental loans||Préstamos DSCR para rentas]]", "rent", "[[DSCR rental loans: the property qualifies, not your W-2||Préstamos DSCR: califica la propiedad, no su W-2]]",
                   "[[Long-term financing for rentals, approved on whether the rent covers the payment. Built for buy-and-hold and BRRRR investors.||Financiamiento a largo plazo para rentas, aprobado según si la renta cubre el pago. Hecho para inversionistas de compra y retención y BRRRR.]]",
                   APPLY_BTN + '<a class="btn ghost" href="#dscr">[[Check my DSCR||Revisar mi DSCR]]</a>') + """
<section><div class="wrap split even">
  <div>
    <span class="eyebrow">[[The one ratio||La única razón]]</span>
    <h2 style="margin:14px 0 18px">[[Rent divided by payment||Renta dividida entre el pago]]</h2>
    <p class="lead">[[DSCR stands for debt service coverage ratio. Divide the monthly rent by the full monthly payment. At or above 1.0 the property pays for itself, and that is what the loan is based on.||DSCR significa razón de cobertura del servicio de deuda. Divida la renta mensual entre el pago mensual completo. En 1.0 o más la propiedad se paga sola, y en eso se basa el préstamo.]]</p>
  </div>
  <div class="formula">
    <div class="frac"><span>[[Monthly rent||Renta mensual]]</span><span>[[Principal + interest + taxes + insurance||Capital + interés + impuestos + seguro]]</span></div>
    <div class="eq">$1,750 ÷ $1,390 = <b>1.26</b> · [[example||ejemplo]]</div>
  </div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="tiers">
    <div class="tiers-h"><span class="eyebrow">[[Leverage||Apalancamiento]]</span><p>[[DSCR loans are available at three leverage levels. Which one fits depends on the property, how well the rent covers the payment, and the borrower.||Los préstamos DSCR están disponibles en tres niveles de apalancamiento. Cuál aplica depende de la propiedad, de qué tan bien la renta cubre el pago y del prestatario.]]</p></div>
    <div class="tier"><b>65%%</b><span>[[of the property's value||del valor de la propiedad]]</span></div>
    <div class="tier"><b>75%%</b><span>[[of the property's value||del valor de la propiedad]]</span></div>
    <div class="tier"><b>80%%</b><span>[[of the property's value||del valor de la propiedad]]</span></div>
  </div>
</div></section>

<section class="paper"><div class="wrap">
  <div class="shead"><span class="eyebrow">[[Try it||Pruébelo]]</span><h2>[[DSCR calculator: does your rental cover its payment?||Calculadora DSCR: ¿su renta cubre el pago?]]</h2></div>
  %(calc)s
</div></section>

<section><div class="wrap">
  <div class="grid g3">
    <article class="card"><span class="num">[[WHO IT'S FOR||PARA QUIÉN]]</span><h3>[[Portfolio builders||Quien construye portafolio]]</h3><p>[[Buy-and-hold and BRRRR investors, self-employed borrowers and full-time investors whose tax returns do not tell the story.||Inversionistas de compra y retención y BRRRR, independientes e inversionistas de tiempo completo cuyas declaraciones no cuentan la historia.]]</p></article>
    <article class="card feature"><span class="num" style="color:#fff">[[THE PAIRING||LA COMBINACIÓN]]</span><h3>[[Flip loan in, DSCR loan out||Entra con flip, sale con DSCR]]</h3><p>[[Buy and renovate on a short-term flip loan, then refinance into a DSCR loan and keep the house. One team for the whole cycle.||Compre y remodele con un préstamo de flip de corto plazo, luego refinancie a DSCR y conserve la casa. Un solo equipo para todo el ciclo.]]</p></article>
    <article class="card"><span class="num">[[DOCUMENTS||DOCUMENTOS]]</span><h3>[[A short list||Una lista corta]]</h3><ul><li>[[Lease or market-rent support||Contrato o sustento de renta de mercado]]</li><li>[[Entity documents||Documentos de la entidad]]</li><li>[[Insurance||Seguro]]</li></ul></article>
  </div>
</div></section>

<section class="paper"><div class="wrap split">
  <div><div class="shead"><span class="eyebrow">[[Questions||Preguntas]]</span><h2>[[DSCR loan questions||Preguntas sobre DSCR]]</h2></div>%(faq)s</div>
  %(form)s
</div></section>
%(band)s""" % dict(calc=DSCR_CALC, faq=fq, form=form, band=band())


def TIMELAPSE():
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site", "assets", "video", "timelapse.mp4")
    if not os.path.exists(f):
        return ""
    return """
<section id="timelapse"><div class="wrap">
  <div class="shead"><span class="eyebrow">[[From dirt to done||De la tierra a la casa terminada]]</span><h2>[[A ground-up build, start to finish||Una obra nueva, de principio a fin]]</h2>
  <p class="lead">[[Lot, foundation, framing, roof, exterior, finishes. Construction money follows the same order: each stage is funded as the work is verified.||Terreno, cimentación, estructura, techo, exterior, acabados. El dinero de construcción sigue el mismo orden: cada etapa se fondea al verificar el trabajo.]]</p></div>
  <figure class="tl">
    <video class="tl-vid" autoplay muted loop playsinline preload="metadata" poster="@@A@@video/timelapse.jpg" aria-label="[[Time-lapse of a house being built from an empty lot||Time-lapse de una casa construida desde un terreno vacío]]"><source src="@@A@@video/timelapse.mp4" type="video/mp4"></video>
    <button class="tl-btn" type="button" aria-pressed="false">[[Pause||Pausar]]</button>
    <ol class="tl-steps"><li>[[Lot||Terreno]]</li><li>[[Foundation||Cimentación]]</li><li>[[Framing||Estructura]]</li><li>[[Roof||Techo]]</li><li>[[Exterior||Exterior]]</li><li>[[Finished||Terminada]]</li></ol>
    <figcaption>[[Illustrative time-lapse. It does not show a specific ASAP Lending project.||Time-lapse ilustrativo. No muestra un proyecto específico de ASAP Lending.]]</figcaption>
  </figure>
</div></section>"""

def p_construction():
    form = lead_form("Construction page", "cn", "[[Fund a build||Financie una obra]]", "[[Draw-funded||Por etapas]]", "[[Get my terms||Obtener mis términos]]", "Investor lending — Construction")
    fq = faq([
        ("[[How is the budget released?||¿Cómo se libera el presupuesto?]]", "[[In stages. Money is released as completed work is verified. The schedule for your project is written into your terms.||Por etapas. El dinero se libera al verificar el trabajo terminado. El calendario de su proyecto queda escrito en sus términos.]]"),
        ("[[Do you fund ground-up construction in every state?||¿Financian obra nueva en todos los estados?]]", "[[New construction depends on the borrower and the state. Send an application with the property and borrower information and we will tell you where it stands.||La obra nueva depende del prestatario y del estado. Envíe una solicitud con los datos de la propiedad y del prestatario y le diremos en qué situación está.]]"),
        ("[[Do you finance the lot?||¿Financian el terreno?]]", "[[We are open to looking at it. Include the lot in your application and we will tell you what we can do.||Estamos abiertos a revisarlo. Incluya el terreno en su solicitud y le diremos qué podemos hacer.]]"),
        ("[[What counts as heavy rehab?||¿Qué es una remodelación mayor?]]", "[[Projects that go past cosmetics: structural work, additions, full mechanical replacement or a gut renovation.||Proyectos que van más allá de lo cosmético: trabajo estructural, ampliaciones, reemplazo completo de instalaciones o una renovación total.]]"),
        ("[[Do I need building experience?||¿Necesito experiencia construyendo?]]", "[[It depends on the borrower and the project. Tell us about your experience and who is building, and we will tell you where the deal stands.||Depende del prestatario y del proyecto. Cuéntenos su experiencia y quién construye, y le diremos en qué situación está el proyecto.]]"),
    ])
    rows = [("[[Foundation||Cimentación]]", 100, "[[Released||Liberado]]", "done"), ("[[Framing + roof||Estructura + techo]]", 100, "[[Released||Liberado]]", "done"),
            ("[[Mechanicals||Instalaciones]]", 70, "[[Inspection booked||Inspección agendada]]", ""), ("[[Drywall + finishes||Tablaroca + acabados]]", 0, "[[Next||Siguiente]]", ""),
            ("[[Final + CO||Final + ocupación]]", 0, "[[Pending||Pendiente]]", "")]
    draws = "".join('<div class="draw"><span>%s</span><span class="bar"><i style="width:%d%%"></i></span><span class="st %s">%s</span></div>' % r for r in [(a, b, d, c) for a, b, c, d in rows])
    return subhero("[[Construction loans||Préstamos de construcción]]", "build", "[[Construction and heavy-rehab loans, reviewed deal by deal||Préstamos de construcción y remodelación mayor, revisados caso por caso]]",
                   "[[Heavy rehab and ground-up builds, funded in stages against completed work. Whether we can fund a new build depends on the borrower and the state, so the first step is a short application with the property and borrower information.||Remodelación mayor y obra nueva, fondeadas por etapas contra trabajo terminado. Que podamos financiar una obra nueva depende del prestatario y del estado, así que el primer paso es una solicitud corta con los datos de la propiedad y del prestatario.]]",
                   APPLY_BTN + CALC_BTN) + TIMELAPSE() + """
<section class="ink"><div class="wrap split even">
  <div>
    <span class="eyebrow">[[How stage funding works||Cómo funciona el fondeo por etapas]]</span>
    <h2 style="margin:14px 0 18px">[[Money is released as the work is verified||El dinero se libera al verificar el avance]]</h2>
    <p class="lead">[[Construction and rehab budgets are paid out in stages, not all at once. The schedule for your project is set with you and written into your terms. The chart is an illustration, not a fixed schedule.||Los presupuestos de construcción y remodelación se pagan por etapas, no de una sola vez. El calendario de su proyecto se define con usted y queda escrito en sus términos. La gráfica es ilustrativa, no un calendario fijo.]]</p>
  </div>
  <div><p class="mono muted" style="font-size:12px;letter-spacing:.08em;margin-bottom:14px">[[EXAMPLE PROJECT · WEEK 11||PROYECTO DE EJEMPLO · SEMANA 11]]</p><div class="draws">%(draws)s</div></div>
</div></section>

<section><div class="wrap split">
  <div>
    <span class="eyebrow">[[What to send||Qué enviar]]</span>
    <h2 style="margin:14px 0 24px">[[Start with the property and the borrower||Empiece con la propiedad y el prestatario]]</h2>
    <p class="lead" style="margin-bottom:24px">[[The application is all we need to begin. If you have any of these, they help us answer faster.||La solicitud es todo lo que necesitamos para empezar. Si tiene algo de esto, nos ayuda a responder más rápido.]]</p>
    <ul class="check">
      <li><b>[[Plans and permit status||Planos y estado del permiso]]</b><span>[[Drawings, plus where the permit stands.||Planos, y en qué va el permiso.]]</span></li>
      <li><b>[[Line-item budget||Presupuesto por partidas]]</b><span>[[By phase, with contractor bids where you have them.||Por etapa, con cotizaciones de contratistas si las tiene.]]</span></li>
      <li><b>[[Who is building||Quién construye]]</b><span>[[Builder or general contractor, license and recent projects.||Constructor o contratista general, licencia y proyectos recientes.]]</span></li>
      <li><b>[[Lot||Terreno]]</b><span>[[Owned, under contract or part of this loan.||Propio, bajo contrato o parte de este préstamo.]]</span></li>
      <li><b>[[Finished value and exit||Valor terminado y salida]]</b><span>[[Sell on completion or refinance and hold.||Vender al terminar o refinanciar y conservar.]]</span></li>
    </ul>
  </div>
  %(form)s
</div></section>

<section class="paper"><div class="wrap"><div class="shead"><span class="eyebrow">[[Questions||Preguntas]]</span><h2>[[Construction loan questions||Preguntas sobre préstamos de construcción]]</h2></div>%(faq)s</div></section>
%(band)s""" % dict(draws=draws, form=form, faq=fq, band=band())


def p_hard():
    fq = faq([
        ("[[Is hard money a last resort?||¿El dinero privado es un último recurso?]]", "[[No. Experienced investors choose it because speed and certainty win deals. A seller will often take a lower price from a buyer who can close in days.||No. Los inversionistas con experiencia lo eligen porque la rapidez y la certeza ganan negocios. Un vendedor muchas veces acepta un precio menor de quien puede cerrar en días.]]"),
        ("[[Why do you always ask about my exit?||¿Por qué siempre preguntan por mi salida?]]", "[[Because the exit is how the loan gets repaid. If you cannot say whether you will sell or refinance, and roughly when, the deal is not ready to fund.||Porque la salida es como se paga el préstamo. Si no puede decir si va a vender o refinanciar, y más o menos cuándo, el proyecto no está listo para fondearse.]]"),
        ("[[How do you decide the ARV?||¿Cómo determinan el ARV?]]", "[[From recent sales of renovated homes near the property, finished to the standard your scope of work describes.||Con ventas recientes de casas remodeladas cerca de la propiedad, terminadas al nivel que describe su alcance de obra.]]"),
        ("[[What property types do you finance?||¿Qué tipos de propiedad financian?]]", "[[Non-owner-occupied investment property. Our fix and flip program covers residential property of 1 to 4 units. Light commercial is reviewed case by case.||Propiedades de inversión no ocupadas por el dueño. Nuestro programa fix &amp; flip cubre propiedad residencial de 1 a 4 unidades. El comercial ligero se revisa caso por caso.]]"),
        ("[[Is hard money more expensive than a bank loan?||¿El dinero privado es más caro que un banco?]]", "[[Per month, yes. You are paying for speed, flexibility and a loan on a house a bank would not touch in its current condition. The question is what the deal earns after the cost of capital, which is what our calculator shows. Our fix and flip rates and fees are published on the fix and flip page.||Por mes, sí. Usted paga por rapidez, flexibilidad y un préstamo sobre una casa que un banco no tocaría en su condición actual. La pregunta es cuánto gana el proyecto después del costo del capital, y eso muestra nuestra calculadora. Nuestras tasas y cargos de fix &amp; flip están publicados en la página de fix &amp; flip.]]"),
    ])
    return subhero("[[Hard money loans||Préstamos de dinero privado]]", "money", "[[Hard money loans, explained by people who use them||Dinero privado (hard money), explicado por quienes lo usan]]",
                   "[[Hard money is a short-term loan secured by real estate and approved on the property and the plan. The name comes from the hard asset behind it. It has nothing to do with being hard to get.||El dinero privado, o hard money, es un préstamo de corto plazo garantizado con bienes raíces y aprobado según la propiedad y el plan. El nombre viene del activo tangible que lo respalda, no de que sea difícil de obtener.]]",
                   APPLY_BTN + CALC_BTN) + """
<section><div class="wrap">
  <div class="grid g4">
    <article class="card"><span class="num">01</span><h3>[[Asset-based||Basado en el activo]]</h3><p>[[The property is the collateral and the main reason for the approval.||La propiedad es la garantía y la razón principal de la aprobación.]]</p></article>
    <article class="card"><span class="num">02</span><h3>[[Short-term||Corto plazo]]</h3><p>[[Months, sized to the project. Not a 30-year mortgage.||Meses, según el proyecto. No es una hipoteca a 30 años.]]</p></article>
    <article class="card"><span class="num">03</span><h3>[[Fast||Rápido]]</h3><p>[[No bank underwriting queue. Clean deals close in days.||Sin fila de evaluación bancaria. Los proyectos limpios cierran en días.]]</p></article>
    <article class="card"><span class="num">04</span><h3>[[Built for investors||Para inversionistas]]</h3><p>[[LLC borrowers, houses that need work, no owner-occupancy rules.||Prestatarios LLC, casas que necesitan obra, sin reglas de ocupación.]]</p></article>
  </div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="tiers">
    <div class="tiers-h"><span class="eyebrow">[[What it costs with ASAP||Cuánto cuesta con ASAP]]</span><p>[[Our fix and flip loan is a hard money loan with the pricing published: 6 months, interest only, up to 65%% of ARV. <a class="tlink" href="fix-and-flip.html#fees">See every fee</a>||Nuestro préstamo fix &amp; flip es un préstamo de dinero privado con el precio publicado: 6 meses, solo intereses, hasta 65%% del ARV. <a class="tlink" href="fix-and-flip.html#fees">Vea cada cargo</a>]]</p></div>
    <div class="tier"><b>18%%</b><span>[[with 0 lender points||con 0 puntos del prestamista]]</span></div>
    <div class="tier"><b>11%%</b><span>[[with 4 lender points||con 4 puntos del prestamista]]</span></div>
    <div class="tier"><b>1 – 2.5</b><span>[[points, ASAP broker fee||puntos, honorario de ASAP]]</span></div>
  </div>
</div></section>

<section style="padding-top:0" id="disclosure"><div class="wrap">
  <div class="shead"><span class="eyebrow">[[Loan terms and costs||Términos y costos del préstamo]]</span><h2>[[What a loan costs, in plain numbers||Lo que cuesta un préstamo, en números claros]]</h2></div>
  <div class="tablewrap"><table>
    <tbody>
      <tr><th>[[Loan type||Tipo de préstamo]]</th><td>[[Business-purpose loan to real estate investors, secured by non-owner-occupied property of 1 to 4 units. Not a personal or consumer loan.||Préstamo con fines comerciales para inversionistas, garantizado con propiedad no ocupada por el dueño de 1 a 4 unidades. No es un préstamo personal ni de consumo.]]</td></tr>
      <tr><th>[[Interest rate||Tasa de interés]]</th><td>[[11%% a year with 4 lender points, or 18%% a year with 0 lender points. Interest only.||11%% anual con 4 puntos del prestamista, o 18%% anual con 0 puntos del prestamista. Solo intereses.]]</td></tr>
      <tr><th>[[Repayment period||Plazo de pago]]</th><td>[[6 months. Extensions of 3 months ($900) or 6 months ($1,500) are available. One month of interest is the minimum.||6 meses. Hay extensiones de 3 meses ($900) o 6 meses ($1,500). El mínimo es un mes de intereses.]]</td></tr>
      <tr><th>[[Fees||Cargos]]</th><td>[[Lender administration fee of $750 at closing and $750 at payoff. Draw fee of $250, which covers 5 draws. ASAP broker fee of 2.5 points of the purchase price on a first loan, 1.5 on the next, then 1 point.||Cargo administrativo del prestamista de $750 al cierre y $750 al liquidar. Cargo por desembolsos de $250, que cubre 5 desembolsos. Honorario de ASAP de 2.5 puntos del precio de compra en el primer préstamo, 1.5 en el siguiente y luego 1 punto.]]</td></tr>
      <tr><th>[[Example||Ejemplo]]</th><td>[[A first-time borrower buys a house for $100,000 with a $40,000 rehab and an after-repair value of $220,000. The loan is $140,000. At 11%% with 4 points, interest is $1,283 a month, or $7,700 over 6 months. Lender points are $5,600, administration fees are $1,500 and the ASAP broker fee is $2,500. Total cost of the loan over 6 months is $17,300, about 24.7%% of the loan amount on a yearly basis. At 18%% with 0 points the same loan costs $16,600 over 6 months, about 23.7%% on a yearly basis.||Un prestatario nuevo compra una casa en $100,000 con $40,000 de obra y un valor después de reparaciones de $220,000. El préstamo es de $140,000. Al 11%% con 4 puntos, el interés es de $1,283 al mes, o $7,700 en 6 meses. Los puntos del prestamista son $5,600, los cargos administrativos $1,500 y el honorario de ASAP $2,500. El costo total del préstamo en 6 meses es de $17,300, cerca del 24.7%% del monto del préstamo en términos anuales. Al 18%% con 0 puntos el mismo préstamo cuesta $16,600 en 6 meses, cerca del 23.7%% en términos anuales.]]</td></tr>
    </tbody></table></div>
  <p style="margin-top:14px;font-size:.92em">[[The example assumes the full loan is outstanding for all 6 months. It leaves out the draw fee, title and closing costs, and insurance. ASAP Lending is a broker; the lender makes the lending decision and funds the loan. Your term sheet shows your exact numbers.||El ejemplo supone que todo el préstamo está vigente los 6 meses. No incluye el cargo por desembolsos, los costos de título y cierre ni el seguro. ASAP Lending es un bróker; el prestamista toma la decisión y fondea el préstamo. Su hoja de términos muestra sus números exactos.]] <a href="fix-and-flip.html#fees">[[Full fee table||Tabla completa de cargos]]</a></p>
</div></section>

<section class="paper"><div class="wrap">
  <div class="shead"><span class="eyebrow">[[Side by side||Lado a lado]]</span><h2>[[Hard money and a bank loan do different jobs||El dinero privado y el banco hacen trabajos distintos]]</h2></div>
  <div class="tablewrap"><table>
    <thead><tr><th></th><th class="us">[[Hard money||Dinero privado]]</th><th>[[Conventional bank loan||Préstamo bancario convencional]]</th></tr></thead>
    <tbody>
      <tr><th>[[Approved on||Se aprueba por]]</th><td>[[The property, the plan and the exit||La propiedad, el plan y la salida]]</td><td>[[Your income, tax returns and debt ratios||Sus ingresos, declaraciones y razones de deuda]]</td></tr>
      <tr><th>[[Timeline||Tiempo]]</th><td>[[Days||Días]]</td><td>[[Often 30 to 60 days||A menudo 30 a 60 días]]</td></tr>
      <tr><th>[[Property condition||Condición de la propiedad]]</th><td>[[Needs work is fine. That is the point.||Que necesite obra está bien. De eso se trata.]]</td><td>[[Usually must be livable||Normalmente debe ser habitable]]</td></tr>
      <tr><th>[[Rehab money||Dinero de obra]]</th><td>[[Included, released in draws||Incluido, por desembolsos]]</td><td>[[Usually not included||Normalmente no incluido]]</td></tr>
      <tr><th>[[Borrower||Prestatario]]</th><td>[[Your LLC||Su LLC]]</td><td>[[Usually you personally||Normalmente usted en lo personal]]</td></tr>
      <tr><th>[[Best for||Ideal para]]</th><td>[[Buying, fixing and getting out or refinancing||Comprar, arreglar y salir o refinanciar]]</td><td>[[Long-term holds on finished property||Retención a largo plazo de propiedad terminada]]</td></tr>
    </tbody></table></div>
</div></section>

<section><div class="wrap">
  <div class="shead"><span class="eyebrow">[[Who uses it||Quién lo usa]]</span><h2>[[The investors who use hard money loans||Los inversionistas que usan dinero privado]]</h2></div>
  <div class="grid g3">
    <article class="card"><h3>[[Fix-and-flippers||Flippers]]</h3><p>[[Buy below value, renovate, sell.||Compran por debajo del valor, remodelan y venden.]]</p><div class="more"><a class="tlink" href="fix-and-flip.html">[[Fix &amp; flip loans||Préstamos fix &amp; flip]] →</a></div></article>
    <article class="card"><h3>[[BRRRR and landlords||BRRRR y arrendadores]]</h3><p>[[Buy and rehab on short-term capital, then rent the house and refinance it long term. We can refer you to a preferred partner for that loan.||Compran y remodelan con capital de corto plazo, luego rentan la casa y la refinancian a largo plazo. Podemos referirlo a un socio preferido para ese préstamo.]]</p><div class="more"><a class="tlink" href="calculator.html#dscr">[[Check a rental||Revisar una renta]] →</a></div></article>
    <article class="card"><h3>[[Builders||Constructores]]</h3><p>[[Ground-up and gut renovations.||Obra nueva y renovaciones totales.]]</p><div class="more"><a class="tlink" href="construction.html">[[Construction loans||Préstamos de construcción]] →</a></div></article>
  </div>
</div></section>

<section class="ink" id="transactional"><div class="wrap split even">
  <div>
    <span class="eyebrow">[[For wholesalers||Para mayoristas]]</span>
    <h2 style="margin:14px 0 18px">[[Transactional funding for double closings||Fondeo transaccional para cierres dobles]]</h2>
    <p class="lead">[[When you are buying from a seller and reselling to your end buyer back to back, transactional funding covers the first closing until the second one pays it off.||Cuando usted compra a un vendedor y revende a su comprador final uno tras otro, el fondeo transaccional cubre el primer cierre hasta que el segundo lo liquida.]]</p>
    <p style="margin-top:24px"><a class="btn yellow arrow" href="apply.html">[[Submit a double close||Enviar un cierre doble]]</a></p>
  </div>
  <ul class="check">
    <li><b>[[A to B||A a B]]</b><span>[[The funding covers your purchase from the seller.||El fondeo cubre su compra al vendedor.]]</span></li>
    <li><b>[[B to C||B a C]]</b><span>[[Your end buyer closes and the funding is repaid from those proceeds.||Su comprador final cierra y el fondeo se paga con esos fondos.]]</span></li>
    <li><b>[[Clean and documented||Limpio y documentado]]</b><span>[[Both closings run through the title company.||Ambos cierres pasan por la compañía de títulos.]]</span></li>
    <li><b>[[Acquisition only||Solo adquisición]]</b><span>[[There is no rehab money in this product.||Este producto no incluye dinero de obra.]]</span></li>
  </ul>
</div></section>

<section><div class="wrap">
  <div class="shead"><span class="eyebrow">[[Glossary||Glosario]]</span><h2>[[The terms on your term sheet||Los términos de su hoja de términos]]</h2></div>
  <dl class="gloss">
    <div><dt>ARV</dt><dd>[[After-repair value. What the property should be worth once the work is done.||Valor después de reparaciones. Lo que debería valer la propiedad al terminar la obra.]]</dd></div>
    <div><dt>LTV / LTC</dt><dd>[[Loan-to-value and loan-to-cost. The ratios that cap how large the loan can be.||Préstamo a valor y préstamo a costo. Las razones que limitan el tamaño del préstamo.]]</dd></div>
    <div><dt>[[Rehab holdback||Retención de obra]]</dt><dd>[[Renovation money set aside at closing and released as work is completed.||Dinero de remodelación apartado al cierre y liberado conforme se termina el trabajo.]]</dd></div>
    <div><dt>[[Draw||Desembolso]]</dt><dd>[[A release of holdback funds after an inspection confirms the work.||Una liberación de fondos retenidos después de que una inspección confirma el trabajo.]]</dd></div>
    <div><dt>[[Points||Puntos]]</dt><dd>[[A fee stated as a percentage. One point is one percent. Lender points are figured on the loan amount; ASAP's broker fee is figured on the purchase price.||Una comisión expresada como porcentaje. Un punto es uno por ciento. Los puntos del prestamista se calculan sobre el monto del préstamo; el honorario de ASAP se calcula sobre el precio de compra.]]</dd></div>
    <div><dt>[[Interest-only||Solo intereses]]</dt><dd>[[You pay interest during the loan and the principal at payoff.||Usted paga intereses durante el préstamo y el capital al liquidar.]]</dd></div>
    <div><dt>[[Exit strategy||Estrategia de salida]]</dt><dd>[[How the loan gets repaid: sale or refinance.||Cómo se paga el préstamo: venta o refinanciamiento.]]</dd></div>
    <div><dt>BPO</dt><dd>[[Broker price opinion. A value estimate that can stand in for a full appraisal.||Opinión de valor de un corredor. Un estimado que puede sustituir un avalúo completo.]]</dd></div>
  </dl>
</div></section>

<section class="paper"><div class="wrap"><div class="shead"><span class="eyebrow">[[Questions||Preguntas]]</span><h2>[[Hard money questions||Preguntas sobre dinero privado]]</h2></div>%(faq)s</div></section>
%(band)s""" % dict(faq=fq, band='<section><div class="wrap"><div class="shead"><span class="eyebrow">[[Investor guides||Guías]]</span><h2>[[Answers before you apply||Respuestas antes de aplicar]]</h2></div><div class="grid g4 areas">' + guides_cards() + '</div></div></section>' + areas_block() + band())


def p_calc():
    return subhero("[[Calculators||Calculadoras]]", "", "[[Fix and flip deal calculators||Calculadoras para proyectos fix &amp; flip]]",
                   "[[Three quick tools for screening a deal. For the exact loan, cash at closing and fees on our fix and flip program, use the <a href='fix-and-flip.html#program-calculator'>program calculator</a>.||Tres herramientas rápidas para filtrar un proyecto. Para el préstamo exacto, el efectivo al cierre y los cargos de nuestro programa fix &amp; flip, use la <a href='fix-and-flip.html#program-calculator'>calculadora del programa</a>.]]") + """
<section id="flip"><div class="wrap">
  <div class="shead"><span class="eyebrow">A · [[Flip deal analyzer||Analizador de flip]]</span><h2>[[Fix and flip profit calculator||Calculadora de ganancia de un flip]]</h2></div>
  <div class="calc">
    <div class="in">
      <h3>[[Your deal||Su proyecto]]</h3>
      <div class="note">[[The rate and points start at our 11%% option with 4 lender points. Change them to 18 and 0 for the other option, or to the numbers on any term sheet you are comparing. Broker fee and admin fees are not included here.||La tasa y los puntos empiezan en nuestra opción de 11%% con 4 puntos del prestamista. Cámbielos a 18 y 0 para la otra opción, o a los números de cualquier hoja de términos que esté comparando. El honorario del bróker y los cargos administrativos no están incluidos aquí.]]</div>
      <div class="row">
        <label for="fc-buy">[[Purchase price ($)||Precio de compra ($)]]<input id="fc-buy" inputmode="numeric" value="118000"></label>
        <label for="fc-rehab">[[Rehab budget ($)||Presupuesto de obra ($)]]<input id="fc-rehab" inputmode="numeric" value="46500"></label>
      </div>
      <div class="row">
        <label for="fc-arv">[[After-repair value ($)||Valor después de reparaciones ($)]]<input id="fc-arv" inputmode="numeric" value="242000"></label>
        <label for="fc-mo">[[Months held||Meses de tenencia]]<input id="fc-mo" inputmode="numeric" value="6"></label>
      </div>
      <div class="row">
        <label for="fc-rate">[[Annual rate (%%)||Tasa anual (%%)]]<input id="fc-rate" inputmode="decimal" value="11"></label>
        <label for="fc-pts">[[Points and fees (%% of loan)||Puntos y comisiones (%% del préstamo)]]<input id="fc-pts" inputmode="decimal" value="4"></label>
      </div>
      <div class="row">
        <label for="fc-down">[[Your cash in (%% of total cost)||Su efectivo (%% del costo total)]]<input id="fc-down" inputmode="decimal" value="15"></label>
        <label for="fc-sell">[[Selling costs (%% of ARV)||Costos de venta (%% del ARV)]]<input id="fc-sell" inputmode="decimal" value="7"></label>
      </div>
    </div>
    <div class="out">
      <h3>[[The result||El resultado]]</h3>
      <div class="outgrid">
        <div class="o big" id="fc-netbox"><small>[[Projected profit||Ganancia proyectada]]</small><b id="fc-net">$0</b></div>
        <div class="o"><small>[[Loan amount||Monto del préstamo]]</small><b id="fc-loan">$0</b></div>
        <div class="o"><small>[[Your cash in||Su efectivo]]</small><b id="fc-cash">$0</b></div>
        <div class="o"><small>[[Points and fees||Puntos y comisiones]]</small><b id="fc-fee">$0</b></div>
        <div class="o"><small>[[Interest carry||Intereses]]</small><b id="fc-carry">$0</b></div>
        <div class="o"><small>[[Selling costs||Costos de venta]]</small><b id="fc-sc">$0</b></div>
        <div class="o"><small>[[Return on cash||Retorno sobre efectivo]]</small><b id="fc-roi">0%%</b></div>
      </div>
      <p style="margin-top:18px"><a class="btn wide arrow" href="apply.html">[[Get real terms for this deal||Obtener términos reales para este proyecto]]</a></p>
    </div>
  </div>
</div></section>

<section class="paper" id="offer"><div class="wrap">
  <div class="shead"><span class="eyebrow">B · [[Maximum offer||Oferta máxima]]</span><h2>[[Maximum offer calculator (the 70%% rule)||Calculadora de oferta máxima (la regla del 70%%)]]</h2>
  <p class="lead">[[A common investor rule of thumb: a share of ARV, minus repairs. Many flippers start at 70 percent and adjust for the market.||Una regla común entre inversionistas: un porcentaje del ARV, menos reparaciones. Muchos flippers empiezan en 70 por ciento y ajustan según el mercado.]]</p></div>
  <div class="calc">
    <div class="in">
      <div class="row">
        <label for="mo-arv">[[After-repair value ($)||Valor después de reparaciones ($)]]<input id="mo-arv" inputmode="numeric" value="242000"></label>
        <label for="mo-rep">[[Repairs ($)||Reparaciones ($)]]<input id="mo-rep" inputmode="numeric" value="46500"></label>
      </div>
      <div class="row">
        <label for="mo-pct">[[Rule (%% of ARV)||Regla (%% del ARV)]]<input id="mo-pct" inputmode="decimal" value="70"></label>
        <label for="mo-fee">[[Wholesale fee, if any ($)||Comisión de mayorista, si hay ($)]]<input id="mo-fee" inputmode="numeric" value="0"></label>
      </div>
    </div>
    <div class="out"><div class="outgrid"><div class="o big"><small>[[Maximum offer||Oferta máxima]]</small><b id="mo-out">$0</b></div></div>
      <p class="mono muted" id="mo-line" style="margin-top:14px;font-size:14px"></p>
      <p class="fine">[[A rule of thumb for screening deals. It is not a loan limit.||Una regla general para filtrar proyectos. No es un límite de préstamo.]]</p></div>
  </div>
</div></section>

<section id="rental-check"><div class="wrap">
  <div class="shead"><span class="eyebrow">C · [[Keeping it as a rental?||¿La va a conservar como renta?]]</span><h2>[[DSCR calculator: does the rent cover the payment?||Calculadora DSCR: ¿la renta cubre el pago?]]</h2>
  <p class="lead">[[A quick check that a rental pencils before you buy it. For the long-term loan itself, we work with preferred partners and can refer you.||Una revisión rápida de que una renta da los números antes de comprarla. Para el préstamo de largo plazo, trabajamos con socios preferidos y podemos referirlo.]]</p></div>
  %(calc)s
</div></section>
%(band)s""" % dict(calc=DSCR_CALC, band=band("[[Numbers work? Put the deal in front of us.||¿Los números funcionan? Preséntenos el proyecto.]]"))


def p_about():
    form = lead_form("Referral partner", "rp", "[[Become a referral partner||Sea socio de referidos]]", "[[Partners||Socios]]", "[[Talk to us||Hablemos]]", "Referral partner")
    return subhero("[[About||Nosotros]]", "", "[[Operators first. Lenders because investors needed one.||Primero operadores. Prestamistas porque los inversionistas lo necesitaban.]]",
                   "[[ASAP Lending was founded in Kansas City by Carlos Barragan, an investor and builder who buys, renovates and builds homes in the metro. The company finances the kind of projects its own principals take on.||ASAP Lending fue fundada en Kansas City por Carlos Barragan, inversionista y constructor que compra, remodela y construye casas en el área. La empresa financia el tipo de proyectos que sus propios socios realizan.]]") + """
<section><div class="wrap">
  <div class="shead"><span class="eyebrow">[[How we work||Cómo trabajamos]]</span><h2>[[Structure. Transparency. Execution.||Estructura. Transparencia. Ejecución.]]</h2></div>
  <div class="grid g3">
    <article class="card"><span class="num">01</span><h3>[[Structure||Estructura]]</h3><p>[[First-position loans on investment property, documented clearly and closed at a title company with title insurance.||Préstamos en primera posición sobre propiedades de inversión, documentados con claridad y cerrados en compañía de títulos con seguro de título.]]</p></article>
    <article class="card"><span class="num">02</span><h3>[[Transparency||Transparencia]]</h3><p>[[You see your costs in writing before you commit. We tell you who we are and what our role is in your loan.||Usted ve sus costos por escrito antes de comprometerse. Le decimos quiénes somos y cuál es nuestro papel en su préstamo.]]</p></article>
    <article class="card"><span class="num">03</span><h3>[[Execution||Ejecución]]</h3><p>[[We do not promise approvals before underwriting, and we do what the term sheet says once it is issued.||No prometemos aprobaciones antes de evaluar, y cumplimos lo que dice la hoja de términos una vez emitida.]]</p></article>
  </div>
</div></section>

<section class="paper"><div class="wrap split even">
  <div>
    <span class="eyebrow">[[What we finance||Qué financiamos]]</span>
    <h2 style="margin:14px 0 22px">[[Investment property, for business purposes||Propiedades de inversión, con fines comerciales]]</h2>
    <ul class="check">
      <li><b>[[Fix and flip||Fix &amp; flip]]</b><span>[[Purchase plus rehab.||Compra más remodelación.]]</span></li>
      <li><b>[[Construction||Construcción]]</b><span>[[Heavy rehab, and ground-up builds depending on borrower and state.||Remodelación mayor, y obra nueva según el prestatario y el estado.]]</span></li>
      <li><b>[[Double closings||Cierres dobles]]</b><span>[[Transactional funding for wholesalers.||Fondeo transaccional para mayoristas.]]</span></li>
    </ul>
  </div>
  <div>
    <span class="eyebrow">[[What we do not finance||Qué no financiamos]]</span>
    <h2 style="margin:14px 0 22px">[[Being clear saves everyone time||Ser claros ahorra tiempo a todos]]</h2>
    <div class="prose">
      <p>[[We do not lend on a home you live in or plan to live in. We do not make personal or consumer loans.||No prestamos sobre una casa donde usted vive o piensa vivir. No hacemos préstamos personales ni de consumo.]]</p>
      <p>[[Every loan is underwritten before it is approved. Nothing on this site is a commitment to lend.||Cada préstamo se evalúa antes de aprobarse. Nada en este sitio es un compromiso de préstamo.]]</p>
    </div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="shead"><span class="eyebrow">[[Where we work||Dónde trabajamos]]</span><h2>[[Six states, one office||Seis estados, una oficina]]</h2>
  <p class="lead">[[Visit or mail us at %(street)s, %(city)s.||Visítenos o escríbanos a %(street)s, %(city)s.]]</p></div>
  %(states)s
</div></section>

<section class="paper" id="partners"><div class="wrap split">
  <div>
    <span class="eyebrow">[[Referral partners||Socios de referidos]]</span>
    <h2 style="margin:14px 0 18px">[[Know an investor who needs funding?||¿Conoce a un inversionista que necesita capital?]]</h2>
    <p class="lead">[[Real estate agents, wholesalers, contractors and title professionals send us investors who need to close. ASAP Lending runs a referral program for the people who bring us good deals.||Agentes de bienes raíces, mayoristas, contratistas y profesionales de títulos nos envían inversionistas que necesitan cerrar. ASAP Lending tiene un programa de referidos para quienes nos traen buenos proyectos.]]</p>
    <ul class="check" style="margin-top:24px">
      <li><b>[[Your buyer closes||Su comprador cierra]]</b><span>[[A funded investor is a closed transaction for you.||Un inversionista fondeado es una transacción cerrada para usted.]]</span></li>
      <li><b>[[You stay informed||Usted se mantiene informado]]</b><span>[[We tell you where the file stands.||Le decimos en qué va el expediente.]]</span></li>
    </ul>
  </div>
  %(form)s
</div></section>
%(band)s""" % dict(street=STREET, city=CITY, states=STATES_HTML, form=form, band=band())


def p_apply():
    return subhero("[[Apply||Aplicar]]", "", "[[Loan application||Solicitud de préstamo]]",
                   "[[About ten minutes. It asks everything a lender needs up front, so we can submit your deal without coming back to you. Applying does not pull your credit, and this form does not ask for a Social Security number.||Unos diez minutos. Pide todo lo que el prestamista necesita desde el inicio, para enviar su proyecto sin volver a preguntarle. Aplicar no consulta su crédito, y este formulario no pide número de Seguro Social.]]") + """
<section style="padding-top:8px"><div class="wrap split">
  <div class="fcard">
    <div class="wiz-prog wiz6" aria-hidden="true"><div>1 · [[Loan||Préstamo]]</div><div>2 · [[Property||Propiedad]]</div><div>3 · [[Numbers||Números]]</div><div>4 · [[Company||Empresa]]</div><div>5 · [[You||Usted]]</div><div>6 · [[Review||Revisar]]</div></div>
    <form id="apply-form">
      <fieldset>
        <legend>[[What do you need funded?||¿Qué necesita financiar?]]</legend>
        <div class="choices">
          <label class="choice"><input type="radio" name="loan_type" value="Fix & Flip" data-label="[[Loan type||Tipo de préstamo]]" required checked><span>[[Fix &amp; flip||Fix &amp; flip]]<small>[[Purchase + rehab||Compra + remodelación]]</small></span></label>
          <label class="choice"><input type="radio" name="loan_type" value="Construction" data-label="[[Loan type||Tipo de préstamo]]"><span>[[Construction||Construcción]]<small>[[Ground-up or heavy rehab||Obra nueva o remodelación mayor]]</small></span></label>
          <label class="choice"><input type="radio" name="loan_type" value="Transactional" data-label="[[Loan type||Tipo de préstamo]]"><span>[[Transactional||Transaccional]]<small>[[Double close||Cierre doble]]</small></span></label>
        </div>
        <div class="row">
          <label for="ap-purpose">[[Is this a purchase or a refinance?||¿Es compra o refinanciamiento?]]<select id="ap-purpose" name="purpose" data-label="[[Purpose||Propósito]]"><option>[[Purchase||Compra]]</option><option>[[Refinance||Refinanciamiento]]</option></select></label>
          <label for="ap-state">[[Property state||Estado de la propiedad]]<select id="ap-state" name="state" data-label="[[State||Estado]]" required><option value="">[[Choose||Elija]]</option>%(states)s</select></label>
        </div>
        <div class="row">
          <label for="ap-stage">[[Where is the deal?||¿En qué va el proyecto?]]<select id="ap-stage" name="stage" data-label="[[Stage||Etapa]]">
            <option>[[Under contract||Bajo contrato]]</option><option>[[Making an offer||Haciendo oferta]]</option><option>[[I own it already||Ya es mía]]</option><option>[[Still looking||Todavía buscando]]</option></select></label>
          <label for="ap-escrow">[[Is the property in escrow?||¿La propiedad está en escrow?]]<select id="ap-escrow" name="in_escrow" data-label="[[In escrow||En escrow]]"><option>[[No||No]]</option><option>[[Yes||Sí]]</option></select></label>
        </div>
        <div class="wiz-nav"><span></span><button class="btn arrow" type="button" data-next>[[Continue||Continuar]]</button></div>
      </fieldset>
      <fieldset>
        <legend>[[The property||La propiedad]]</legend>
        <label for="ap-addr">[[Property address||Dirección de la propiedad]]<input id="ap-addr" name="address" data-label="[[Address||Dirección]]" autocomplete="off" placeholder="[[Street, city, ZIP||Calle, ciudad, código postal]]" required></label>
        <div class="row">
          <label for="ap-ptype">[[Property type||Tipo de propiedad]]<select id="ap-ptype" name="property_type" data-label="[[Property type||Tipo de propiedad]]"><option>[[Detached||Independiente]]</option><option>[[Semi-detached||Adosada]]</option><option>[[Row or townhouse||Casa en hilera]]</option><option>[[Apartment||Apartamento]]</option><option>[[Condo||Condominio]]</option></select></label>
          <label for="ap-pdesc">[[Units||Unidades]]<select id="ap-pdesc" name="property_desc" data-label="[[Description||Descripción]]"><option>[[Single family||Unifamiliar]]</option><option>[[Duplex||Dúplex]]</option><option>[[Triplex||Tríplex]]</option><option>[[Fourplex||Cuádruplex]]</option><option>[[Modular||Modular]]</option></select></label>
        </div>
        <div class="row">
          <label for="ap-beds">[[Bedrooms||Recámaras]]<input id="ap-beds" name="beds" data-label="[[Bedrooms||Recámaras]]" inputmode="decimal"></label>
          <label for="ap-baths">[[Bathrooms||Baños]]<input id="ap-baths" name="baths" data-label="[[Bathrooms||Baños]]" inputmode="decimal"></label>
        </div>
        <div class="row">
          <label for="ap-sqft">[[Square footage||Pies cuadrados]]<input id="ap-sqft" name="sqft" data-label="[[Square footage||Pies cuadrados]]" inputmode="numeric"></label>
          <label for="ap-bsmt">[[Basement (sq ft)||Sótano (pies²)]] <span class="opt">([[optional||opcional]])</span><input id="ap-bsmt" name="basement_sqft" data-label="[[Basement sq ft||Sótano pies²]]" inputmode="numeric"></label>
        </div>
        <div class="row">
          <label for="ap-lot">[[Lot size||Tamaño del lote]]<input id="ap-lot" name="lot_size" data-label="[[Lot size||Lote]]" placeholder="[[e.g. 0.25 acres||ej. 0.25 acres]]"></label>
          <label for="ap-year">[[Year built||Año de construcción]]<input id="ap-year" name="year_built" data-label="[[Year built||Año]]" inputmode="numeric" maxlength="4"></label>
        </div>
        <label for="ap-cond">[[Current condition of the property||Condición actual de la propiedad]]<textarea id="ap-cond" name="condition" data-label="[[Current condition||Condición actual]]" rows="2"></textarea></label>
        <label for="ap-vadd">[[Value add||Valor agregado]] <span class="opt">([[adding a bedroom, bathroom, basement, garage?||¿agrega recámara, baño, sótano, garaje?]])</span><textarea id="ap-vadd" name="value_add" data-label="[[Value add||Valor agregado]]" rows="2"></textarea></label>
        <div class="wiz-nav"><button class="btn ghost" type="button" data-back>[[Back||Atrás]]</button><button class="btn arrow" type="button" data-next>[[Continue||Continuar]]</button></div>
      </fieldset>
      <fieldset>
        <legend>[[The numbers and the plan||Los números y el plan]]</legend>
        <div class="row">
          <label for="ap-buy">[[Purchase price ($)||Precio de compra ($)]]<input id="ap-buy" name="purchase_price" data-label="[[Purchase price||Precio de compra]]" inputmode="numeric" required></label>
          <label for="ap-rehab">[[Rehab or build budget ($)||Presupuesto de obra ($)]]<input id="ap-rehab" name="rehab_budget" data-label="[[Rehab budget||Presupuesto de obra]]" inputmode="numeric"></label>
        </div>
        <div class="row">
          <label for="ap-arv">[[After-repair value ($)||Valor después de reparaciones ($)]]<input id="ap-arv" name="arv" data-label="ARV" inputmode="numeric"></label>
          <label for="ap-asis">[[As-is value today ($)||Valor actual, como está ($)]]<input id="ap-asis" name="as_is_value" data-label="[[As-is value||Valor actual]]" inputmode="numeric"></label>
        </div>
        <div class="row">
          <label for="ap-close">[[Target closing date||Fecha de cierre deseada]]<input id="ap-close" name="closing_date" data-label="[[Closing date||Fecha de cierre]]" type="date"></label>
          <label for="ap-exit">[[Exit plan||Plan de salida]]<select id="ap-exit" name="exit" data-label="[[Exit||Salida]]"><option>[[Sell||Vender]]</option><option>[[Refinance and hold||Refinanciar y conservar]]</option><option>[[Not sure yet||Aún no sé]]</option></select></label>
        </div>
        <div class="row">
          <label for="ap-rent">[[Monthly rent, if a rental ($)||Renta mensual, si es renta ($)]] <span class="opt">([[optional||opcional]])</span><input id="ap-rent" name="rent" data-label="[[Monthly rent||Renta mensual]]" inputmode="numeric"></label>
          <label for="ap-cash">[[Cash available for this deal ($)||Efectivo disponible para este proyecto ($)]] <span class="opt">([[optional||opcional]])</span><input id="ap-cash" name="cash_available" data-label="[[Cash available||Efectivo disponible]]" inputmode="numeric"></label>
        </div>
        <label for="ap-scope">[[Scope of work for the rehab||Alcance de la obra]]<textarea id="ap-scope" name="scope_of_work" data-label="[[Scope of work||Alcance de obra]]" rows="3" placeholder="[[Roof, kitchen, baths, flooring, paint...||Techo, cocina, baños, pisos, pintura...]]"></textarea></label>
        <div class="wiz-nav"><button class="btn ghost" type="button" data-back>[[Back||Atrás]]</button><button class="btn arrow" type="button" data-next>[[Continue||Continuar]]</button></div>
      </fieldset>
      <fieldset>
        <legend>[[Your company||Su empresa]]</legend>
        <div class="row">
          <label for="ap-corp">[[Are you borrowing through a company?||¿Pide el préstamo a través de una empresa?]]<select id="ap-corp" name="corporate_borrower" data-label="[[Company borrower||Empresa]]"><option>[[Yes||Sí]]</option><option>[[No, not yet||No, todavía no]]</option></select></label>
          <label for="ap-etype">[[Company type||Tipo de empresa]]<select id="ap-etype" name="entity_type" data-label="[[Entity type||Tipo de entidad]]"><option value="">[[Choose||Elija]]</option><option>LLC - Member Managed</option><option>LLC - Manager Managed</option><option>Corporation</option><option>Inc</option><option>General Partnership</option><option>Limited Partnership</option><option>Trust</option></select></label>
        </div>
        <label for="ap-ent">[[Legal name of the LLC or company||Nombre legal de la LLC o empresa]]<input id="ap-ent" name="entity" data-label="[[Entity||Entidad]]" autocomplete="organization"></label>
        <label for="ap-eaddr">[[Company address||Dirección de la empresa]]<input id="ap-eaddr" name="entity_address" data-label="[[Company address||Dirección de la empresa]]" placeholder="[[Street, city, state, ZIP||Calle, ciudad, estado, código postal]]"></label>
        <div class="row">
          <label for="ap-ephone">[[Company phone||Teléfono de la empresa]] <span class="opt">([[optional||opcional]])</span><input id="ap-ephone" name="entity_phone" type="tel" data-label="[[Company phone||Teléfono de la empresa]]"></label>
          <label for="ap-eemail">[[Company email||Correo de la empresa]] <span class="opt">([[optional||opcional]])</span><input id="ap-eemail" name="entity_email" type="email" data-label="[[Company email||Correo de la empresa]]"></label>
        </div>
        <div class="wiz-nav"><button class="btn ghost" type="button" data-back>[[Back||Atrás]]</button><button class="btn arrow" type="button" data-next>[[Continue||Continuar]]</button></div>
      </fieldset>
      <fieldset>
        <legend>[[You, and anyone signing with you||Usted y quien firme con usted]]</legend>
        <div class="row">
          <label for="ap-name">[[Full legal name||Nombre legal completo]]<input id="ap-name" name="name" autocomplete="name" data-label="[[Name||Nombre]]" required></label>
          <label for="ap-dob">[[Date of birth||Fecha de nacimiento]]<input id="ap-dob" name="dob" type="date" autocomplete="bday" data-label="[[Date of birth||Fecha de nacimiento]]"></label>
        </div>
        <div class="row">
          <label for="ap-phone">[[Cell phone||Celular]]<input id="ap-phone" name="phone" type="tel" autocomplete="tel" data-label="[[Phone||Teléfono]]" required></label>
          <label for="ap-email">[[Email||Correo electrónico]]<input id="ap-email" name="email" type="email" autocomplete="email" data-label="Email" required></label>
        </div>
        <label for="ap-home">[[Home address||Dirección de su casa]]<input id="ap-home" name="home_address" autocomplete="street-address" data-label="[[Home address||Dirección de casa]]" placeholder="[[Street, city, state, ZIP||Calle, ciudad, estado, código postal]]"></label>
        <div class="row">
          <label for="ap-marital">[[Marital status||Estado civil]]<select id="ap-marital" name="marital_status" data-label="[[Marital status||Estado civil]]"><option value="">[[Choose||Elija]]</option><option>[[Single||Soltero(a)]]</option><option>[[Married||Casado(a)]]</option><option>[[Widowed||Viudo(a)]]</option><option>[[Divorced||Divorciado(a)]]</option><option>[[Separated||Separado(a)]]</option></select></label>
          <label for="ap-credit">[[Estimated credit score||Puntaje de crédito estimado]]<input id="ap-credit" name="credit_score" data-label="[[Estimated credit score||Crédito estimado]]" inputmode="numeric" maxlength="3" placeholder="[[Your best guess||Su mejor estimado]]"></label>
        </div>
        <div class="row">
          <label for="ap-exp">[[Similar projects you have done||Proyectos similares que ha hecho]]<select id="ap-exp" name="experience" data-label="[[Track record||Experiencia]]"><option>[[0 - this is my first||0 - este es el primero]]</option><option>[[1-5 properties||1-5 propiedades]]</option><option>[[6-10 properties||6-10 propiedades]]</option><option>[[More than 10 properties||Más de 10 propiedades]]</option></select></label>
          <label for="ap-loans">[[Loans you have closed with ASAP||Préstamos que ha cerrado con ASAP]]<select id="ap-loans" name="asap_loans" data-label="[[Loans with ASAP||Préstamos con ASAP]]"><option>[[None yet||Ninguno todavía]]</option><option>[[One||Uno]]</option><option>[[Two or more||Dos o más]]</option></select></label>
        </div>
        <p class="fine" style="margin:18px 0 8px"><b>[[Second person on the loan||Segunda persona en el préstamo]]</b> · [[a partner, spouse or co-owner who will also sign. Leave blank if it is only you.||socio, cónyuge o copropietario que también firmará. Déjelo en blanco si solo es usted.]]</p>
        <div class="row">
          <label for="ap-g2name">[[Full legal name||Nombre legal completo]]<input id="ap-g2name" name="g2_name" data-label="[[Second signer||Segundo firmante]]"></label>
          <label for="ap-g2dob">[[Date of birth||Fecha de nacimiento]]<input id="ap-g2dob" name="g2_dob" type="date" data-label="[[Second signer date of birth||Nacimiento del segundo firmante]]"></label>
        </div>
        <div class="row">
          <label for="ap-g2phone">[[Cell phone||Celular]]<input id="ap-g2phone" name="g2_phone" type="tel" data-label="[[Second signer phone||Teléfono del segundo firmante]]"></label>
          <label for="ap-g2email">[[Email||Correo electrónico]]<input id="ap-g2email" name="g2_email" type="email" data-label="[[Second signer email||Correo del segundo firmante]]"></label>
        </div>
        <div class="row">
          <label for="ap-g2marital">[[Marital status||Estado civil]]<select id="ap-g2marital" name="g2_marital_status" data-label="[[Second signer marital status||Estado civil del segundo firmante]]"><option value="">[[Choose||Elija]]</option><option>[[Single||Soltero(a)]]</option><option>[[Married||Casado(a)]]</option><option>[[Widowed||Viudo(a)]]</option><option>[[Divorced||Divorciado(a)]]</option><option>[[Separated||Separado(a)]]</option></select></label>
          <label for="ap-g2credit">[[Estimated credit score||Puntaje de crédito estimado]]<input id="ap-g2credit" name="g2_credit_score" data-label="[[Second signer credit score||Crédito del segundo firmante]]" inputmode="numeric" maxlength="3"></label>
        </div>
        <label for="ap-g2home">[[Home address, if different||Dirección de casa, si es distinta]]<input id="ap-g2home" name="g2_home_address" data-label="[[Second signer home address||Dirección del segundo firmante]]"></label>
        <div class="row">
          <label for="ap-ref">[[Who referred you?||¿Quién lo refirió?]] <span class="opt">([[optional||opcional]])</span><input id="ap-ref" name="referred_by" data-label="[[Referred by||Referido por]]"></label>
          <label for="ap-notes">[[Anything else we should know||Algo más que debamos saber]] <span class="opt">([[optional||opcional]])</span><input id="ap-notes" name="notes" data-label="[[Notes||Notas]]"></label>
        </div>
        <div class="wiz-nav"><button class="btn ghost" type="button" data-back>[[Back||Atrás]]</button><button class="btn arrow" type="button" data-next>[[Review||Revisar]]</button></div>
      </fieldset>
      <fieldset>
        <legend>[[Review and send||Revise y envíe]]</legend>
        <div class="review" id="apply-review">[[Your answers appear here before you send.||Sus respuestas aparecen aquí antes de enviar.]]</div>
        <label class="agree" for="ap-biz"><input id="ap-biz" name="agree" type="checkbox" required><span>[[This financing is for business or investment purposes. I will not live in the property.||Este financiamiento es para fines de negocio o inversión. No voy a vivir en la propiedad.]]</span></label>
        <label class="agree" for="ap-tcpa"><input id="ap-tcpa" name="agree" type="checkbox" required><span>[[ASAP Lending may call or text me at the number above about this request. Message and data rates may apply. Reply STOP to opt out.||ASAP Lending puede llamarme o enviarme textos al número indicado sobre esta solicitud. Pueden aplicar cargos de mensajes y datos. Responda STOP para cancelar.]]</span></label>
        <input class="hp" name="company" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="wiz-nav"><button class="btn ghost" type="button" data-back>[[Back||Atrás]]</button><button class="btn arrow" type="submit">[[Send my application||Enviar mi solicitud]]</button></div>
      </fieldset>
      <div class="fmsg" role="status"></div>
    </form>
  </div>
  <aside>
    <span class="eyebrow">[[What happens next||Qué sigue]]</span>
    <h2 style="margin:14px 0 22px;font-size:30px">[[Your ARV in 24 to 48 hours||Su ARV en 24 a 48 horas]]</h2>
    <ul class="check">
      <li><b>[[Confirmation right away||Confirmación de inmediato]]</b><span>[[You get an email that we received it, and we may ask for photos and your closing date.||Recibe un correo confirmando que la recibimos, y podemos pedirle fotos y su fecha de cierre.]]</span></li>
      <li><b>[[ARV in 24 to 48 hours||ARV en 24 a 48 horas]]</b><span>[[We order the after repair value on your property and review the deal.||Pedimos el valor después de reparar de su propiedad y revisamos el proyecto.]]</span></li>
      <li><b>[[Programs first, then credit if needed||Primero los programas, luego crédito si hace falta]]</b><span>[[We explain which programs fit. Credit is pulled only if that program needs it or you choose it.||Le explicamos qué programas encajan. El crédito se consulta solo si ese programa lo requiere o usted lo elige.]]</span></li>
      <li><b>[[Written terms||Términos por escrito]]</b><span>[[If the deal works, you get a term sheet with the loan, your cash to close and our broker fee.||Si el proyecto funciona, recibe una hoja de términos con el préstamo, su efectivo al cierre y nuestro honorario.]]</span></li>
      <li><b>[[Then documents||Luego documentos]]</b><span>[[Contract, scope of work, entity documents and insurance.||Contrato, alcance de obra, documentos de la entidad y seguro.]]</span></li>
    </ul>
    <div class="ticket" style="margin-top:30px">
      <div class="th"><span>[[Prefer to talk?||¿Prefiere hablar?]]</span><b>[[Call toll-free||Llame gratis]]</b></div>
      <dl><div><dt>[[Phone||Teléfono]]</dt><dd><a href="tel:%(pt)s">%(pd)s</a></dd></div><div><dt>Email</dt><dd><a href="mailto:funding@asaplendinggroup.com">funding@asaplendinggroup.com</a></dd></div><div><dt>[[Office||Oficina]]</dt><dd>%(street)s<br>%(city)s</dd></div></dl>
    </div>
    <p class="fine" style="margin-top:18px">[[Sending an application does not obligate you to anything and is not a commitment to lend.||Enviar una solicitud no lo obliga a nada y no es un compromiso de préstamo.]]</p>
  </aside>
</div></section>""" % dict(states=STATE_OPTS, pt=PHONE_T, pd=PHONE_D, street=STREET, city=CITY)


def p_contact():
    form = lead_form("Contact page", "ct", "[[Send a message||Envíe un mensaje]]", "[[We reply fast||Respondemos rápido]]", "[[Send||Enviar]]")
    maps = "https://www.google.com/maps/search/?api=1&query=7017+Oak+Street+Kansas+City+MO"
    return subhero("[[Contact||Contacto]]", "", "[[Talk to a decision-maker||Hable con quien decide]]",
                   "[[Call or send the deal. If you already have a property under contract, the application is the fastest route.||Llame o mande el proyecto. Si ya tiene una propiedad bajo contrato, la solicitud es el camino más rápido.]]",
                   APPLY_BTN) + """
<section style="padding-top:8px"><div class="wrap split even">
  <div>
    <ul class="contact-list">
      <li><small>[[Call toll-free||Llame gratis]]</small><a href="tel:%(pt)s">%(pd)s</a></li>
      <li><small>[[Email||Correo electrónico]]</small><a href="mailto:funding@asaplendinggroup.com" style="font-size:22px">funding@asaplendinggroup.com</a></li>
      <li><small>[[Office||Oficina]]</small><b>%(street)s</b><br><b>%(city)s</b><br><a class="tlink" style="font-size:16px" href="%(maps)s" rel="noopener">[[Open in Google Maps||Abrir en Google Maps]] →</a></li>
      <li><small>[[We arrange loans in||Gestionamos préstamos en]]</small><b class="mono" style="font-size:20px">MO · KS · FL · TX · AR · NE</b></li>
    </ul>
  </div>
  %(form)s
</div></section>
%(band)s""" % dict(pt=PHONE_T, pd=PHONE_D, street=STREET, city=CITY, maps=maps, form=form, band=band())


def p_privacy():
    return subhero("[[Privacy||Privacidad]]", "", "[[Privacy policy||Política de privacidad]]", "[[What we collect when you contact ASAP Lending and how we use it.||Qué recopilamos cuando usted contacta a ASAP Lending y cómo lo usamos.]]") + """
<section style="padding-top:8px"><div class="wrap"><div class="prose">
  <h2>[[What we collect||Qué recopilamos]]</h2>
  <p>[[When you send a form or an application we collect what you enter: your name, phone number, email, the details of the property and project you describe, and, on the loan application, your date of birth, home address, marital status, estimated credit score and company details, plus the same for a second person signing with you.||Cuando usted envía un formulario o una solicitud recopilamos lo que escribe: su nombre, teléfono, correo, los datos de la propiedad y el proyecto que describe y, en la solicitud de préstamo, su fecha de nacimiento, dirección, estado civil, puntaje de crédito estimado y datos de su empresa, además de los mismos datos de una segunda persona que firme con usted.]]</p>
  <h2>[[How we use it||Cómo lo usamos]]</h2>
  <p>[[We use it to review your request, contact you about it and, if you move forward, arrange your financing. We do not sell your personal information.||Lo usamos para revisar su solicitud, contactarlo al respecto y, si usted avanza, gestionar su financiamiento. No vendemos su información personal.]]</p>
  <h2>[[Calls and text messages||Llamadas y mensajes de texto]]</h2>
  <p>[[By sending a form with your phone number you agree that we may call you about your request. We send text messages only if you ticked the text message box on the form or asked us to text you. Message and data rates may apply. Reply STOP to opt out of texts at any time. ASAP Lending LLC does not sell or share your SMS opt-in data or personal information with third parties or affiliates for marketing purposes. Message frequency varies. Reply HELP for help. See our <a href="terms.html">terms of service</a>.||Al enviar un formulario con su teléfono usted acepta que le llamemos sobre su solicitud. Enviamos mensajes de texto solo si usted marcó la casilla de mensajes de texto en el formulario o nos pidió que le enviemos un texto. Pueden aplicar cargos de mensajes y datos. Responda STOP para dejar de recibir textos en cualquier momento. ASAP Lending LLC no vende ni comparte sus datos de consentimiento de SMS ni su información personal con terceros o afiliados para fines de mercadeo. La frecuencia de los mensajes varía. Responda HELP para ayuda. Vea nuestros <a href="terms.html">términos de servicio</a>.]]</p>
  <h2>[[Website analytics and advertising||Analítica del sitio y publicidad]]</h2>
  <p>[[This site uses Google Analytics and Google Ads tags, which set cookies to measure visits and whether an ad led to a request. We do not send your name, phone number, email or property details to Google through these tags. You can block these cookies in your browser settings.||Este sitio usa etiquetas de Google Analytics y Google Ads, que colocan cookies para medir las visitas y si un anuncio llevó a una solicitud. No enviamos su nombre, teléfono, correo ni los datos de la propiedad a Google por medio de estas etiquetas. Puede bloquear estas cookies en la configuración de su navegador.]]</p>
  <h2>[[Contact||Contacto]]</h2>
  <p>[[Questions or removal requests: email funding@asaplendinggroup.com, call %(pd)s, or visit %(street)s, %(city)s.||Preguntas o solicitudes de eliminación: escriba a funding@asaplendinggroup.com, llame al %(pd)s, o visite %(street)s, %(city)s.]]</p>
</div></div></section>""" % dict(pd=PHONE_D, street=STREET, city=CITY)


TERMS_BODY = {"en": '\n<section class="hero sub-hero"><div class="wrap">\n  <div class="crumbs"><a href="index.html">Home</a><span>/</span><span>Terms</span></div>\n  <h1>Terms of service</h1>\n  <p class="lead">The terms for using this website and for receiving text messages from ASAP Lending.</p>\n  \n</div></section>\n<section style="padding-top:8px"><div class="wrap"><div class="prose">\n  <h2>Who we are</h2>\n  <p>This website is operated by ASAP Lending LLC ("ASAP Lending"), 7017 Oak Street, Kansas City, MO. ASAP Lending is an independent broker that arranges business-purpose financing secured by non-owner-occupied investment real estate. The lender makes the lending decision and funds the loan.</p>\n  <h2>Using this website</h2>\n  <p>The information on this site is general information for real estate investors. Nothing here is a commitment to lend or a quote. All financing is subject to underwriting, valuation and title review. Calculator results are estimates from the numbers you enter.</p>\n  <h2>Text messaging terms</h2>\n  <p><strong>Program.</strong> ASAP Lending sends text messages to people who gave us their mobile number in a loan request or application on this website, or directly to our team. Messages are about your request: confirming we received it, questions about the property, the status of your funding request, scheduling calls and closing dates, and follow-up after closing.</p>\n  <p><strong>Consent.</strong> You agree to receive these messages when you tick the text message box on one of our forms or applications, or when you ask us to text you. Consent to receive texts is not a condition of getting financing.</p>\n  <p><strong>Frequency and cost.</strong> Message frequency varies with your request. Message and data rates may apply, depending on your mobile plan.</p>\n  <p><strong>Opt out.</strong> Reply STOP to any message to stop receiving texts. You will get one message confirming you are unsubscribed. Reply START to subscribe again.</p>\n  <p><strong>Help.</strong> Reply HELP to any message, or call (844) 753-2727.</p>\n  <p><strong>Carriers.</strong> Mobile carriers are not liable for delayed or undelivered messages.</p>\n  <p><strong>Privacy.</strong> ASAP Lending LLC does not sell or share your SMS opt-in data or personal information with third parties or affiliates for marketing purposes. See our <a href="privacy.html">privacy policy</a>.</p>\n  <h2>Contact</h2>\n  <p>Questions about these terms: call (844) 753-2727, or visit 7017 Oak Street, Kansas City, MO.</p>\n</div></div></section>', "es": '\n<section class="hero sub-hero"><div class="wrap">\n  <div class="crumbs"><a href="index.html">Inicio</a><span>/</span><span>Términos</span></div>\n  <h1>Términos de servicio</h1>\n  <p class="lead">Los términos para usar este sitio y para recibir mensajes de texto de ASAP Lending.</p>\n  \n</div></section>\n<section style="padding-top:8px"><div class="wrap"><div class="prose">\n  <h2>Quiénes somos</h2>\n  <p>Este sitio es operado por ASAP Lending LLC ("ASAP Lending"), 7017 Oak Street, Kansas City, MO. ASAP Lending es un bróker independiente que gestiona financiamiento con fines comerciales garantizado por bienes raíces de inversión no ocupados por el propietario. El prestamista toma la decisión de crédito y fondea el préstamo.</p>\n  <h2>Uso de este sitio</h2>\n  <p>La información de este sitio es información general para inversionistas de bienes raíces. Nada aquí es un compromiso de préstamo ni una cotización. Todo financiamiento está sujeto a evaluación, avalúo y revisión de título. Los resultados de las calculadoras son estimados a partir de los números que usted ingresa.</p>\n  <h2>Términos de mensajes de texto</h2>\n  <p><strong>Programa.</strong> ASAP Lending envía mensajes de texto a las personas que nos dieron su número de celular en una solicitud en este sitio, o directamente a nuestro equipo. Los mensajes tratan sobre su solicitud: confirmar que la recibimos, preguntas sobre la propiedad, el estado de su solicitud de fondos, programar llamadas y fechas de cierre, y seguimiento después del cierre.</p>\n  <p><strong>Consentimiento.</strong> Usted acepta recibir estos mensajes cuando marca la casilla de mensajes de texto en uno de nuestros formularios o solicitudes, o cuando nos pide que le enviemos un texto. Aceptar recibir textos no es condición para obtener financiamiento.</p>\n  <p><strong>Frecuencia y costo.</strong> La frecuencia de los mensajes varía según su solicitud. Pueden aplicar cargos de mensajes y datos, según su plan de celular.</p>\n  <p><strong>Cancelar.</strong> Responda STOP a cualquier mensaje para dejar de recibir textos. Recibirá un mensaje confirmando la cancelación. Responda START para suscribirse de nuevo.</p>\n  <p><strong>Ayuda.</strong> Responda HELP a cualquier mensaje, o llame al (844) 753-2727.</p>\n  <p><strong>Operadores.</strong> Los operadores de telefonía móvil no son responsables por mensajes demorados o no entregados.</p>\n  <p><strong>Privacidad.</strong> ASAP Lending LLC no vende ni comparte sus datos de consentimiento de SMS ni su información personal con terceros o afiliados para fines de mercadeo. Vea nuestra <a href="privacy.html">política de privacidad</a>.</p>\n  <h2>Contacto</h2>\n  <p>Preguntas sobre estos términos: llame al (844) 753-2727, o visite 7017 Oak Street, Kansas City, MO.</p>\n</div></div></section>'}


def p_terms():
    return TERMS_BODY[LANG]


def p_thanks():
    return subhero("[[Thank you||Gracias]]", "", "[[We received it. Thank you.||La recibimos. Gracias.]]",
                   "[[A confirmation is on its way to your email. Here is what happens next.||Le enviamos una confirmación a su correo. Esto es lo que sigue.]]") + """
<section style="padding-top:8px"><div class="wrap split even">
  <ul class="check">
    <li><b>[[ARV in 24 to 48 hours||ARV en 24 a 48 horas]]</b><span>[[We order the after repair value on your property and review the deal.||Pedimos el valor después de reparar de su propiedad y revisamos el proyecto.]]</span></li>
    <li><b>[[We may ask for a few things||Podemos pedirle algunas cosas]]</b><span>[[Photos of the property, the date you need to close, and anything else that matters on this deal.||Fotos de la propiedad, la fecha en que necesita cerrar y cualquier otra cosa importante del proyecto.]]</span></li>
    <li><b>[[Then your term sheet||Luego su hoja de términos]]</b><span>[[The loan, your cash to close and our broker fee, in writing.||El préstamo, su efectivo al cierre y nuestro honorario, por escrito.]]</span></li>
  </ul>
  <div class="ticket">
    <div class="th"><span>[[Need it faster?||¿Lo necesita más rápido?]]</span><b>[[Call toll-free||Llame gratis]]</b></div>
    <dl><div><dt>[[Phone||Teléfono]]</dt><dd><a href="tel:%(pt)s">%(pd)s</a></dd></div><div><dt>[[Office||Oficina]]</dt><dd>%(street)s<br>%(city)s</dd></div></dl>
    <div class="tf"><a class="tlink" href="fix-and-flip.html#program-calculator">[[Run your numbers while you wait||Haga sus números mientras espera]] →</a></div>
  </div>
</div></section>""" % dict(pt=PHONE_T, pd=PHONE_D, street=STREET, city=CITY)


PAGES = [
    ("index", p_index, "[[Hard Money Loans Kansas City | Fix and Flip Lending | ASAP Lending||Préstamos Fix &amp; Flip y Dinero Privado en Kansas City | ASAP Lending]]",
     "[[Hard money fix and flip loans in Kansas City and five more states: up to 65% of ARV, 100% of rehab, 18% with 0 points or 11% with 4. ARV back in 24 to 48 hours.||Préstamos fix &amp; flip en Kansas City y cinco estados más: hasta 65% del ARV y 100% de la obra, 18% con 0 puntos u 11% con 4. ARV en 24 a 48 horas.]]"),
    ("fix-and-flip", p_flip, "[[Fix and Flip Loans | 65% ARV, 100% Rehab | ASAP Lending||Préstamos Fix &amp; Flip | 65% ARV, 100% Obra | ASAP Lending]]",
     "[[Fix and flip loans with rates and fees published: 18% with 0 points or 11% with 4, up to 65% of ARV and 100% of rehab. Run your deal in the calculator.||Préstamos fix &amp; flip con tasas y cargos publicados: 18% con 0 puntos u 11% con 4, hasta 65% del ARV y 100% de la obra. Calcule su proyecto.]]"),
    ("construction", p_construction, "[[Construction & Heavy Rehab Loans for Investors | ASAP Lending||Préstamos de Construcción y Remodelación Mayor | ASAP Lending]]",
     "[[Heavy rehab and ground-up construction loans for investors, funded in stages against completed work and reviewed deal by deal. Start with a short application.||Préstamos para remodelación mayor y obra nueva para inversionistas, fondeados por etapas y revisados caso por caso. Empiece con una solicitud corta.]]"),
    ("hard-money-loans", p_hard, "[[Hard Money Loans Kansas City: What They Cost | ASAP Lending||Dinero Privado (Hard Money) en Kansas City | ASAP Lending]]",
     "[[What a hard money loan is, what it costs, who uses it and how it compares to a bank loan. Plus transactional funding for wholesalers closing back to back.||Qué es un préstamo de dinero privado, cuánto cuesta, quién lo usa y cómo se compara con un banco. Además, fondeo transaccional para mayoristas.]]"),
    ("calculator", p_calc, "[[Fix and Flip, 70% Rule & DSCR Calculators | ASAP Lending||Calculadoras Fix &amp; Flip, Regla del 70% y DSCR | ASAP Lending]]",
     "[[Free real estate investor calculators: fix and flip profit, maximum offer by the 70% rule, and a DSCR check for rentals.||Calculadoras gratis para inversionistas: ganancia de un flip, oferta máxima con la regla del 70% y una revisión DSCR para rentas.]]"),
    ("about", p_about, "[[About ASAP Lending | Kansas City Investor Loans||Sobre ASAP Lending | Préstamos para Inversionistas en Kansas City]]",
     "[[ASAP Lending is a Kansas City company that arranges hard money and fix and flip loans for real estate investors in six states. Founded by an investor and builder.||ASAP Lending es una empresa de Kansas City que gestiona préstamos de dinero privado y fix &amp; flip para inversionistas en seis estados. Fundada por un inversionista y constructor.]]"),
    ("contact", p_contact, "[[Contact ASAP Lending | Kansas City, MO||Contacto | ASAP Lending, Kansas City, MO]]",
     "[[Call (844) 753-2727, email funding@asaplendinggroup.com, or visit 7017 Oak Street, Kansas City, MO.||Llame al (844) 753-2727, escriba a funding@asaplendinggroup.com, o visite 7017 Oak Street, Kansas City, MO.]]"),
    ("apply", p_apply, "[[Apply for a Hard Money Fix and Flip Loan | ASAP Lending||Solicite un Préstamo Fix &amp; Flip | ASAP Lending]]",
     "[[Five-minute online application for hard money fix and flip, construction and transactional funding. No credit pull to apply and no Social Security number on the form.||Solicitud en línea de cinco minutos para fix &amp; flip, construcción y fondeo transaccional. Aplicar no consulta su crédito y el formulario no pide Seguro Social.]]"),
    ("privacy", p_privacy, "[[Privacy Policy | ASAP Lending||Política de Privacidad | ASAP Lending]]",
     "[[How ASAP Lending collects and uses the information you send.||Cómo ASAP Lending recopila y usa la información que usted envía.]]"),
    ("terms", p_terms, "[[Terms of Service | ASAP Lending||Términos de Servicio | ASAP Lending]]",
     "[[Terms for using the ASAP Lending website and for text messages from ASAP Lending.||Términos para usar el sitio de ASAP Lending y para los mensajes de texto de ASAP Lending.]]"),
    ("thank-you", p_thanks, "[[Thank You | ASAP Lending||Gracias | ASAP Lending]]",
     "[[We received your request.||Recibimos su solicitud.]]"),
]
NOINDEX = {"thank-you", "404"}
CRUMB = {"fix-and-flip": "Fix and Flip Loans", "construction": "Construction Loans", "hard-money-loans": "Hard Money Loans",
         "calculator": "Calculators", "about": "About", "contact": "Contact", "apply": "Apply", "privacy": "Privacy", "terms": "Terms"}

# ---------------------------------------------------------------- city pages (Kansas City metro)
def T(en, es):
    return "[[%s||%s]]" % (en, es)


CITIES = [
    dict(slug="hard-money-loans-overland-park-ks", name="Overland Park", st="KS", state=("Kansas", "Kansas"), county="Johnson County", key="money",
         img=("photos/art/flip.jpg", T("Investor reviewing a renovation", "Inversionista revisando una remodelación")), ex=(260000, 60000, 430000, 270000),
         about=T("Overland Park is the largest city in Johnson County. Most flips here are in the older neighborhoods in the north of the city: ranch and split-level houses from the 1950s through the 1970s that still have their original kitchens, baths and mechanicals. Farther south the houses are newer and the work is usually cosmetic.",
                 "Overland Park es la ciudad más grande del condado de Johnson. La mayoría de los flips están en los vecindarios más antiguos del norte de la ciudad: casas tipo rancho y de niveles divididos de los años 50 a 70 que conservan cocinas, baños e instalaciones originales. Más al sur las casas son más nuevas y el trabajo suele ser cosmético."),
         angle=T("On a higher-priced house the rehab is a smaller share of the deal, so the purchase price and the comps behind your ARV carry the approval. Send both and we check them before you close.",
                 "En una casa de mayor precio la obra es una parte menor del proyecto, así que el precio de compra y los comparables de su ARV sostienen la aprobación. Envíe ambos y los revisamos antes de que cierre.")),
    dict(slug="hard-money-loans-independence-mo", name="Independence", st="MO", state=("Missouri", "Missouri"), county="Jackson County", key="flip",
         img=("photos/projects/hawthorne-1.jpg", T("Renovated ranch house in Independence, MO", "Casa remodelada en Independence, MO")), ex=(95000, 55000, 215000, 105000),
         project=T("A project in Independence: 3 bed, 2 bath, 1,025 sq ft, full renovation.", "Un proyecto en Independence: 3 recámaras, 2 baños, 1,025 pies², renovación completa."),
         about=T("Independence sits just east of Kansas City in Jackson County. Much of the housing is older: bungalows and two-story houses from before World War II near the historic center, and ranches from the 1950s and 1960s farther out. Many need a full renovation, inside and out.",
                 "Independence está justo al este de Kansas City, en el condado de Jackson. Gran parte de las casas son antiguas: bungalows y casas de dos pisos de antes de la Segunda Guerra Mundial cerca del centro histórico, y casas tipo rancho de los años 50 y 60 más afuera. Muchas necesitan una renovación completa, por dentro y por fuera."),
         angle=T("Full renovations are what rehab draws are for. Your budget is set aside at closing and released phase by phase as the work is inspected, so you do not carry the whole rehab in cash.",
                 "Las renovaciones completas son para lo que existen los desembolsos de obra. Su presupuesto se aparta al cierre y se libera etapa por etapa conforme se inspecciona el trabajo, así usted no carga toda la obra en efectivo.")),
    dict(slug="hard-money-loans-kansas-city-ks", name="Kansas City, Kansas", short="Kansas City, KS", st="KS", state=("Kansas", "Kansas"), county="Wyandotte County", key="build",
         img=("photos/projects/n37th-2.jpg", T("Renovated house in Kansas City, KS", "Casa remodelada en Kansas City, KS")), ex=(70000, 60000, 190000, 80000),
         project=T("A project in Kansas City, KS: 3 bed, 2 bath, 1,119 sq ft, full renovation.", "Un proyecto en Kansas City, KS: 3 recámaras, 2 baños, 1,119 pies², renovación completa."),
         about=T("Kansas City, Kansas is the seat of Wyandotte County, across the state line from downtown Kansas City, Missouri. Older houses at lower purchase prices are common, and many need systems as well as finishes: electrical, plumbing, roof and heating and cooling.",
                 "Kansas City, Kansas es la cabecera del condado de Wyandotte, al otro lado de la línea estatal del centro de Kansas City, Missouri. Son comunes las casas antiguas a precios de compra más bajos, y muchas necesitan sistemas además de acabados: electricidad, plomería, techo y climatización."),
         angle=T("When the rehab is as large as the purchase, a line-item scope of work matters most. It sets your ARV, your draw schedule and how much of the budget the loan can cover.",
                 "Cuando la obra es tan grande como la compra, lo más importante es un alcance de obra por partidas. Define su ARV, su calendario de desembolsos y cuánto del presupuesto puede cubrir el préstamo.")),
    dict(slug="hard-money-loans-olathe-ks", name="Olathe", st="KS", state=("Kansas", "Kansas"), county="Johnson County", key="money",
         img=("photos/art/keys.jpg", T("House keys handed over at closing", "Entrega de llaves en el cierre")), ex=(230000, 50000, 380000, 240000),
         about=T("Olathe is the county seat of Johnson County, southwest of Kansas City. The original town near downtown has older houses on established streets, and the subdivisions around it were built mostly from the 1970s on. Flips here run from cosmetic updates to full interior renovations.",
                 "Olathe es la cabecera del condado de Johnson, al suroeste de Kansas City. El pueblo original cerca del centro tiene casas antiguas en calles establecidas, y las colonias a su alrededor se construyeron sobre todo desde los años 70. Aquí los flips van desde mejoras cosméticas hasta renovaciones interiores completas."),
         angle=T("A lighter rehab usually means a shorter project. The loan is interest only with no prepayment penalty after the first month, so finishing and selling early lowers what the money costs you.",
                 "Una obra más ligera suele significar un proyecto más corto. El préstamo es de solo intereses y sin penalidad por pago anticipado después del primer mes, así que terminar y vender antes reduce lo que le cuesta el dinero.")),
    dict(slug="hard-money-loans-lees-summit-mo", name="Lee's Summit", st="MO", state=("Missouri", "Missouri"), county="Jackson County", key="flip",
         img=("photos/art/frame.jpg", T("House framing during a renovation", "Estructura de una casa en remodelación")), ex=(210000, 65000, 375000, 225000),
         about=T("Lee's Summit is in the southeast of the Kansas City metro, mostly in Jackson County. There is an older core around downtown with houses from the early and middle 1900s, and a wide ring of subdivisions and lake communities built since the 1970s.",
                 "Lee's Summit está al sureste del área metropolitana de Kansas City, en su mayor parte en el condado de Jackson. Tiene un núcleo antiguo alrededor del centro con casas de principios y mediados del siglo XX, y un amplio anillo de colonias y comunidades de lago construidas desde los años 70."),
         angle=T("Two houses a mile apart can have very different finished values here, so the comps have to come from the same pocket as your house. We verify your ARV free before you commit.",
                 "Aquí dos casas a una milla de distancia pueden tener valores terminados muy distintos, así que los comparables deben venir de la misma zona que su casa. Verificamos su ARV gratis antes de que usted se comprometa.")),
    dict(slug="hard-money-loans-kansas-city-mo", name="Kansas City, Missouri", short="Kansas City, MO", st="MO", state=("Missouri", "Missouri"), county="Jackson, Clay and Platte counties", key="money",
         img=("photos/art/walkthrough.jpg", T("Contractor and investor walking a house under renovation", "Contratista e inversionista recorriendo una casa en remodelación")), ex=(120000, 70000, 270000, 135000),
         about=T("Kansas City, Missouri is the center of the metro and reaches across Jackson, Clay and Platte counties. The urban core has some of the oldest housing in the region: shirtwaists, bungalows and two-story houses from the early 1900s. North of the river and in south Kansas City the houses are mostly postwar ranches and split-levels.",
                 "Kansas City, Missouri es el centro del área metropolitana y abarca los condados de Jackson, Clay y Platte. El núcleo urbano tiene algunas de las casas más antiguas de la región: casas tipo shirtwaist, bungalows y casas de dos pisos de principios del siglo XX. Al norte del río y en el sur de Kansas City predominan las casas tipo rancho y de niveles divididos de la posguerra."),
         angle=T("Older houses hide work behind the walls. Put electrical, plumbing, the sewer line and the foundation in your scope before you set the budget, because the loan is sized on the rehab budget you submit.",
                 "Las casas antiguas esconden trabajo detrás de las paredes. Incluya electricidad, plomería, la línea de drenaje y los cimientos en su alcance antes de fijar el presupuesto, porque el préstamo se calcula sobre el presupuesto de obra que usted envía.")),
    dict(slug="hard-money-loans-kansas", kind="state", name="Kansas", short="Kansas", st="KS", state=("Kansas", "Kansas"), county="Statewide", eyebrow=T("State of Kansas", "Estado de Kansas"), key="flip",
         img=("photos/rehab.jpg", T("Interior framing during a rehab", "Estructura interior durante una remodelación")), ex=(110000, 45000, 225000, 120000),
         about=T("ASAP Lending arranges investor loans across Kansas: the Kansas City suburbs in Johnson and Wyandotte counties, and Lawrence, Topeka and Wichita beyond them. The loan is the same wherever the house is. It is sized on the purchase price, your rehab budget and the after repair value.",
                 "ASAP Lending gestiona préstamos para inversionistas en todo Kansas: los suburbios de Kansas City en los condados de Johnson y Wyandotte, y más allá Lawrence, Topeka y Wichita. El préstamo es el mismo sin importar dónde esté la casa. Se calcula sobre el precio de compra, su presupuesto de obra y el valor después de reparar."),
         angle=T("Outside the metro there are usually fewer recent sales of renovated houses, so the comps behind your ARV take more care. Send the ones you are relying on and we verify the ARV free.",
                 "Fuera del área metropolitana suele haber menos ventas recientes de casas remodeladas, así que los comparables de su ARV requieren más cuidado. Envíe los que está usando y verificamos el ARV gratis.")),
    dict(slug="hard-money-loans-arkansas", kind="state", name="Arkansas", short="Arkansas", st="AR", state=("Arkansas", "Arkansas"), county="Statewide", eyebrow=T("State of Arkansas", "Estado de Arkansas"), key="money",
         img=("photos/art/shake.jpg", T("Handshake over closing documents", "Apretón de manos sobre documentos de cierre")), ex=(130000, 50000, 260000, 140000),
         about=T("ASAP Lending arranges investor loans across Arkansas, including Northwest Arkansas, the Little Rock area, Fort Smith and Jonesboro. Pricing and process are the same as in Kansas City: your scope of work sets the after repair value, and the rehab is funded in draws as the work is finished.",
                 "ASAP Lending gestiona préstamos para inversionistas en todo Arkansas, incluyendo el noroeste de Arkansas, el área de Little Rock, Fort Smith y Jonesboro. El precio y el proceso son los mismos que en Kansas City: su alcance de obra define el valor después de reparar, y la obra se fondea por desembolsos conforme se termina el trabajo."),
         angle=T("Every fee is published before you apply, so you can price the money into your offer on an Arkansas house the same way you would at home.",
                 "Cada cargo está publicado antes de que aplique, para que pueda incluir el costo del dinero en su oferta por una casa en Arkansas igual que lo haría en casa.")),
    dict(slug="hard-money-loans-northwest-arkansas", kind="region", name="Northwest Arkansas", short="Northwest Arkansas", st="AR", state=("Arkansas", "Arkansas"), county="Benton and Washington counties", key="build",
         img=("photos/projects/n37th-5.jpg", T("Renovated kitchen", "Cocina remodelada")), ex=(210000, 55000, 370000, 225000),
         about=T("Northwest Arkansas is the corridor of Bentonville, Rogers, Springdale and Fayetteville, in Benton and Washington counties. It is one of the fastest-growing areas in this part of the country. Investors here work on older houses near the four downtowns and on dated houses in subdivisions from the 1980s and 1990s.",
                 "El noroeste de Arkansas es el corredor de Bentonville, Rogers, Springdale y Fayetteville, en los condados de Benton y Washington. Es una de las zonas de mayor crecimiento de esta parte del país. Aquí los inversionistas trabajan casas antiguas cerca de los cuatro centros y casas anticuadas en colonias de los años 80 y 90."),
         angle=T("Where a lot of new houses are being built, a renovated house is compared with new construction. Match the finish level in your scope to the comps you are using for ARV.",
                 "Donde se construyen muchas casas nuevas, una casa remodelada se compara con construcción nueva. Iguale el nivel de acabados de su alcance con los comparables que usa para el ARV.")),
    dict(slug="hard-money-loans-missouri", kind="state", name="Missouri", short="Missouri", st="MO", state=("Missouri", "Missouri"), county="Statewide", eyebrow=T("State of Missouri", "Estado de Missouri"), key="flip",
         img=("photos/projects/hawthorne-2.jpg", T("Finished living room after a renovation", "Sala terminada después de una remodelación")), ex=(100000, 50000, 220000, 110000),
         about=T("Missouri is home. ASAP Lending's office is on Oak Street in Kansas City, and we arrange investor loans across the state: the Kansas City side, St. Louis, Springfield and Columbia. The loan is sized the same way everywhere, on the purchase price, your rehab budget and the after repair value.",
                 "Missouri es nuestra casa. La oficina de ASAP Lending está en Oak Street, en Kansas City, y gestionamos préstamos para inversionistas en todo el estado: el lado de Kansas City, St. Louis, Springfield y Columbia. El préstamo se calcula igual en todas partes, sobre el precio de compra, su presupuesto de obra y el valor después de reparar."),
         angle=T("Much of the housing in Missouri's older cities was built before 1950. A line-item scope that covers the systems, and not only the finishes, is what lets the rehab budget hold up through the draws.",
                 "Gran parte de las casas en las ciudades antiguas de Missouri se construyó antes de 1950. Un alcance por partidas que cubra los sistemas, y no solo los acabados, es lo que permite que el presupuesto de obra se sostenga durante los desembolsos.")),
    dict(slug="hard-money-loans-florida", kind="state", name="Florida", short="Florida", st="FL", state=("Florida", "Florida"), county="Statewide", eyebrow=T("State of Florida", "Estado de Florida"), key="money",
         img=("photos/art/keys.jpg", T("House keys handed over at closing", "Entrega de llaves en el cierre")), ex=(240000, 60000, 410000, 255000),
         about=T("ASAP Lending arranges investor loans across Florida, including the Jacksonville, Orlando, Tampa and South Florida areas. Pricing and process are the same as in our home market: your scope of work sets the after repair value, and the rehab is funded in draws as the work is finished.",
                 "ASAP Lending gestiona préstamos para inversionistas en todo Florida, incluyendo las áreas de Jacksonville, Orlando, Tampa y el sur de Florida. El precio y el proceso son los mismos que en nuestro mercado de origen: su alcance de obra define el valor después de reparar, y la obra se fondea por desembolsos conforme se termina el trabajo."),
         angle=T("Insurance is part of every closing. In Florida, get your hazard or builder's risk quote early, with wind and flood coverage where the property needs it, so the policy does not hold up your closing date.",
                 "El seguro es parte de cada cierre. En Florida, pida pronto su cotización de seguro de propiedad o de riesgo de obra, con cobertura de viento e inundación donde la propiedad lo requiera, para que la póliza no retrase su fecha de cierre.")),
    dict(slug="hard-money-loans-texas", kind="state", name="Texas", short="Texas", st="TX", state=("Texas", "Texas"), county="Statewide", eyebrow=T("State of Texas", "Estado de Texas"), key="build",
         img=("photos/art/frame.jpg", T("House framing during a renovation", "Estructura de una casa en remodelación")), ex=(220000, 60000, 385000, 235000),
         about=T("ASAP Lending arranges investor loans across Texas, including the Dallas and Fort Worth area, Houston, San Antonio and Austin. The terms are published and do not change by city: 6 months, interest only, up to 65% of the after repair value and up to 100% of the rehab budget.",
                 "ASAP Lending gestiona préstamos para inversionistas en todo Texas, incluyendo el área de Dallas y Fort Worth, Houston, San Antonio y Austin. Los términos están publicados y no cambian por ciudad: 6 meses, solo intereses, hasta 65% del valor después de reparar y hasta 100% del presupuesto de obra."),
         angle=T("Texas has no state income tax and leans on property tax instead. Put the tax bill in your holding costs alongside the monthly interest when you run the numbers on a Texas flip.",
                 "Texas no tiene impuesto estatal sobre la renta y depende del impuesto predial. Incluya ese impuesto en sus costos de tenencia junto con el interés mensual cuando haga los números de un flip en Texas.")),
    dict(slug="hard-money-loans-nebraska", kind="state", name="Nebraska", short="Nebraska", st="NE", state=("Nebraska", "Nebraska"), county="Statewide", eyebrow=T("State of Nebraska", "Estado de Nebraska"), key="flip",
         img=("photos/art/flip.jpg", T("Investor reviewing a renovation", "Inversionista revisando una remodelación")), ex=(125000, 50000, 245000, 135000),
         about=T("ASAP Lending arranges investor loans across Nebraska, with most of the activity in Omaha and Lincoln. Both cities have many houses from the first half of the 1900s near their centers, and newer subdivisions farther out.",
                 "ASAP Lending gestiona préstamos para inversionistas en todo Nebraska, con la mayor actividad en Omaha y Lincoln. Ambas ciudades tienen muchas casas de la primera mitad del siglo XX cerca de sus centros, y colonias más nuevas en las afueras."),
         angle=T("Plan the exterior work around winter. The loan starts with a 6-month term, and if the weather pushes your schedule, a 3-month extension is $900 and a 6-month extension is $1,500.",
                 "Planee el trabajo exterior según el invierno. El préstamo inicia con un plazo de 6 meses, y si el clima retrasa su calendario, una extensión de 3 meses cuesta $900 y una de 6 meses $1,500.")),
]


def _usd(n):
    return "$" + format(int(round(n)), ",")


def areas_block(skip=None):
    cards = "".join(
        '<a class="card" href="%s.html" style="text-decoration:none;color:inherit"><span class="num">%s</span><h3>%s</h3><p>%s</p><div class="more"><span class="tlink">%s →</span></div></a>'
        % (c["slug"], c["st"], c.get("short", c["name"] + ", " + c["st"]), c.get("eyebrow", c["county"]), T("Loans here", "Préstamos aquí"))
        for c in CITIES if c["slug"] != skip)
    return ('\n<section class="paper" id="areas"><div class="wrap"><div class="shead"><span class="eyebrow">%s</span><h2>%s</h2><p class="lead">%s</p></div><div class="grid g4 areas">%s</div></div></section>'
            % (T("Where we lend", "Dónde prestamos"), T("Hard money loans by market", "Dinero privado por mercado"),
               T("One application for both sides of the state line and beyond. Pick your market for local detail and a worked example.", "Una sola solicitud para ambos lados de la línea estatal y más allá. Elija su mercado para ver detalles locales y un ejemplo."), cards))


def city_page(c):
    def fn():
        name, st = c["name"], c["st"]
        full = c.get("short", name + ", " + st)
        price, rehab, arv, asis = c["ex"]
        loan = min(min(price, asis * 0.9) + rehab, arv * 0.65)
        gap = price + rehab - loan
        brk = price * 0.025
        o1, o2 = loan * 0.18 / 12, loan * 0.11 / 12
        c1, c2 = gap + 750 + brk, gap + loan * 0.04 + 750 + brk
        form = lead_form("City page — " + full, "cy", T("Send your %s deal" % name.split(",")[0], "Envíe un proyecto en %s" % name.split(",")[0]),
                         T("Free ARV review", "Revisión de ARV gratis"), T("Get my terms", "Obtener mis términos"), "Investor lending — Fix & Flip")
        fq = faq([
            (T("Do you arrange loans on investment property in %s?" % full, "¿Gestionan préstamos sobre propiedades de inversión en %s?" % full),
             (T("Yes. ASAP Lending arranges business-purpose loans on non-owner-occupied residential property of 1 to 4 units across %s. Our office is at 7017 Oak Street in Kansas City, Missouri." % full,
                "Sí. ASAP Lending gestiona préstamos con fines comerciales sobre propiedad residencial de 1 a 4 unidades no ocupada por el dueño en todo %s. Nuestra oficina está en 7017 Oak Street, Kansas City, Missouri." % full)
              if c.get("kind") == "state" else
              T("Yes. ASAP Lending arranges business-purpose loans on non-owner-occupied residential property of 1 to 4 units in %s and across %s. Our office is at 7017 Oak Street in Kansas City, Missouri." % (full, c["state"][0]),
                "Sí. ASAP Lending gestiona préstamos con fines comerciales sobre propiedad residencial de 1 a 4 unidades no ocupada por el dueño en %s y en todo %s. Nuestra oficina está en 7017 Oak Street, Kansas City, Missouri." % (full, c["state"][1])))),
            (T("What does a hard money loan in %s cost?" % full, "¿Cuánto cuesta un préstamo de dinero privado en %s?" % full),
             T('The pricing is the same in every city we serve. You choose 18% a year with 0 lender points, or 11% a year with 4 lender points, interest only for 6 months. The lender admin fee is $750 at closing and $750 at payoff, and ASAP\'s broker fee is 1 to 2.5 points of the purchase price. <a href="fix-and-flip.html#fees">See every fee</a>.',
               'El precio es el mismo en cada ciudad que atendemos. Usted elige 18% anual con 0 puntos del prestamista, u 11% anual con 4 puntos del prestamista, solo intereses por 6 meses. El cargo administrativo del prestamista es de $750 al cierre y $750 al liquidar, y el honorario de ASAP es de 1 a 2.5 puntos del precio de compra. <a href="fix-and-flip.html#fees">Vea cada cargo</a>.')),
            (T("How much can I borrow on a flip in %s?" % name.split(",")[0], "¿Cuánto puedo pedir para un flip en %s?" % name.split(",")[0]),
             T("Up to 65% of the after repair value, covering up to 100% of your cost and up to 100% of the rehab budget. If the deal needs more than that, you bring the difference to closing.",
               "Hasta 65% del valor después de reparar, cubriendo hasta 100% de su costo y hasta 100% del presupuesto de obra. Si el proyecto necesita más, usted aporta la diferencia al cierre.")),
            (T("How do I start?", "¿Cómo empiezo?"),
             T("Send the address, your purchase price, a scope of work with costs and your ARV. With a complete submission we return your ARV in 24 to 48 hours, at no charge.",
               "Envíe la dirección, su precio de compra, un alcance de obra con costos y su ARV. Con una solicitud completa le devolvemos su ARV en 24 a 48 horas, sin costo.")),
            (T("Can I close in my LLC?", "¿Puedo cerrar con mi LLC?"),
             T("Yes. Loans are made to LLCs and other business entities.", "Sí. Los préstamos se hacen a LLC y otras entidades de negocio.")),
            (T("Is ASAP Lending a hard money lender in %s?" % full, "¿ASAP Lending es un prestamista de dinero privado en %s?" % full),
             T("ASAP Lending is an independent broker based in Kansas City. We arrange hard money loans in %s through the lenders we work with, and the lender makes the lending decision and funds the loan. You deal with us from the first call to closing, and our broker fee is published with the rest of the costs." % full,
               "ASAP Lending es un bróker independiente con sede en Kansas City. Gestionamos préstamos de dinero privado en %s con los prestamistas con los que trabajamos, y el prestamista toma la decisión y fondea el préstamo. Usted trata con nosotros desde la primera llamada hasta el cierre, y nuestro honorario se publica junto con los demás costos." % full)),
            (T("Do you offer home mortgages or personal loans?", "¿Ofrecen hipotecas para vivienda o préstamos personales?"),
             T("No. Every loan we arrange is a business-purpose loan on investment property the borrower will not live in. If you are buying a home to live in, a mortgage lender or bank is the right place to start.",
               "No. Todos los préstamos que gestionamos son con fines comerciales sobre propiedad de inversión en la que el prestatario no va a vivir. Si compra una casa para vivir en ella, lo indicado es un banco o prestamista hipotecario.")),
        ])
        LD.append({"@context": "https://schema.org", "@type": "Service", "serviceType": "Hard money and fix and flip loans",
                   "name": "Hard money loans in " + full, "provider": {"@type": "FinancialService", "name": "ASAP Lending", "url": BASE, "telephone": PHONE_T},
                   "areaServed": ({"@type": "State", "name": c["state"][0]} if c.get("kind") == "state" else
                                  {"@type": "AdministrativeArea" if c.get("kind") == "region" else "City", "name": name.split(",")[0],
                                   "containedInPlace": {"@type": "State", "name": c["state"][0]}}),
                   "url": BASE + c["slug"] + ".html"})
        rows = [
            (T("Purchase price", "Precio de compra"), _usd(price)),
            (T("Rehab budget", "Presupuesto de obra"), _usd(rehab)),
            (T("After repair value (ARV)", "Valor después de reparar (ARV)"), _usd(arv)),
            (T("Estimated maximum loan", "Préstamo máximo estimado"), "<b>%s</b>" % _usd(loan)),
            (T("Your cash toward purchase and rehab", "Su efectivo para compra y obra"), _usd(gap)),
            (T("Option 1, 18% with 0 points: monthly interest", "Opción 1, 18% con 0 puntos: interés mensual"), _usd(o1)),
            (T("Option 1: estimated cash at closing", "Opción 1: efectivo estimado al cierre"), _usd(c1)),
            (T("Option 2, 11% with 4 points: monthly interest", "Opción 2, 11% con 4 puntos: interés mensual"), _usd(o2)),
            (T("Option 2: estimated cash at closing", "Opción 2: efectivo estimado al cierre"), _usd(c2)),
        ]
        table = "".join("<tr><th>%s</th><td>%s</td></tr>" % r for r in rows)
        proj = ('<figcaption>%s</figcaption>' % c["project"]) if c.get("project") else ""
        return subhero(T("Hard money loans", "Dinero privado") + " · " + full, c["key"],
                       T("Hard money loans in %s for real estate investors" % full, "Préstamos de dinero privado en %s para inversionistas" % full),
                       T("Fix and flip financing for investors buying in %s, arranged through our hard money lending partners: up to 65%% of ARV and up to 100%% of the rehab budget, with the rates and fees published. Investment property only." % full,
                         "Financiamiento fix &amp; flip para inversionistas que compran en %s, gestionado con nuestros prestamistas de dinero privado: hasta 65%% del ARV y hasta 100%% del presupuesto de obra, con tasas y cargos publicados. Solo propiedad de inversión." % full).replace("%%", "%"),
                       APPLY_BTN + '<a class="btn ghost" href="fix-and-flip.html#program-calculator">' + T("Run the numbers", "Haga los números") + "</a>") + """
<section><div class="wrap split even">
  <div>
    <span class="eyebrow">""" + c.get("eyebrow", c["county"] + ", " + c["state"][0]) + """</span>
    <h2 style="margin:14px 0 18px">""" + T("Flipping houses in %s" % (name if "," not in name else full), "Flips en %s" % full) + """</h2>
    <p>""" + c["about"] + """</p>
    <p style="margin-top:14px">""" + c["angle"] + """</p>
  </div>
  <figure class="city-img"><img src="@@A@@""" + c["img"][0] + '" alt="' + c["img"][1] + '" loading="lazy">' + proj + """</figure>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="tiers">
    <div class="tiers-h"><span class="eyebrow">""" + T("What it costs", "Cuánto cuesta") + "</span><p>" + T('6 months, interest only, up to 65% of ARV. The same published pricing in every city. <a class="tlink" href="fix-and-flip.html#fees">See every fee</a>', '6 meses, solo intereses, hasta 65% del ARV. El mismo precio publicado en cada ciudad. <a class="tlink" href="fix-and-flip.html#fees">Vea cada cargo</a>') + """</p></div>
    <div class="tier"><b>18%</b><span>""" + T("with 0 lender points", "con 0 puntos del prestamista") + """</span></div>
    <div class="tier"><b>11%</b><span>""" + T("with 4 lender points", "con 4 puntos del prestamista") + """</span></div>
    <div class="tier"><b>1 – 2.5</b><span>""" + T("points, ASAP broker fee", "puntos, honorario de ASAP") + """</span></div>
  </div>
</div></section>

<section class="paper"><div class="wrap">
  <div class="shead"><span class="eyebrow">""" + T("Worked example", "Ejemplo") + "</span><h2>" + T("How the numbers work on one deal", "Cómo funcionan los números en un proyecto") + """</h2>
  <p class="lead">""" + T("A first loan with ASAP, on a house bought below its as-is value. Put your own deal in the calculator to see yours.", "Un primer préstamo con ASAP, en una casa comprada por debajo de su valor actual. Ponga su proyecto en la calculadora para ver el suyo.") + """</p></div>
  <div class="tablewrap"><table><tbody>""" + table + """</tbody></table></div>
  <p class="fine">""" + T("These figures are made up to show the math. They are not a valuation of any house in %s, a quote or a commitment to lend. Cash at closing includes the lender admin fee and a 2.5 point ASAP broker fee; title and closing costs are separate." % full,
                          "Estas cifras son inventadas para mostrar el cálculo. No son un avalúo de ninguna casa en %s, ni una cotización ni un compromiso de préstamo. El efectivo al cierre incluye el cargo administrativo del prestamista y un honorario de ASAP de 2.5 puntos; los costos de título y cierre son aparte." % full) + """</p>
  <div class="acts" style="margin-top:18px"><a class="btn arrow" href="fix-and-flip.html#program-calculator">""" + T("Run my own numbers", "Hacer mis números") + """</a></div>
</div></section>

<section><div class="wrap split">
  <div>
    <span class="eyebrow">""" + T("What to send", "Qué enviar") + """</span>
    <h2 style="margin:14px 0 24px">""" + T("Send these and we return your ARV in 24 to 48 hours", "Envíe esto y le devolvemos su ARV en 24 a 48 horas") + """</h2>
    <ul class="check">
      <li><b>""" + T("Purchase contract", "Contrato de compra") + "</b><span>" + T("Or the address and your offer price.", "O la dirección y su precio de oferta.") + """</span></li>
      <li><b>""" + T("Scope of work with costs", "Alcance de obra con costos") + "</b><span>" + T("Line items, not one lump number.", "Por partidas, no un solo número.") + """</span></li>
      <li><b>""" + T("Your ARV and the comps behind it", "Su ARV y los comparables") + "</b><span>" + T("We verify it free.", "Lo verificamos gratis.") + """</span></li>
      <li><b>""" + T("Your exit", "Su salida") + "</b><span>" + T("Sell or refinance, and roughly when.", "Venta o refinanciamiento, y más o menos cuándo.") + """</span></li>
    </ul>
    <p class="muted" style="margin-top:22px">""" + T("No W-2s. No tax returns. Investment property only.", "Sin W-2. Sin declaraciones de impuestos. Solo propiedades de inversión.") + """</p>
  </div>
  """ + form + """
</div></section>

<section class="paper"><div class="wrap"><div class="shead"><span class="eyebrow">""" + T("Questions", "Preguntas") + "</span><h2>" + T("Hard money questions, %s" % full, "Preguntas sobre dinero privado, %s" % full) + "</h2></div>" + fq + "</div></section>" + areas_block(c["slug"]) + band()
    return fn


for _c in CITIES:
    _full = _c.get("short", _c["name"] + ", " + _c["st"])
    PAGES.append((_c["slug"], city_page(_c),
                  T("Hard Money Loans %s for Investors | ASAP Lending" % _full.replace(",", ""), "Dinero Privado en %s para Inversionistas | ASAP Lending" % _full.replace(",", "")),
                  T("Looking for a hard money lender in %s? ASAP Lending arranges fix and flip loans for investors: up to 65%% of ARV, 100%% of rehab, published rates and fees." % _full,
                    "¿Busca un prestamista de dinero privado en %s? ASAP Lending gestiona préstamos fix &amp; flip para inversionistas: hasta 65%% del ARV, 100%% de la obra, tasas y cargos publicados." % _full).replace("%%", "%")))
    CRUMB[_c["slug"]] = "Hard Money Loans " + _full


# ---------------------------------------------------------------- investor guides (answer articles)
GUIDES = [
    dict(slug="how-rehab-draws-work", card=T("How rehab draws work", "Cómo funcionan los desembolsos de obra"),
         title=T("How Rehab Draws Work on a Fix and Flip Loan | ASAP Lending", "Cómo Funcionan los Desembolsos de Obra | ASAP Lending"),
         desc=T("How the rehab budget on a fix and flip loan is held at closing and released in draws as work is finished, what a draw costs, and how to keep crews paid.", "Cómo se aparta el presupuesto de obra al cierre y se libera por desembolsos conforme avanza el trabajo, cuánto cuesta un desembolso y cómo mantener pagada a la cuadrilla."),
         h1=T("How rehab draws work", "Cómo funcionan los desembolsos de obra"),
         lead=T("The rehab money in a fix and flip loan is not handed over at closing. It is set aside and released in stages as the work gets done. Here is how that works and what it costs.", "El dinero de obra de un préstamo fix &amp; flip no se entrega al cierre. Se aparta y se libera por etapas conforme se hace el trabajo. Así funciona y esto es lo que cuesta."),
         secs=[
             (T("The budget is set aside at closing", "El presupuesto se aparta al cierre"),
              [T("When the loan closes, the purchase money goes to the seller and your rehab budget is held back. With ASAP the loan can cover up to 100% of the rehab budget you submit, within the limit of 65% of the after repair value.", "Cuando el préstamo cierra, el dinero de la compra va al vendedor y su presupuesto de obra queda retenido. Con ASAP el préstamo puede cubrir hasta 100% del presupuesto de obra que usted envía, dentro del límite de 65% del valor después de reparar."),
               T("That budget comes from your scope of work. A scope with line items, such as roof, electrical, kitchen and flooring, each with a cost, becomes the schedule the draws follow.", "Ese presupuesto sale de su alcance de obra. Un alcance por partidas, como techo, electricidad, cocina y pisos, cada una con su costo, se convierte en el calendario que siguen los desembolsos.")]),
             (T("Finish a phase, get the next draw", "Termine una etapa y reciba el siguiente desembolso"),
              [T("You finish a phase of the work and ask for a draw. A quick inspection confirms the work is done, and the money for that phase is released. Then the crew moves to the next phase.", "Usted termina una etapa de la obra y pide un desembolso. Una inspección rápida confirma que el trabajo está hecho, y se libera el dinero de esa etapa. Luego la cuadrilla pasa a la siguiente."),
               T("Because draws pay for finished work, you need enough cash to start the first phase. After that, each draw funds the next stretch, so you never carry the whole rehab out of pocket.", "Como los desembolsos pagan trabajo terminado, usted necesita efectivo suficiente para arrancar la primera etapa. Después, cada desembolso financia el siguiente tramo, así que nunca carga toda la obra de su bolsillo.")]),
             (T("What draws cost", "Cuánto cuestan los desembolsos"),
              [T("The draw fee is $250, paid at closing, and it covers up to 5 draws. Each additional draw after the fifth is $100. A same-day draw is $100.", "El cargo por desembolsos es de $250, pagado al cierre, y cubre hasta 5 desembolsos. Cada desembolso adicional después del quinto cuesta $100. Un desembolso el mismo día cuesta $100."),
               T("Interest is charged on the loan every month, so a rehab that moves quickly from draw to draw costs less in interest than one that stalls.", "El interés se cobra sobre el préstamo cada mes, así que una obra que avanza rápido de desembolso en desembolso cuesta menos en intereses que una que se detiene.")]),
             (T("How to keep draws moving", "Cómo mantener los desembolsos en marcha"),
              [T("Group the work into phases that end at a clear point an inspector can see: demolition done, rough plumbing and electrical in, drywall hung, kitchen installed. Ask for the draw the day the phase is finished, and send photos with the request.", "Agrupe el trabajo en etapas que terminen en un punto claro que un inspector pueda ver: demolición terminada, plomería y electricidad en bruto instaladas, tablaroca colocada, cocina instalada. Pida el desembolso el día que termine la etapa y envíe fotos con la solicitud.")]),
         ]),
    dict(slug="hard-money-vs-bank-loan", card=T("Hard money vs. a bank loan", "Dinero privado o préstamo bancario"),
         title=T("Hard Money vs. Bank Loan for a Flip: The Real Differences | ASAP Lending", "Dinero Privado o Préstamo Bancario para un Flip | ASAP Lending"),
         desc=T("Hard money and bank loans compared for a fix and flip: what each is approved on, how long each takes, what each costs and which houses each will lend on.", "Dinero privado y préstamos bancarios comparados para un fix &amp; flip: sobre qué se aprueba cada uno, cuánto tarda, cuánto cuesta y sobre qué casas presta."),
         h1=T("Hard money vs. a bank loan for a flip", "Dinero privado o préstamo bancario para un flip"),
         lead=T("Both are loans secured by a house. They are built for different jobs, and for a house that needs work the difference decides whether you can buy it at all.", "Los dos son préstamos garantizados con una casa. Están hechos para trabajos distintos, y para una casa que necesita obra la diferencia decide si usted puede comprarla."),
         secs=[
             (T("What each one is approved on", "Sobre qué se aprueba cada uno"),
              [T("A bank approves the borrower first. It looks at income, tax returns and debts, and it wants a house that is already in good condition. A hard money loan is approved mainly on the property and the plan: the purchase price, the rehab budget, the after repair value and how you will pay the loan off.", "Un banco aprueba primero al prestatario. Revisa ingresos, declaraciones de impuestos y deudas, y quiere una casa que ya esté en buenas condiciones. Un préstamo de dinero privado se aprueba sobre todo por la propiedad y el plan: el precio de compra, el presupuesto de obra, el valor después de reparar y cómo va a liquidar el préstamo."),
               T("ASAP's fix and flip loan asks for no W-2s and no tax returns. It is for investment property of 1 to 4 units, and it can be made to your LLC.", "El préstamo fix &amp; flip de ASAP no pide W-2 ni declaraciones de impuestos. Es para propiedad de inversión de 1 a 4 unidades, y puede hacerse a nombre de su LLC.")]),
             (T("Which houses each will lend on", "Sobre qué casas presta cada uno"),
              [T("A house with no working kitchen, a bad roof or old wiring usually does not qualify for a standard bank mortgage. Those are the houses flippers buy. Hard money exists for them, and it lends on what the house will be worth once the work is done.", "Una casa sin cocina funcional, con mal techo o cableado viejo normalmente no califica para una hipoteca bancaria estándar. Esas son las casas que compran los inversionistas. El dinero privado existe para ellas, y presta sobre lo que valdrá la casa cuando la obra esté terminada.")]),
             (T("Speed", "Rapidez"),
              [T("Bank underwriting commonly takes weeks. With ASAP, send a complete submission and your ARV comes back in 24 to 48 hours, and clean deals close in days. A seller will often take a lower price from a buyer who can close quickly and with certainty.", "La evaluación de un banco suele tomar semanas. Con ASAP, envíe una solicitud completa y su ARV regresa en 24 a 48 horas, y los proyectos limpios cierran en días. Un vendedor muchas veces acepta un precio menor de quien puede cerrar rápido y con certeza.")]),
             (T("Cost", "Costo"),
              [T("Per month, hard money costs more. ASAP's published pricing is 18% a year with 0 lender points or 11% a year with 4 lender points, interest only, for 6 months, plus a $750 lender admin fee at closing and at payoff and a broker fee of 1 to 2.5 points of the purchase price.", "Por mes, el dinero privado cuesta más. El precio publicado de ASAP es 18% anual con 0 puntos del prestamista u 11% anual con 4 puntos del prestamista, solo intereses, por 6 meses, más un cargo administrativo del prestamista de $750 al cierre y al liquidar y un honorario de bróker de 1 a 2.5 puntos del precio de compra."),
               T("You hold the loan for months, not decades. The useful question is what the project earns after the cost of the money, which is what the calculator shows.", "Usted tiene el préstamo por meses, no por décadas. La pregunta útil es cuánto gana el proyecto después del costo del dinero, y eso es lo que muestra la calculadora.")]),
             (T("Which to use", "Cuál usar"),
              [T("Use hard money to buy and renovate. If you decide to keep the house as a rental, finish the rehab on the flip loan and then refinance into a long-term rental loan. We work with partners for that and can refer you.", "Use dinero privado para comprar y remodelar. Si decide quedarse con la casa como renta, termine la obra con el préstamo de flip y luego refinancie a un préstamo de renta de largo plazo. Para eso trabajamos con socios y podemos referirlo.")]),
         ]),
    dict(slug="what-is-arv", card=T("What ARV is and how it is set", "Qué es el ARV y cómo se determina"),
         title=T("What Is ARV? After Repair Value Explained | ASAP Lending", "¿Qué es el ARV? Valor Después de Reparar | ASAP Lending"),
         desc=T("After repair value (ARV) explained: what it is, how comparable sales set it, how your scope of work changes it and how it sizes a fix and flip loan.", "El valor después de reparar (ARV) explicado: qué es, cómo lo fijan las ventas comparables, cómo lo cambia su alcance de obra y cómo define el tamaño del préstamo."),
         h1=T("What ARV is and how it is set", "Qué es el ARV y cómo se determina"),
         lead=T("ARV stands for after repair value: what the house should sell for once your renovation is finished. On a fix and flip loan it is the most important number in the deal.", "ARV significa valor después de reparar: en cuánto debería venderse la casa cuando termine su remodelación. En un préstamo fix &amp; flip es el número más importante del proyecto."),
         secs=[
             (T("Where the number comes from", "De dónde sale el número"),
              [T("ARV is set by comparable sales, or comps: recent sales of renovated homes near the property, of similar size and type, finished to the standard your scope of work describes.", "El ARV lo fijan las ventas comparables: ventas recientes de casas remodeladas cerca de la propiedad, de tamaño y tipo similar, terminadas al nivel que describe su alcance de obra."),
               T("The best comps are close by, recent, and alike in bedrooms, bathrooms and square footage. A sale from a different neighborhood or a much larger house tells you little about yours.", "Los mejores comparables están cerca, son recientes y se parecen en recámaras, baños y pies cuadrados. Una venta de otro vecindario o de una casa mucho más grande le dice poco sobre la suya.")]),
             (T("Your scope of work sets your ARV", "Su alcance de obra define su ARV"),
              [T("The same house has a different ARV depending on what you do to it. New kitchen, baths, flooring and systems is compared with fully renovated sales. Paint and carpet is compared with lightly updated ones. That is why a lender wants a line-item scope and not one lump number.", "La misma casa tiene un ARV distinto según lo que usted le haga. Cocina, baños, pisos y sistemas nuevos se compara con ventas totalmente remodeladas. Pintura y alfombra se compara con casas ligeramente actualizadas. Por eso un prestamista quiere un alcance por partidas y no un solo número.")]),
             (T("How ARV sizes the loan", "Cómo el ARV define el préstamo"),
              [T("ASAP's fix and flip loan goes up to 65% of ARV. On a house with an ARV of $300,000, the most the loan can be is $195,000. Within that limit it can cover up to 100% of your cost and up to 100% of the rehab budget.", "El préstamo fix &amp; flip de ASAP llega hasta 65% del ARV. En una casa con ARV de $300,000, el préstamo máximo es de $195,000. Dentro de ese límite puede cubrir hasta 100% de su costo y hasta 100% del presupuesto de obra."),
               T("If purchase plus rehab comes to more than 65% of ARV, you bring the difference to closing. An ARV that is too optimistic does not get you a bigger loan. It gets you a deal that falls apart when the value is checked.", "Si la compra más la obra supera 65% del ARV, usted aporta la diferencia al cierre. Un ARV demasiado optimista no le consigue un préstamo más grande. Le consigue un proyecto que se cae cuando se revisa el valor.")]),
             (T("Get it checked before you commit", "Revíselo antes de comprometerse"),
              [T("Send the address, your purchase price, your scope of work with costs and the comps you are relying on. With a complete submission we return your ARV in 24 to 48 hours, at no charge.", "Envíe la dirección, su precio de compra, su alcance de obra con costos y los comparables que está usando. Con una solicitud completa le devolvemos su ARV en 24 a 48 horas, sin costo.")]),
         ]),
    dict(slug="how-much-cash-to-flip-a-house", card=T("How much cash you need to flip a house", "Cuánto efectivo necesita para un flip"),
         title=T("How Much Cash Do You Need to Flip a House? | ASAP Lending", "¿Cuánto Efectivo Necesita para un Flip? | ASAP Lending"),
         desc=T("What you actually bring to a fix and flip with a hard money loan: the gap, points and fees at closing, monthly interest and the first phase of the rehab, with a worked example.", "Lo que realmente aporta a un fix &amp; flip con dinero privado: la diferencia, puntos y cargos al cierre, interés mensual y la primera etapa de la obra, con un ejemplo."),
         h1=T("How much cash you need to flip a house", "Cuánto efectivo necesita para un flip"),
         lead=T("A loan can cover most of a flip, but not all of it. These are the four places your own money goes, with the numbers from our published pricing.", "Un préstamo puede cubrir la mayor parte de un flip, pero no todo. Estos son los cuatro lugares donde va su propio dinero, con los números de nuestro precio publicado."),
         secs=[
             (T("1. The gap", "1. La diferencia"),
              [T("The loan goes up to 65% of the after repair value. If the purchase price plus the rehab budget is more than that, you pay the difference at closing. Buy at $140,000 with a $50,000 rehab and a $250,000 ARV: the loan tops out at $162,500, so the gap is $27,500.", "El préstamo llega hasta 65% del valor después de reparar. Si el precio de compra más el presupuesto de obra supera eso, usted paga la diferencia al cierre. Compre en $140,000 con $50,000 de obra y un ARV de $250,000: el préstamo llega a $162,500, así que la diferencia es de $27,500."),
               T("The loan also advances up to 90% of the as-is value toward the purchase, so a house bought at or above its current value leaves a gap as well.", "El préstamo también adelanta hasta 90% del valor actual para la compra, así que una casa comprada a su valor actual o por encima también deja una diferencia.")]),
             (T("2. Points and fees at closing", "2. Puntos y cargos al cierre"),
              [T("ASAP's broker fee is 2.5 points of the purchase price on your first loan, 1.5 on your second and 1 from the third on. The lender admin fee is $750. If you choose the 11% option you also pay 4 lender points on the loan amount; the 18% option has none.", "El honorario de ASAP es de 2.5 puntos del precio de compra en su primer préstamo, 1.5 en el segundo y 1 desde el tercero. El cargo administrativo del prestamista es de $750. Si elige la opción de 11% también paga 4 puntos del prestamista sobre el monto del préstamo; la opción de 18% no tiene."),
               T("Title, closing and insurance costs are set by the title company and your insurer and are on top of these.", "Los costos de título, cierre y seguro los fijan la compañía de título y su aseguradora, y son adicionales.")]),
             (T("3. Monthly interest", "3. Interés mensual"),
              [T("The loan is interest only. On a $150,000 loan that is about $2,250 a month at 18%, or about $1,375 a month at 11%. Plan for every month of the project, plus taxes, insurance and utilities on the house.", "El préstamo es de solo intereses. En un préstamo de $150,000 son unos $2,250 al mes al 18%, o unos $1,375 al mes al 11%. Planee cada mes del proyecto, más impuestos, seguro y servicios de la casa.")]),
             (T("4. The first phase of the rehab", "4. La primera etapa de la obra"),
              [T("Rehab money is released in draws after each phase is finished and inspected. You need enough cash to start the first phase and to cover any work that runs over the budget.", "El dinero de obra se libera por desembolsos después de terminar e inspeccionar cada etapa. Usted necesita efectivo suficiente para arrancar la primera etapa y para cubrir cualquier trabajo que exceda el presupuesto.")]),
             (T("A worked example", "Un ejemplo"),
              [T("Purchase $100,000, rehab $50,000, ARV $300,000, as-is value $125,000, first loan with ASAP. The loan covers the full $150,000. At closing on the 18% option you bring the $2,500 broker fee and the $750 admin fee, $3,250 before title and insurance. On the 11% option add $6,000 in lender points, for $9,250.", "Compra $100,000, obra $50,000, ARV $300,000, valor actual $125,000, primer préstamo con ASAP. El préstamo cubre los $150,000 completos. Al cierre con la opción de 18% usted aporta el honorario de $2,500 y el cargo administrativo de $750: $3,250 antes de título y seguro. Con la opción de 11% sume $6,000 en puntos del prestamista, para $9,250."),
               T("These figures are an illustration, not a quote or a commitment to lend. Put your own deal in the calculator to see your numbers.", "Estas cifras son ilustrativas, no una cotización ni un compromiso de préstamo. Ponga su proyecto en la calculadora para ver sus números.")]),
         ]),
    dict(slug="70-percent-rule", card=T("The 70% rule for flipping houses", "La regla del 70% para flips"),
         title=T("The 70% Rule in House Flipping, With Examples | ASAP Lending", "La Regla del 70% para Flips, con Ejemplos | ASAP Lending"),
         desc=T("The 70% rule explained: how to work back from after repair value to the most you should pay for a flip, where the rule falls short and how it fits a 65% of ARV loan.", "La regla del 70% explicada: cómo partir del valor después de reparar para saber lo máximo que debe pagar por un flip, dónde falla la regla y cómo encaja con un préstamo de 65% del ARV."),
         h1=T("The 70% rule for flipping houses", "La regla del 70% para flips"),
         lead=T("The 70% rule is a quick way to find the most you should pay for a house you plan to renovate and sell. It takes ten seconds and keeps you from overpaying.", "La regla del 70% es una forma rápida de saber lo máximo que debe pagar por una casa que piensa remodelar y vender. Toma diez segundos y evita que pague de más."),
         secs=[
             (T("The formula", "La fórmula"),
              [T("Maximum offer = after repair value × 70% − repair costs. If the house will be worth $250,000 fixed up and needs $50,000 of work, the most you should pay is $250,000 × 0.70 − $50,000 = $125,000.", "Oferta máxima = valor después de reparar × 70% − costo de reparaciones. Si la casa valdrá $250,000 arreglada y necesita $50,000 de obra, lo máximo que debe pagar es $250,000 × 0.70 − $50,000 = $125,000.")]),
             (T("What the other 30% pays for", "Qué paga el otro 30%"),
              [T("The 30% you leave out is not all profit. It has to cover the cost of the money, closing costs when you buy, taxes, insurance and utilities while you hold the house, the selling costs when you sell, and then your profit.", "El 30% que deja fuera no es todo ganancia. Tiene que cubrir el costo del dinero, los costos de cierre al comprar, impuestos, seguro y servicios mientras tiene la casa, los costos de venta al vender, y después su ganancia.")]),
             (T("Where the rule falls short", "Dónde falla la regla"),
              [T("It is a rule of thumb. On a low-priced house the fixed costs take a bigger share, so many investors use a lower percentage. In a competitive area buyers sometimes go above 70% and accept a thinner margin. And the rule is only as good as the two numbers you feed it: an inflated ARV or a light repair estimate makes any offer look safe.", "Es una regla general. En una casa de precio bajo los costos fijos pesan más, así que muchos inversionistas usan un porcentaje menor. En una zona competida los compradores a veces pasan del 70% y aceptan un margen más delgado. Y la regla vale tanto como los dos números que usted le da: un ARV inflado o un presupuesto corto hacen que cualquier oferta parezca segura.")]),
             (T("How it fits the loan", "Cómo encaja con el préstamo"),
              [T("ASAP's fix and flip loan goes up to 65% of ARV. A deal bought by the 70% rule has purchase plus repairs equal to 70% of ARV, so the loan can cover most of it and you bring roughly the last 5% of ARV, plus points and fees. Buy below the rule and the loan can cover all of the purchase and the rehab.", "El préstamo fix &amp; flip de ASAP llega hasta 65% del ARV. Un proyecto comprado con la regla del 70% tiene compra más reparaciones igual a 70% del ARV, así que el préstamo puede cubrir la mayor parte y usted aporta más o menos el último 5% del ARV, más puntos y cargos. Compre por debajo de la regla y el préstamo puede cubrir toda la compra y la obra.")]),
         ]),
    dict(slug="hard-money-loan-requirements", card=T("What you need to get a hard money loan", "Qué necesita para un préstamo de dinero privado"),
         title=T("Hard Money Loan Requirements: What to Send | ASAP Lending", "Requisitos de un Préstamo de Dinero Privado | ASAP Lending"),
         desc=T("What a hard money lender asks for on a fix and flip: the contract, a scope of work with costs, your ARV and comps, entity documents, insurance and your exit.", "Lo que pide un prestamista de dinero privado en un fix &amp; flip: el contrato, un alcance de obra con costos, su ARV y comparables, documentos de la entidad, seguro y su salida."),
         h1=T("What you need to get a hard money loan", "Qué necesita para un préstamo de dinero privado"),
         lead=T("A hard money loan is approved on the deal, so the paperwork is about the property and the plan. This is the list, and why each item is on it.", "Un préstamo de dinero privado se aprueba por el proyecto, así que los documentos tratan de la propiedad y el plan. Esta es la lista, y por qué está cada cosa."),
         secs=[
             (T("The property and the price", "La propiedad y el precio"),
              [T("Send the purchase contract, or the address and your offer price if you are not under contract yet. The loan is sized on the purchase price, the as-is value and the after repair value.", "Envíe el contrato de compra, o la dirección y su precio de oferta si aún no tiene contrato. El préstamo se calcula sobre el precio de compra, el valor actual y el valor después de reparar.")]),
             (T("A scope of work with costs", "Un alcance de obra con costos"),
              [T("List the work by line item with a cost for each. The scope sets your ARV, because the house is compared with homes finished to the same standard, and it becomes the schedule for your rehab draws.", "Enumere el trabajo por partidas con un costo para cada una. El alcance define su ARV, porque la casa se compara con otras terminadas al mismo nivel, y se convierte en el calendario de sus desembolsos de obra.")]),
             (T("Your ARV and the comps behind it", "Su ARV y los comparables"),
              [T("Tell us what you think the house will be worth and show the sales you based it on. We verify the ARV at no charge and return it in 24 to 48 hours after a complete submission.", "Díganos cuánto cree que valdrá la casa y muestre las ventas en que se basó. Verificamos el ARV sin costo y lo devolvemos en 24 a 48 horas después de una solicitud completa.")]),
             (T("Entity documents and insurance", "Documentos de la entidad y seguro"),
              [T("Loans are made to LLCs and other business entities, so have your articles, operating agreement and EIN ready. You will also need a builder's risk or hazard insurance policy on the property. Every principal of the borrowing entity personally guarantees the loan.", "Los préstamos se hacen a LLC y otras entidades de negocio, así que tenga listos su acta constitutiva, acuerdo operativo y EIN. También necesitará una póliza de riesgo de obra o de seguro de propiedad. Cada socio principal de la entidad garantiza personalmente el préstamo.")]),
             (T("Your exit", "Su salida"),
              [T("Say whether you will sell or refinance, and roughly when. The exit is how the loan gets repaid, so a deal without one is not ready to fund.", "Diga si va a vender o refinanciar, y más o menos cuándo. La salida es como se paga el préstamo, así que un proyecto sin salida no está listo para fondearse.")]),
             (T("What is not on the list", "Lo que no está en la lista"),
              [T("No W-2s and no tax returns. Applying does not pull your credit, and the application does not ask for a Social Security number. The loan is for investment property only, not a home you live in.", "Ni W-2 ni declaraciones de impuestos. Aplicar no consulta su crédito, y la solicitud no pide número de Seguro Social. El préstamo es solo para propiedades de inversión, no para la casa donde usted vive.")]),
         ]),
]


def guides_cards(skip=None):
    return "".join(
        '<a class="card" href="%s.html" style="text-decoration:none;color:inherit"><span class="num">%s</span><h3>%s</h3><div class="more"><span class="tlink">%s →</span></div></a>'
        % (g["slug"], T("GUIDE", "GUÍA"), g["card"], T("Read", "Leer")) for g in GUIDES if g["slug"] != skip)


def guide_page(g):
    def fn():
        LD.append({"@context": "https://schema.org", "@type": "Article", "headline": strip(tr(g["h1"])), "description": strip(tr(g["desc"])),
                   "datePublished": "2026-12-14", "inLanguage": LANG,
                   "author": {"@type": "Organization", "name": "ASAP Lending", "url": BASE},
                   "publisher": {"@type": "Organization", "name": "ASAP Lending", "logo": {"@type": "ImageObject", "url": BASE + "assets/icon-512.png"}},
                   "mainEntityOfPage": BASE + ("" if LANG == "en" else "es/") + g["slug"] + ".html"})
        body = "".join("<h2>%s</h2>%s" % (h, "".join("<p>%s</p>" % p for p in ps)) for h, ps in g["secs"])
        return subhero('<a href="guides.html">' + T("Investor guides", "Guías") + "</a>", "", g["h1"], g["lead"],
                       APPLY_BTN + '<a class="btn ghost" href="fix-and-flip.html#program-calculator">' + T("Run the numbers", "Haga los números") + "</a>") + """
<section style="padding-top:8px"><div class="wrap"><div class="prose guide">""" + body + """
  <p class="fine">""" + T("General information for real estate investors, not a quote or a commitment to lend. All financing is subject to underwriting, valuation and title review.", "Información general para inversionistas, no una cotización ni un compromiso de préstamo. Todo financiamiento está sujeto a evaluación, avalúo y revisión de título.") + """</p>
</div></div></section>
<section class="paper"><div class="wrap"><div class="shead"><span class="eyebrow">""" + T("Keep reading", "Siga leyendo") + "</span><h2>" + T("More investor guides", "Más guías para inversionistas") + '</h2></div><div class="grid g4 areas">' + guides_cards(g["slug"]) + "</div></div></section>" + band()
    return fn


def p_guides():
    return subhero(T("Investor guides", "Guías"), "", T("Investor guides: how flip loans really work", "Guías para inversionistas: cómo funcionan los préstamos de flip"),
                   T("Plain answers to the questions investors ask us most, written from our own published terms.", "Respuestas claras a las preguntas que más nos hacen los inversionistas, escritas con nuestros propios términos publicados."),
                   APPLY_BTN + CALC_BTN) + '\n<section><div class="wrap"><div class="grid g4 areas">' + guides_cards() + "</div></div></section>" + areas_block() + band()


PAGES.append(("guides", p_guides, T("Fix and Flip Loan Guides for Investors | ASAP Lending", "Guías de Préstamos Fix &amp; Flip | ASAP Lending"),
              T("Guides for real estate investors: how rehab draws work, hard money vs. a bank loan, what ARV is, how much cash a flip takes, the 70% rule and what a lender asks for.", "Guías para inversionistas: desembolsos de obra, dinero privado o banco, qué es el ARV, cuánto efectivo requiere un flip, la regla del 70% y qué pide un prestamista.")))
CRUMB["guides"] = "Investor Guides"
for _g in GUIDES:
    PAGES.append((_g["slug"], guide_page(_g), _g["title"], _g["desc"]))
    CRUMB[_g["slug"]] = strip(_g["h1"].split("||")[0].replace("[[", ""))


ORG = {"@context": "https://schema.org", "@type": "FinancialService", "name": "ASAP Lending", "url": BASE,
       "telephone": PHONE_T, "email": EMAIL, "logo": BASE + "assets/icon-512.png",
       "address": {"@type": "PostalAddress", "streetAddress": STREET, "addressLocality": "Kansas City", "addressRegion": "MO", "addressCountry": "US"},
       "areaServed": [s[1] for s in STATES],
       "description": "Independent broker arranging business-purpose real estate financing for investors: hard money fix and flip, construction and transactional funding.",
       "image": BASE + "assets/og.png", "priceRange": "$$",
       "knowsAbout": ["hard money loans", "fix and flip loans", "construction loans", "transactional funding"]}


def render(slug, fn, title, desc):
    global LD
    LD = [ORG]
    if slug in CRUMB:
        LD.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": CRUMB[slug], "item": BASE + slug + ".html"}]})
    if slug == "fix-and-flip":
        LD.append({"@context": "https://schema.org", "@type": "LoanOrCredit", "name": "Fix and flip loan", "loanType": "Business-purpose bridge loan for residential investment property",
                   "description": "Six-month interest-only fix and flip loan, up to 65% of after repair value and up to 100% of the rehab budget. Two options: 18% with no lender points, or 11% with 4 lender points.",
                   "loanTerm": {"@type": "QuantitativeValue", "value": 6, "unitCode": "MON"}, "currency": "USD",
                   "provider": {"@type": "FinancialService", "name": "ASAP Lending", "url": BASE}, "areaServed": [x[1] for x in STATES]})
    A = "assets/" if LANG == "en" else "../assets/"
    body = fn()
    en_url, es_url = BASE + (slug + ".html" if slug != "index" else ""), BASE + "es/" + slug + ".html"
    me = en_url if LANG == "en" else es_url
    ld = "\n".join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False) for x in LD)
    page = """<!DOCTYPE html>
<html lang="%(lang)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
%(robots)s<link rel="canonical" href="%(me)s">
<link rel="alternate" hreflang="en" href="%(en)s">
<link rel="alternate" hreflang="es" href="%(es)s">
<link rel="alternate" hreflang="x-default" href="%(en)s">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ASAP Lending">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(me)s">
<meta property="og:image" content="%(base)sassets/og.png">
<meta property="og:locale" content="%(loc)s">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0B0B0C">
<link rel="icon" href="%(A)sfavicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Libre+Franklin:wght@500;600;700&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="%(A)ssite.css">
%(ld)s
%(gtag)s</head>
<body>
%(header)s
<main>%(body)s</main>
%(footer)s
<script src="%(A)ssite.js"></script>
</body>
</html>
""" % dict(lang=LANG, title=title, desc=desc, me=me, en=en_url, es=es_url, base=BASE, A=A, ld=ld,
           robots=('<meta name="robots" content="noindex,follow">\n' if slug in NOINDEX else ""), loc=("en_US" if LANG == "en" else "es_US"),
           gtag=(("<script async src=\"https://www.googletagmanager.com/gtm.js?id=%s\"></script>\n<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());</script>\n" % GTAG_ID) if GTAG_ID.startswith("GTM-") else (("<script async src=\"https://www.googletagmanager.com/gtag/js?id=%s\"></script>\n<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','%s');</script>\n" % (GTAG_ID, GTAG_ID)) if GTAG_ID else "")),
           header=header(slug), body=body, footer=footer())
    out = tr(page).replace("@@A@@", A)
    if not SHOW_EMAIL:
        out = re.sub(r'\s*<li><a href="mailto:[^"]*">[^<]*</a></li>', '', out)
        out = re.sub(r'\s*<li><small>(?:Email|Correo electrónico)</small><a href="mailto:[^<]*</a></li>', '', out)
        out = re.sub(r'<div><dt>Email</dt><dd><a href="mailto:[^<]*</a></dd></div>', '', out)
        out = out.replace("email %s, call or text" % EMAIL, "call or text").replace("escriba a %s, llame" % EMAIL, "llame")
        out = out.replace("Email %s, call or text" % EMAIL, "Call or text").replace("Escriba a %s, llame" % EMAIL, "Llame")
        out = out.replace('"email": "%s", ' % EMAIL, "")
        assert EMAIL not in out, slug
    return out


def main():
    global LANG
    urls = []
    for LANG in ("en", "es"):
        d = OUT if LANG == "en" else os.path.join(OUT, "es")
        os.makedirs(d, exist_ok=True)
        for slug, fn, title, desc in PAGES:
            with open(os.path.join(d, slug + ".html"), "w", encoding="utf-8") as f:
                f.write(render(slug, fn, title, desc))
            urls.append((slug, LANG))
    LANG = "en"
    nf = render("404", lambda: subhero("404", "", "[[That page is not here||Esa página no está aquí]]", "[[The link may be old. Start from the homepage or go straight to the application.||El enlace puede ser viejo. Empiece en el inicio o vaya directo a la solicitud.]]", '<a class="btn arrow" href="index.html">[[Home||Inicio]]</a>'), "Page not found | ASAP Lending", "Page not found.")
    nf = nf.replace('href="assets/', 'href="%sassets/' % BASE).replace('src="assets/', 'src="%sassets/' % BASE)
    nf = re.sub(r'href="((?!https?:|tel:|#)[^"]+\.html[^"]*)"', lambda m: 'href="%s%s"' % (BASE, m.group(1)), nf)
    open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(nf)

    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    import datetime
    today = datetime.date.today().isoformat()
    for slug, lg in urls:
        if slug in NOINDEX:
            continue
        en, es = BASE + (slug + ".html" if slug != "index" else ""), BASE + "es/" + slug + ".html"
        sm.append('<url><loc>%s</loc><lastmod>%s</lastmod><xhtml:link rel="alternate" hreflang="en" href="%s"/><xhtml:link rel="alternate" hreflang="es" href="%s"/></url>' % (en if lg == "en" else es, today, en, es))
    sm.append("</urlset>")
    open(os.path.join(OUT, "sitemap.xml"), "w").write("\n".join(sm))
    open(os.path.join(OUT, "robots.txt"), "w").write("User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n" % BASE)
    for pre, tgt in (("", "calculator.html"), ("es/", "calculator.html")):
        u = BASE + pre + tgt
        open(os.path.join(OUT, pre, "dscr.html"), "w", encoding="utf-8").write('<!DOCTYPE html><html lang="%s"><head><meta charset="utf-8"><title>ASAP Lending</title><meta name="robots" content="noindex"><link rel="canonical" href="%s"><meta http-equiv="refresh" content="0; url=%s#dscr"></head><body><p><a href="%s#dscr">ASAP Lending</a></p></body></html>' % ("es" if pre else "en", u, tgt, tgt))
    print("built", len(urls) + 1, "pages")


main()
