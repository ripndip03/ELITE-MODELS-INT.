#!/usr/bin/env python3
"""Generates a static copy of www.elitemalemodels.com (texts, photos and links as published on Wix, Dec 2026)."""
import html, os, shutil, sys, json
from models import M, FB

OUT = sys.argv[1]
import time
VER = str(int(time.time()))
E = html.escape
EMAIL = "elitemalemodelsagency@gmail.com"
NEWS = "http://eepurl.com/btK6Un"

def img(i, w=1600, h=1600, fit="fill"):
    return f"https://static.wixstatic.com/media/{i}/v1/{fit}/w_{w},h_{h},al_c,q_85,enc_auto/{i}"

def L(slug):  # internal link
    return "index.html" if slug in ("", "/") else f"{slug}.html"

NAV = [("WELCOME", "", []), ("HOME", "male-companions", [("ABOUT", "about"), ("CONDITIONS", "conditions")]),
       ("EUROPE", "elite-male-europe-companion", [("ALICANTE ESCORTS", "alicante-vip-male-escorts"), ("BARCELONA ESCORTS", "luxury-male-escort-agency-barcelona"),
        ("PARIS ESCORTS", "paris-elite-male-escorts"), ("BUCHAREST ESCORTS", "bucharest-vip-male-escorts"), ("BUDAPEST ESCORTS", "budapest-escorts"),
        ("IBIZA  ESCORTS", "ibiza-escorts"), ("LONDON ESCORTS", "london-escorts"), ("MADRID ESCORTS", "madrid-vip-male-escorts"),
        ("MARBELLA ESCORTS", "marbella-escorts"), ("MALLORCA ESCORTS", "mallorca-escorts"), ("SEVILLA ESCORTS", "sevilla-escorts")]),
       ("DUBAI", "dubai-escorts", []), ("AMERICA", "amarican-luxury-male-companion", []), ("BOOK ONLINE", "book-online", []),
       ("VIP ACCESS", "vip-access", []), ("CASTING", "casting", [])]

def nav():
    out = []
    for name, slug, sub in NAV:
        s = "".join(f'<li><a href="{L(x)}">{E(n)}</a></li>' for n, x in sub)
        out.append(f'<li{" class=\"has-sub\"" if s else ""}><a href="{L(slug)}">{name}</a>{f"<button class=\"sub-t\" type=\"button\" aria-label=\"Submenu\" aria-expanded=\"false\">&#9662;</button><ul>{s}</ul>" if s else ""}</li>')
    return "".join(out)

HEADER = f'''<header>
<nav class="topnav"><a class="logo crest" href="index.html" aria-label="EMM – Elite Male Models"><svg viewBox="0 0 120 120" aria-hidden="true">
<defs>
 <linearGradient id="gA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9cf8c"/><stop offset=".3" stop-color="#c79a45"/><stop offset=".55" stop-color="#8c6522"/><stop offset=".75" stop-color="#c39a4e"/><stop offset="1" stop-color="#6e4c14"/></linearGradient>
 <linearGradient id="gE" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9c7834"/><stop offset=".5" stop-color="#6f5019"/><stop offset="1" stop-color="#4a330d"/></linearGradient>
 <linearGradient id="gS" x1="-1" y1="0" x2="0" y2="0" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="#fff6d6" stop-opacity="0"/><stop offset=".5" stop-color="#fffbe8" stop-opacity="1"/><stop offset="1" stop-color="#fff6d6" stop-opacity="0"/>
  <animate attributeName="x1" values="-1;1.2" dur="4.5s" repeatCount="indefinite"/><animate attributeName="x2" values="0;2.2" dur="4.5s" repeatCount="indefinite"/></linearGradient>
 <filter id="fD" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="1" dy="1.4" stdDeviation=".6" flood-color="#000" flood-opacity=".9"/></filter>
 <path id="arc" d="M18,60 a42,42 0 0 1 84,0"/>
</defs>
<circle cx="60" cy="60" r="56" fill="#0c0a08" fill-opacity=".55" stroke="url(#gA)" stroke-width="2.2"/>
<circle cx="60" cy="60" r="51" fill="none" stroke="url(#gA)" stroke-width=".7"/>
<circle cx="60" cy="60" r="56" fill="none" stroke="url(#gS)" stroke-width="2.4"/><circle cx="60" cy="60" r="51" fill="none" stroke="url(#gS)" stroke-width="1"/>
<path d="M60 1.5 l3 3.5 -3 3.5 -3 -3.5z M60 111.5 l3 3.5 -3 3.5 -3 -3.5z" fill="url(#gA)"/>
<text x="50" y="90" text-anchor="middle" class="cE" fill="url(#gE)">E</text><text x="50" y="90" text-anchor="middle" class="cE" fill="url(#gS)" fill-opacity=".55">E</text>
<g filter="url(#fD)"><text x="54.6" y="73" text-anchor="middle" class="cM" fill="url(#gA)" stroke="#3a2706" stroke-width=".5">MM</text>
<text x="54.6" y="73" text-anchor="middle" class="cM" fill="url(#gS)">MM</text></g>
<path d="M36 79 h48" stroke="url(#gA)" stroke-width=".8"/><path d="M57 79 l3 -2.5 3 2.5 -3 2.5z" fill="url(#gA)"/>
<text class="cT" fill="url(#gA)"><textPath href="#arc" startOffset="50%" text-anchor="middle">ELITE · MALE · MODELS</textPath></text>
</svg></a><button class="burger" aria-label="Menu" onclick="this.nextElementSibling.classList.toggle('open')">☰</button><ul>{nav()}</ul></nav>
<div class="hero" style="background-image:url('{img("bcb899_993368139df6445e92898a75f3d46678~mv2.jpg",1920,1100)}')" role="img" aria-label="Elegant male escorts in Warsaw, Luxury male companions in Athens, Elite male escort agency in Oslo, Sophisticated male escorts in Edinburgh, High-class male companions in Reykjavik, Premier male escort services in Luxembourg City, Exclusive male escorts in Riga, Upscale male companions in Vilnius, Refined male escort agency in Tallinn, Distinguished male escorts in Bucharest, Top-tier male companions in Sofia">
<div class="band"><a href="index.html">ELITE &nbsp;MALE MODELS</a></div></div>
<div class="contactbar"><a href="mailto:{EMAIL}"><span class="pill pill-mail">{EMAIL}</span></a><a href="tel:+34 600 097 577"><span class="pill pill-phone">+34 655 273 574</span></a><a href="mailto:{EMAIL}"><span class="pill pill-vip">Members Area - Request Access</span></a></div>
</header>'''

FOOTER = f'''<footer style="background-image:url('{img("bcb899_4e368bfd0c7e4c2a937a512bbd41e77b~mv2.jpg",1920,424)}')">
<div class="ov"></div><div class="in">
<div class="icons"><a href="https://twitter.com/eliteescortsvip" target="_blank" rel="noopener"><img src="{img("01ab6619093f45388d66736ec22e5885.png",112,112)}" alt="Twitter" width="56" height="56"></a>
<a href="dubai-escorts.html"><img src="{img("18a15b_aeee0333120847cbbaafbcea4313bdbd~mv2.png",190,90)}" alt="4637877804.png" width="95" height="45"></a></div>
<p class="kw"><a href="elite-male-europe-companion.html">ESCORTS EUROPE</a> | <a href="luxury-male-escort-agency-barcelona.html">MALE ESCORTS BARCELONA</a> | <a href="index.html">ESCORTS IBIZA</a> | <a href="index.html">ESCORTS LONDON</a> | <a href="madrid-vip-male-escorts.html">ESCORTS MADRID</a> | <a href="ibiza-escorts.html">ESCORTS MARBELLA</a> | <a href="index.html">ESCORTS MILAN</a> | <a href="index.html">ESCORTS ROME</a> | <a href="index.html">ESCORTS VIENNA</a></p>
<p class="copy">COPYRIGHT © ELITEMODELSVIP.COM. <a href="male-companions.html">LUXURY ESCORT AGENCY</a>. <a href="conditions.html">TERMS</a> | <a href="privacy-policy.html">PRIVACY</a> | <a href="network.html">NETWORK</a></p>
</div></footer>'''

def newsletter(white=False, bg=None):
    st = f' style="background:{bg}"' if bg else ""
    col = ' style="color:#fff"' if white else ""
    return f'<section class="newsletter"{st}><h2{col}>Receive Our Newsletter</h2><a class="btn btn-line" href="{NEWS}" target="_blank" rel="noopener">JOIN MAILING LIST</a></section>'

BOOKNOW = f'<section class="booknow"><a class="btn btn-gold" href="{NEWS}" target="_blank" rel="noopener">BOOK ONLINE</a></section>'

def page(slug, title, meta, body):
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(meta)}">
<link rel="canonical" href="https://www.elitemalemodels.com/{slug}">
<link rel="stylesheet" href="style.css?v={VER}">
</head>
<body>
{HEADER.replace(f'<a href="{slug}.html">', f'<a class="on" href="{slug}.html">', 1) if '<ul' else HEADER}
<main>
{body}
</main>
{FOOTER}
<script>(function(){{var w=document.querySelector('.slwrap');if(!w)return;var s=w.querySelector('.slider'),t;
function step(){{var i=s.querySelector('img');return i?i.getBoundingClientRect().width+10:300}}
function go(d){{var max=s.scrollWidth-s.clientWidth-2;if(d>0&&s.scrollLeft>=max)s.scrollTo({{left:0,behavior:'smooth'}});else if(d<0&&s.scrollLeft<=2)s.scrollTo({{left:max,behavior:'smooth'}});else s.scrollBy({{left:d*step(),behavior:'smooth'}})}}
w.querySelector('.sl-next').onclick=function(){{go(1);rs()}};w.querySelector('.sl-prev').onclick=function(){{go(-1);rs()}};
function rs(){{clearInterval(t);t=setInterval(function(){{go(1)}},3500)}}
w.addEventListener('mouseenter',function(){{clearInterval(t)}});w.addEventListener('mouseleave',rs);
s.addEventListener('touchstart',function(){{clearInterval(t)}},{{passive:true}});s.addEventListener('touchend',rs);rs()}})();</script>
<script>(function(){{var n=document.querySelector('.topnav');if(!n)return;
n.querySelectorAll('.sub-t').forEach(function(b){{b.addEventListener('click',function(e){{e.preventDefault();var li=b.parentNode,o=li.classList.toggle('sub-open');b.setAttribute('aria-expanded',o)}})}});
var touch=window.matchMedia('(hover:none)');
n.querySelectorAll('li.has-sub>a').forEach(function(a){{a.addEventListener('click',function(e){{if(!touch.matches||window.innerWidth<=700)return;var li=a.parentNode;
if(!li.classList.contains('sub-open')){{e.preventDefault();n.querySelectorAll('li.sub-open').forEach(function(x){{x.classList.remove('sub-open')}});li.classList.add('sub-open')}}}})}});
document.addEventListener('click',function(e){{if(!n.contains(e.target))n.querySelectorAll('li.sub-open').forEach(function(x){{if(window.innerWidth>700)x.classList.remove('sub-open')}})}})}})();</script>
<script>(function(){{if(!window.matchMedia('(hover:none)').matches||!('IntersectionObserver' in window))return;
var io=new IntersectionObserver(function(es){{es.forEach(function(e){{e.target.classList.toggle('inview',e.intersectionRatio>=.75)}})}},{{threshold:[0,.75,1]}});
document.querySelectorAll('.card,.goldimg,.goldframe').forEach(function(el){{io.observe(el)}})}})();</script>
<div id="agegate" class="agegate" role="dialog" aria-modal="true" aria-labelledby="agegate-t" hidden>
 <div class="agebox">
  <h2 id="agegate-t" class="t-title">Welcome</h2>
  <p>Disclaimer: Please be advised that this website contains content and images not suitable for children. If you are under the age of 18 or are offended by adult-oriented websites please browse elsewhere. By choosing to continue past this page, you release and discharge the owner of this website and all parties involved with the creation, maintenance and hosting of this website of any and all liability which may arise from your actions.</p>
  <div class="agebtns"><button class="btn btn-gold" id="age-yes">YES, I AM OVER 18</button><a class="btn btn-line" id="age-no" href="https://www.google.com">NO, I AM UNDER 18</a></div>
 </div></div>
<script>(function(){{var g=document.getElementById('agegate');try{{if(localStorage.getItem('emm_age18')==='1')return}}catch(e){{}}
g.hidden=false;document.documentElement.style.overflow='hidden';
document.getElementById('age-yes').onclick=function(){{try{{localStorage.setItem('emm_age18','1')}}catch(e){{}}g.classList.add('out');document.documentElement.style.overflow='';setTimeout(function(){{g.hidden=true}},500)}};}})();</script>
</body>
</html>
'''
    with open(os.path.join(OUT, L(slug)), "w", encoding="utf-8") as f:
        f.write(doc)

def ps(items, cls="", style=""):
    return "".join(f'<p class="{cls}" style="{style}">{x}</p>' for x in items)

def bgsec(i, inner, h=None, extra="", w=1920, hh=1200, parallax=True):
    hs = f"min-height:{h}px;" if h else ""
    return f'<section class="bg{" parallax" if parallax else ""}" style="background-image:url(\'{img(i, w, hh)}\');{hs}{extra}">{inner}</section>'

# ------------------------------------------------------------------ WELCOME (/)
page("", '"Elite Male Models: International Luxury Male Companions Agency."',
     "Elite Male Models: International Luxury Male Companions Agency. Discretion, privacy, exclusivity, professionalism and safety.",
          '''<section style="padding:120px 0 70px"><div class="wrap c" style="max-width:840px;font-size:12px">
<p>top escorts Europe, top escort models, model escort agency, luxury escort agency, famous celebrity escorts, porn star escort agency, elite escorts Prague, top escorts Mykonos, Only Fans agency, Rome escort agency, travel vacation escorts, BDSM escort agency</p><p>&#8203;</p>
<p>elite escorts Madrid, Madrid escort agency, international travel escorts, London outcall escorts, London high-class escorts, luxury London escort agency, VIP London escorts, elite escorts London, elite escorts Marbella, elite escorts Berlin, VIP escorts Lugano, Monaco VIP escorts, Milan escort agency, Vienna VIP escorts, elite escorts Vienna, elite escorts Singapore, elite escorts Ibiza, Hong Kong VIP escorts, elite escorts Dubai, VIP escorts Cannes, elite escorts Maldives, elite escorts Geneva, elite escorts Zurich</p><p>&#8203;</p>
<p>Barcelona outcall escorts, Barcelona high-class escorts, elite escorts BCN, elite Barcelona escorts, VIP escorts Barcelona, Barcelona VIP escort agency, escort girls BCN, top escorts Barcelona, Barcelona call girls, Barcelona escort agency, top model escorts Barcelona, escorts Barcelona, luxury escorts Barcelona, BDSM escorts Barcelona</p>
</div></section>''' + newsletter())

# ------------------------------------------------------------------ HOME (/male-companions)
featured = ["bcb899_671f82a6e04e433a8a7ffc3bd2b5bb6e~mv2.png", "bcb899_91a11be21ffb469d967848d9a030307d~mv2.jpg", "bcb899_5053f709cab645c3b999e3662cd3e2e1~mv2.jpg",
            "bcb899_cabebf3d83cb4bab84bd4924da83588d~mv2.png", "bcb899_b4a93948eb7741dd92feabd277ce93bf~mv2.jpg"]
page("male-companions", '"Elite Male Models: Europe\'s Premier Escort Boys Agency, Leading Worldwide."',
     "Encounter sophistication and exclusivity with upscale male luxury companions, renowned adult stars, high-class gigolos, and VIP male models at Elite Male Models – the unparalleled Male Escort Agency reigning in Europe and across the globe. Immerse yourself in the epitome of refined and exclusive experiences.",
     bgsec("bcb899_56f86c7f8e284dbe99765efee46417cb~mv2.jpg", '''<div class="wrap c" style="padding:150px 14px 120px">
<h2 class="t-title" style="font-size:52px">High Class Escort Companions &amp; Exclusive Male Models in Europe and Worldwide</h2>
<p style="font-size:20px;font-weight:700;margin-top:36px">Imagine your ideal male escort companion. A handsome, intelligent and friendly male escort who always looks amazing whether for a causal meeting or for a classy dinner date. Meet the best Barcelona male escorts, Madrid male escorts, London male escorts and more! Welcome to Elite Male Models, the Nº1 Male Escort Agency in Spain and Europe.</p></div>''', 763) +
     '<section class="c" style="padding:36px 14px 42px"><h2 class="t-title" style="font-size:54px">Featured Exclusive Male Companions</h2></section>' +
     '<section class="cols5" style="display:grid;grid-template-columns:repeat(5,1fr);gap:12px;padding:0 12px;height:877px">' +
     "".join(f'<img class="goldimg" src="{img(i, 404, 1754)}" alt="" loading="lazy" style="width:100%;height:100%;object-fit:cover">' for i in featured) + '</section>' +
     '<section class="c" style="padding:37px 0 40px"><a class="btn btn-line" href="elite-male-europe-companion.html" style="width:340px;height:68px">VIEW EUROPE MODELS</a></section>' +
     bgsec("bcb899_b6a36c9d67c242acb45da4f1ab913c92~mv2.jpg", '''<div class="wrap c" style="color:#fff;padding:62px 14px 70px;font-size:18px">
<h2 class="t-title" style="font-size:42px;margin-bottom:28px">Our Male Escort Agency represents the most outstanding companions around the world since 2013.</h2>
<p style="font-weight:700">Welcome to a realm of unparalleled sophistication and refinement in the world of male companionship. Our commitment is to redefine the standards of escort services, and we proudly introduce our exclusive collection of luxury male escorts who not only possess striking looks but also exude professionalism. Prepare to embark on an exquisite journey, as our distinguished escorts guarantee an unforgettable experience that surpasses all expectations, ensuring your desire to return.</p>
<p>Our VIP male escorts represent a unique companion service, embodying a distinctive class of escort that caters to individuals of discerning taste. If you are a connoisseur of refined companionship, our carefully curated selection showcases the epitome of "gentleman" looks and manners, setting a new benchmark for excellence in major European cities.</p>
<p>These elite models boast an impressive array of qualities, beginning with their irresistible charm and affable, easy-going personalities. Despite their undeniable attractiveness, they remain grounded individuals, radiating approachability and authenticity.</p>
<p style="font-weight:700">Indulge in the privilege of VIP-oriented escort services tailored for the most discerning clientele. Whether you require a charismatic escort to accompany you to a high-profile party or corporate function, our male escorts, with their warm demeanor, elegant appearance, and captivating smiles, are certain to leave a lasting impression on everyone they encounter.</p>
<p style="font-weight:700">For those seeking upscale male companions, we simplify the process of finding your ideal match. Our goal is to facilitate a genuine connection, ensuring that your time spent with our escort companions becomes an exceptionally memorable experience. Explore our exquisite selection of Elite Male Models, and envision the possibility of meeting your perfect companion today. Elevate your standards and embrace the epitome of luxury with our unparalleled male escort services.</p></div>''', 793) +
     newsletter())

# ------------------------------------------------------------------ ABOUT
def cols3(left, mid, right, h=None):
    hs = f"min-height:{h}px;" if h else ""
    return (f'<section class="cols3" style="display:grid;grid-template-columns:253px 1fr 253px;{hs}">'
            f'<div class="sideimg bg" style="background-image:url(\'{img(left, 506, 1800)}\')"></div><div style="padding:63px 20px">{mid}</div>'
            f'<div class="sideimg bg" style="background-image:url(\'{img(right, 506, 1800)}\')"></div></section>')

services = ["Exclusive Meetings with Luxury Companions", "Outcalls to hotels", "Outcalls to private homes (only for VIP CLIENTS)", "National trips / International trips",
            "Morning outcall bookings (9am-midday)", "Companion for lunches, dinners, etc.", "City tour guides", "Luxury Car Rentals",
            "Event Managament Services &amp; Image Hostesses", "Private parties and all kinds of private events"]
member = ["VIP Accommodation in Luxury Villas &amp; Hotels", "Limousines and High End Cars", "Yacht and private jet renting", "Restaurants &amp; Clubbing",
          "Tour Guides &amp; Personal Shopper", "Event VIP Organization.", "Priority Bookings", "Access to VIP Members Gallery"]
ul = lambda xs: '<ul style="list-style:none;font-size:22px;line-height:1.35">' + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
RAL = "font-family:Raleway,sans-serif;font-weight:700"
page("about", "Elite Male Models | Nº1 Male Escort Agency Worldwide",
     "\"At Elite Male Models, we redefine excellence through our unwavering commitment to security, privacy, and professionalism for our discerning clientele. Our portfolio features the epitome of exclusivity, presenting the most private and distinguished models from Spain and Europe—reserved solely for our elite customers.\"",
     cols3("bcb899_89d6a0fa4b394c81942480d1ba20d47b~mv2.jpg", f'''<div class="c"><h2 style="{RAL};font-size:40px">OUR AGENCY REPRESENTS THE MOST EXCLUSIVE MALE COMPANIONS</h2>
<p class="grey" style="font-size:20px;font-weight:700;margin-top:18px">Elite Male Models is a luxury male escort agency for those ladies who want to enjoy an exquisite male company. Our work code is based on discretion, respect and professionalism , we seek to personalize the wishes of our customers . We continue to improve and strive to improve and grow in order to offer the best luxury company service. We intend that customers enjoy our portfolio of luxury companions exclusively chosen for their excellence and elegance , our companions exceed expectations and will realize all those hidden fantasies in the most sensual and professional way possible.</p>
<p class="grey" style="font-size:20px;font-weight:700;margin-top:28px">Maintaining a high level of privacy and professionalism are our top priority, our companions are thoroughly verified and interviewed to offer the best option to our customers. For this reason, in addition to our strict privacy policy, we offer a Confidentiality Agreement (NDA) to all VIP members who request it.</p></div>''',
           "bcb899_0448250dc748450990e0381377306c97~mv2.jpg", 895) +
     bgsec("bcb899_8f369c7c035a4ff081f030be6fd26ded~mv2.jpg", f'''<div class="wrap c" style="padding:88px 14px 80px">
<h2 style="{RAL};font-size:65px">MALE COMPANIONS WORLDWIDE</h2>
<h4 style="font-family:'Open Sans',sans-serif;font-size:30px;margin-top:12px">WE PROVIDE ELITE MALE COMPANIONS &amp; FAMOUS ESCORT MODELS ON REQUEST FOR OUR VIP CLIENTS.</h4>
<h4 class="grey" style="font-size:22px;margin:30px 0 14px">VIP SERVICES</h4>{ul(services)}
<h4 class="grey" style="font-size:22px;margin:40px 0 14px">VIP MEMBER SERVICES</h4>{ul(member)}</div>''', 1145) +
     cols3("bcb899_cf19d6f46155401a8394e35717a5a4a1~mv2.jpg", f'''<div class="c"><h2 style="{RAL};font-size:53px">TOP MALE ESCORT AGENCY</h2>
<h4 class="grey" style="font-size:20px;margin-top:16px">MEET THE MOST EXCLUSIVE MALE ESCORTS FROM ALL OVER THE WORLD AT ELITE MALE MODELS</h4>
<p class="grey" style="font-size:20px;font-weight:700;margin-top:28px">We love to keep you updated and social media is the best way to do it, since many companionship agencies around the world are not using genuine pictures, at Elite Male Models Agency International we want to provide our clients trustworthy and reliable services, for this reason we are the first companionship agency in the world who provides real natural pictures and videos of our exclusive elite model companions from around the world, at our Twitter account @elitemalemodels you will find exclusive self-made videos of our VIP models, natural selfies, making of pictures of the models photo shootings and much more!</p>
<p class="grey" style="font-size:20px;font-weight:700;margin-top:28px">Our VIP escort agency and our elite escorts provide a exceptional, personalized experience, during which our secret clients can feel spoiled and appreciated, be aware that don't provide full time by-the-hour escorts. The luxury agency is available to assess your every query and tailor your appointment perfectly for you according your requests and desires. Whether organizing dates with top models for social events or making international travel arrangements, when you're a valued secret client of our millionaire companionship service, we're here as your personal service agency, to make your time with our ladies as pleasant and stress-free as possible, keeping always your private meetings and personal details in the strictest confidentiality. Be delighted at the refreshing high quality of Elite Male Models International.</p></div>''',
           "bcb899_5e9420e39a944e5683e038bd29ec8dbb~mv2.jpg", 1196) +
     newsletter())

# ------------------------------------------------------------------ CONDITIONS
def block(h, *paras, bold=None, cls="grey"):
    out = f'<h4 class="blue" style="margin-top:44px">{h}</h4>'
    for i, p in enumerate(paras):
        b = "font-weight:700;" if (bold and i in bold) else ""
        out += f'<p class="{cls}" style="font-size:18px;{b}">{p}</p>'
    return out
page("conditions", '"Elite Male Models: Europe\'s Premier Escort Boys Agency, Leading Worldwide."',
     "\"At Elite Male Models, we redefine excellence through our unwavering commitment to security, privacy, and professionalism for our discerning clientele. Our portfolio features the epitome of exclusivity, presenting the most private and distinguished models from Spain and Europe—reserved solely for our elite customers.\"",
     '''<section><div class="wrap c" style="padding:63px 14px 90px"><h2 class="t-title" style="font-size:55px">ESCORTS BOOKING CONDITIONS</h2>''' +
     block("RESPECT OUR MODEL’S PRIVACY", "Please understand that our Elite Male Companion’s have chosen to be represented by an agency and for that reason, we make all of the arrangements. A small minority of our customers do try to obtain the personal contact details of the agency escorts, especially during their first date and sometimes with unseemly persistence. For this reason, the models and the agency mutually agree to sign a \"Convention\", including a clause covering exclusive representation rights, confidentiality and respect for private life. It also represents an important guarantee that respect will be shown for your private sphere. We formally decline all responsibility should problems arise as a result of private information being divulged by you or the escort companion.").replace('<h4 class="blue"', '<p class="blue"').replace("</h4>", "</p>", 1) +
     block("BOOKING REQUIREMENTS", "If the booking takes place in a hotel we will require your full guest name with which you registered your hotel room booking, hotel address, room number and a contact phone where we can reach you prior and during the meeting. If you are a new client our agency staff will verify that the data provided is correct by calling to your hotel room. Discretion and privacy are always assured.").replace('<h4 class="blue"', '<p class="blue"').replace("</h4>", "</p>", 1) +
     '</div></section>' +
     bgsec("bcb899_2d74fcb3a5b345d18ff578468232b2d3~mv2.jpg", '<div class="wrap c" style="max-width:860px;padding:38px 14px 80px">' +
           block("TRAVEL BOOKING CONDITIONS", "For travel assignments or bookings longer than 6h. a 50% deposit plus travel expenses are required to confirm your reservation. Cancellations are free of charge up until 48 hours before your meeting. Should you have already sent us a deposit, we will keep as a credit for your future booking, or alternatively you can get a full refund. Cancellations with less than 48 hours notice will be subject to a full cancellation fee which will be paid to the model as compensation. If model cancels the booking, yet luckily very rare. Should you have already sent us a deposit you can either choose to be refunded, or for us to keep it for you as credit for a future booking.", bold=[0], cls="") +
           block("CANCELLATIONS IN TOWN AREA", "If on her arrival the model is clearly not suitable for you, you have the right to cancel the date within the first 10 minutes by calling the agency or by asking the model to call the agency in your presence. For such cases, we will ask you to cover only the effective travel costs or to give him 100€ in compensation for dates in the town area. Should the model wish to cancel the date for whatever reason she is entirely free to do so, but she must inform the agency immediately in your presence. In town cancellations due unexpected changes in your schedule must be done at least 4h before the scheduled meeting, last minute cancelations are not acceptable as many of our models have busy scheduled agendas, please keep that in mind before making a reservation as cancellation fees may apply. In case of no-show by client's side, the client will be banned and won't able to book again with Elite Models VIP.", bold=[0], cls="") +
           block("RIGHT OF ADMISSION RESERVED", "Please ensure you approach the agency staff and the models with a polite behavior. We are very selective, and will have no hesitation to politely decline your booking request if you are not behaving respectfully. We reserve the right to refuse the meeting request of any client. Our agency caters only for the most refined VIP clientele. Our high class companions definitely have no need or desire to be \"busy\", they prefer to meet with just a select few educated and respectful clients, for mutually enjoyable dates.", bold=[0], cls="") +
           '</div>', 958) +
     '<section><div class="wrap c" style="padding:20px 14px 60px">' +
     block("BEST RATE GUARANTEE", "Elite Male Models provides luxury male companions at a price according to our high quality.", "If you see any of our models published on another website at a lower cost, we would appreciate that you get in touch with us. Our agency guarantees always the best rates. In case you find a different rate elsewhere, considering same model and conditions, please advise us so we will match the conditions.", bold=[0]) +
     block("GENERAL CONDITIONS", "Elite Male Models Agency do not provide any illegal or immoral services. The payment is only for the limited time spent with our male companions, anything else that may happen is a matter of choice between two consenting adults. Anything outside of the agreed time is not part of the deal. We hold no responsibility for the conduct of parties. Therefore we cannot be held responsible or accountable for the actions of the involved parties or for any situation that results during or at any time after the appointment/booking and as such the above mentioned parties are responsible for their own actions. Elite Male Models Agency cannot be held liable. Every one of the companions is responsible for themselves and independent. Filming or the taking of photographs of the model is strictly forbidden, unless otherwise agreed upon with the agency on the model’s behalf. The deal is valid only for the client and not for any third party. The content of this website addresses exclusively to persons, who are 18 years or older. This website is a promotional platform for companionship providers and models are booked for social engagements or companionship only.", "IF YOU HAVE ANY QUESTION OR REQUEST, PLEASE DON'T HESITATE TO ASK US.", bold=[0, 1]) +
     '</div></section>' + newsletter())

# ------------------------------------------------------------------ CITY / GALLERY PAGES
def city(slug, title, meta, h1, cards):
    g = "".join(f'<a class="card" href="{L(href)}"><img src="{img(i, 484, 950)}" alt="{E(n)}" loading="lazy"><span>{E(n)}</span></a>' for i, n, href in cards)
    page(slug, title, meta, f'<h1 class="page">{h1}</h1><section><div class="grid">{g}</div></section>' + BOOKNOW + newsletter())

B = "bcb899_"
EU_META = "\"At Elite Male Models, we redefine excellence through our unwavering commitment to security, privacy, and professionalism for our discerning clientele. Our portfolio features the epitome of exclusivity, presenting the most private and distinguished models from Spain and Europe—reserved solely for our elite customers.\""
city("elite-male-europe-companion", "\"Elite Male Models | Unveiling VIP Luxury Male Gigolos Across Europe and Worldwide\"", EU_META, "MALE MODELS IN EUROPE", [
    (B+"1947510f1a2e4ed8a6ca3b234f1113f7~mv2.jpeg", "JUAN LUCHO | BARCELONA", "juan-lucho-escort"),
    (B+"3c500f9732134919bbabdbab542c6433~mv2.jpg", "CHRIS | MALLORCA", "chris-luxury-male-companion-mallorca"),
    (B+"2124803ffa22489d96dbae30c7d0faa3~mv2.jpg", "ANTONIO| BARCELONA", "antonio-exclusive-escort-barcelona"),
    (B+"b261dd3b80c64f4da53f548dff5ad509~mv2.jpg", "LUCA | LONDON", "luca-luxury-male-model-london-thailand"),
    (B+"2a75871504944f1d9627302c56d6b0e5~mv2.jpg", "ANDRES | IBIZA", "andres-escort-ibiza"),
    (B+"cebb3a7b056c4cb5baef0b0cc82d4642~mv2.jpg", "EDSON | IBIZA", "edson-escort-ibiza"),
    (B+"3cbb6295d5c7496aa998bdf8acac0fca~mv2.jpg", "BRYAN | ALICANTE", ""),
    ("cd43b6_75e4f08cf82c4f9caed883f5dd7bad7b~mv2.jpg", "KARLO | MADRID", "karlo-escort-madrid"),
    (B+"b56f4868e44d4367a8955b06c5586f92~mv2.jpg", "LUKE | LONDON", "luke-exclusive-escort-london"),
    (B+"8b27342365904d58ba7dc63e790bd6f2~mv2.jpeg", "HUGO | MARBELLA, SEVILLA", "lorenzo-vip-male-escort-sevilla"),
    (B+"96e1d68785b44478815205cb03a3c027~mv2.jpg", "ANTON| MADRID", "anton-luxury-male-escort-madrid"),
    (B+"15c25dc66ea44098ade240eff4be206f~mv2.jpg", "DRAGOMIR| BUCHAREST", "gonzalo-vip-male-escort-porto"),
    (B+"a50703f1257247118a860f877995f1cf~mv2.jpg", "JIMMY BUD | BUDAPEST", "jimmy-luxury-male-escort-budapest"),
    (B+"5137ed1a81924718ace0de00f7ab6fbe~mv2.jpg", "TOMMY CABRIO |BARCELONA", "tommy-barcelona-luxury-male-escort"),
    (B+"f44179a8a0ff4a5caad8d2de9065d964~mv2.jpg", "BRADY BUD |MADRID, BUDAPEST", "brady-budapest-luxury-male-companion"),
    (B+"28955b5b25774f53878ab89148b11eb6~mv2.jpg", "DAVID | BARCELONA", "david-barcelona-luxury-male-companion"),
    (B+"131b1999fda641118786a2aa97e81b13~mv2.jpg", "ADRIAN | BARCELONA", "adrian-elite-male-escort-barcelona"),
    (B+"4e02c098f2934d2fb92f02d6fdfa3ff4~mv2.jpg", "ALEXANDER |PARIS", "alexander-elite-male-escorts-paris"),
    (B+"3d19dd7518ec40148c42d4df254a8f69~mv2.jpg", "PABLO |BARCELONA", "pablo-barcelona-premium-male-escort"),
    (B+"dddcf8970e004f2f876e0b275e46d462~mv2.jpg", "ANDREW |MADRID", "andrew-luxury-male-companion-madrid"),
    (B+"3dcf288343404077af514796f1e93d51~mv2.jpg", "LUCA | MADRID", "luca-luxury-male-model-madrid"),
    (B+"8114f93a141843318cddf60852e95fdf~mv2.jpg", "LOUIS | LONDON", "louis-vip-male-escort-london"),
    (B+"1963d9a732604ee791187dd5faa48acd~mv2.jpg", "SERGEI | MADRID", "sergei-luxury-male-companionship-madrid"),
    (B+"29667ae1cd124640a494af8de3361d91~mv2.jpg", "ZION | IBIZA", "zion-luxury-male-escort-ibiza"),
    (B+"6ee9c8aa83774c10b54790ccafbd5bfa~mv2.jpg", "CHRIS | BARCELONA", "chris-elite-male-companion-barcelona"),
    (B+"940b5d3c29ad4c3aa04e8341e35a9f41~mv2.jpg", "LORENZO | SEVILLA", "lorenzo-vip-male-escort-sevilla"),
    (B+"88ac9fde38c04e6bb7b3cd45a77de390~mv2.jpg", "PEDRO | PARIS", "pedro-vip-male-escort-paris"),
    (B+"5b7c20197c01488e8a29d233ab1fbd2d~mv2.jpg", "CRIS | DUBAI - MARBELLA", ""),
])
city("alicante-vip-male-escorts", "\"Elite Male Models | Exquisite VIP Luxury Male Gigolos in Alicante and Worldwide\"", EU_META, "MALE MODELS IN ALICANTE",
     [(B+"3cbb6295d5c7496aa998bdf8acac0fca~mv2.jpg", "BRYAN | ALICANTE", "")])
city("luxury-male-escort-agency-barcelona", "\"Elite Male Models | Premier Luxury Companions in Barcelona and Beyond\"",
     "\"At Elite Male Models, we embody security, privacy, and professionalism, providing an unmatched experience for our exclusive clientele. Our portfolio features the finest models in Barcelona, meticulously curated for discerning clients across Spain and Europe.\"", "MALE MODELS IN BARCELONA", [
    (B+"e1f3606eaff749a29ff3bb8964373a5f~mv2.jpg", "JUAN LUCHO | BARCELONA", "juan-lucho-escort"),
    (B+"5137ed1a81924718ace0de00f7ab6fbe~mv2.jpg", "TOMMY CABRIO | BARCELONA", "tommy-barcelona-luxury-male-escort"),
    (B+"2124803ffa22489d96dbae30c7d0faa3~mv2.jpg", "ANTONIO| BARCELONA", "antonio-exclusive-escort-barcelona"),
    (B+"28955b5b25774f53878ab89148b11eb6~mv2.jpg", "DAVID | BARCELONA", "david-barcelona-luxury-male-companion"),
    (B+"131b1999fda641118786a2aa97e81b13~mv2.jpg", "ADRIAN| BARCELONA", "adrian-elite-male-escort-barcelona"),
    (B+"f12f321b7bd946e68f74e1d781466ad1~mv2.jpg", "MARCO| BARCELONA", "marco-vip-male-companion-dubai"),
    (B+"3d19dd7518ec40148c42d4df254a8f69~mv2.jpg", "PABLO| BARCELONA", "pablo-barcelona-premium-male-escort"),
    (B+"6ee9c8aa83774c10b54790ccafbd5bfa~mv2.jpg", "CHRIS| BARCELONA", "chris-elite-male-companion-barcelona")])
city("paris-elite-male-escorts", "\"Elite Male Models | Premier VIP Luxury Male Gigolos in Paris and Worldwide\"",
     "\"At Elite Male Models, we are synonymous with security, privacy, and professionalism, offering an unparalleled experience to our exclusive clientele. Our portfolio showcases the most exclusive Barcelona models in Spain and Europe, exclusively curated for our elite customers.\"", "MALE MODELS IN PARIS", [
    (B+"4e02c098f2934d2fb92f02d6fdfa3ff4~mv2.jpg", "ALEXANDER | PARIS", "alexander-elite-male-escorts-paris"),
    (B+"88ac9fde38c04e6bb7b3cd45a77de390~mv2.jpg", "PEDRO | PARIS", "alexander-elite-male-escorts-paris")])
city("bucharest-vip-male-escorts", "Elite Male Models | VIP Luxury Male Gigolos in Bucharest and Worldwide",
     "\"At Elite Male Models, we embody security, privacy, and professionalism, delivering an unparalleled experience for our exclusive clientele. Explore our portfolio featuring the most exclusive Bucharest models in Spain and Europe, exclusively curated for our discerning elite customers.\"", "MALE MODELS IN BUCHAREST", [
    (B+"15c25dc66ea44098ade240eff4be206f~mv2.jpg", "DRAGOMIR | BUCHAREST", "dragomir-bucharets-escorts")])
BUD_META = "\"At Elite Male Models, we epitomize security, privacy, and professionalism, ensuring an unmatched experience for our esteemed clientele. Discover our carefully curated portfolio showcasing the most exclusive Budapest models in Spain and across Europe, tailored exclusively for our discerning elite patrons.\""
city("budapest-escorts", "Elite Male Models | VIP Luxury Male Gigolos in Budapest and Worldwide", BUD_META, "MALE MODELS IN BUDAPEST", [
    (B+"a50703f1257247118a860f877995f1cf~mv2.jpg", "JIMMY BUD | BUDAPEST", "jimmy-luxury-male-escort-budapest"),
    (B+"f44179a8a0ff4a5caad8d2de9065d964~mv2.jpg", "BRADY BUD | MADRID, BUDAPEST", "brady-budapest-luxury-male-companion")])
IBZ_T = "\"Elite Male Models | Ibiza's Premier Male Escort Boys Agency, Setting the Standard Worldwide\""
IBZ_M = "\"Indulge in the epitome of luxury with elite Ibiza male companions, renowned adult stars, and VIP gigolo models at Elite Male Models—the unrivaled Male Escort Agency in Ibiza and worldwide. Elevate your experiences to a level of unparalleled sophistication.\""
IBZ = [(B+"2a75871504944f1d9627302c56d6b0e5~mv2.jpg", "ANDRES | IBIZA", "andres-escort-ibiza"),
       (B+"cebb3a7b056c4cb5baef0b0cc82d4642~mv2.jpg", "EDSON | IBIZA", "edson-escort-ibiza"),
       (B+"29667ae1cd124640a494af8de3361d91~mv2.jpg", "ZION | IBIZA", "zion-luxury-male-escort-ibiza")]
city("ibiza-escorts", IBZ_T, IBZ_M, "MALE MODELS IN IBIZA", IBZ)
city("marbella-escorts", IBZ_T, IBZ_M, "MALE MODELS IN IBIZA", IBZ)  # the live Marbella page currently shows the Ibiza content
city("london-escorts", "\"Elite Male Models | London's Premier Male Escort Boys Agency, Setting the Standard Globally\"",
     "\"Discover the epitome of refinement with elite male companions in London, renowned adult stars, and VIP male models at Elite Male Models—the unparalleled Male Escort Agency in London and worldwide. Elevate your experiences to the pinnacle of sophistication and exclusivity.\"", "MALE MODELS IN LONDON", [
    (B+"b56f4868e44d4367a8955b06c5586f92~mv2.jpg", "LUKE| LONDON", "luke-exclusive-escort-london"),
    (B+"8114f93a141843318cddf60852e95fdf~mv2.jpg", "LOUIS| LONDON", "louis-vip-male-escort-london"),
    (B+"b261dd3b80c64f4da53f548dff5ad509~mv2.jpg", "LUCA| LONDON", "luca-luxury-male-model-london-thailand")])
city("madrid-vip-male-escorts", "\"Elite Male Models | Madrid's Premier Male Escort Boys Agency, Setting the Standard Worldwide\"",
     "\"Experience the epitome of sophistication with elite male companions in Madrid, renowned adult stars, and VIP male models at Elite Male Models—the foremost Male Escort Agency in Madrid and worldwide. Elevate your encounters to a realm of unparalleled exclusivity and elegance.\"", "VIP MODELS IN MADRID", [
    ("cd43b6_75e4f08cf82c4f9caed883f5dd7bad7b~mv2.jpg", "KARLO| MADRID", "karlo-escort-madrid"),
    (B+"f44179a8a0ff4a5caad8d2de9065d964~mv2.jpg", "BRADY BUD| MADRID, BUDAPEST", "brady-budapest-luxury-male-companion"),
    (B+"96e1d68785b44478815205cb03a3c027~mv2.jpg", "ANTON| MADRID", "anton-luxury-male-escort-madrid"),
    (B+"dddcf8970e004f2f876e0b275e46d462~mv2.jpg", "ANDREW| MADRID", "andrew-luxury-male-companion-madrid"),
    (B+"3dcf288343404077af514796f1e93d51~mv2.jpg", "LUCA| MADRID", "luca-luxury-male-model-madrid"),
    (B+"1963d9a732604ee791187dd5faa48acd~mv2.jpg", "SERGEI| MADRID", "sergei-luxury-male-companionship-madrid"),
    (B+"1e1e7f31c13a4fcabcc714709d10b621~mv2.jpg", "LORENZO| MADRID", "lorenzo-vip-male-escort-sevilla")])
city("mallorca-escorts", "\"Elite Male Models | Mallorca's Premier Male Escort Boys Agency, Setting the Standard Globally\"",
     "\"Discover refined male companions in Mallorca, featuring renowned adult stars and VIP male models at Elite Male Models—the epitome of sophistication and exclusivity. Elevate your experiences with unparalleled luxury, setting the standard globally.\"", "MALE MODELS IN MALLORCA", [
    (B+"3c500f9732134919bbabdbab542c6433~mv2.jpg", "CHRIS | MALLORCA", "chris-luxury-male-companion-mallorca")])
city("sevilla-escorts", "\"Elite Male Models | Sevilla's Pinnacle of Elegance in Male Escort Services, Globally Recognized for Unparalleled Distinction.\"",
     "\"Experience the epitome of sophistication with Elite Male Models in Sevilla. Discover refined male companions, renowned adult stars, and VIP male models—the leading Male Escort Agency in Spain and worldwide. Elevate your encounters with exclusive elegance, setting a distinguished global standard in luxury.\"", "MALE MODELS IN SEVILLA", [
    (B+"1e1e7f31c13a4fcabcc714709d10b621~mv2.jpg", "LORENZO |SEVILLA", "lorenzo-vip-male-escort-sevilla")])
city("dubai-escorts", "\"Elite Male Models: Dubai's Epitome of Luxury in Male Escort Services, Introducing VIP Gigolos for Unmatched Exclusivity and Elegance.\"",
     "\"Discover refined male companions in Dubai, featuring iconic adult stars and VIP male models at Elite Male Models—the epitome of sophistication. Elevate your experiences with unparalleled exclusivity and luxury, setting the global standard for refined male escort services.\"", "MALE MODELS IN DUBAI", [
    ("cd43b6_e658e6b1e13a4e9ca6d6d87f1ac7de6c~mv2.jpg", "JAMIE |DUBAI", "jamie-vip-male-companion"),
    (B+"5b7c20197c01488e8a29d233ab1fbd2d~mv2.jpg", "CRIS |DUBAI", "cris-vip-male-companion-marbella-dubai"),
    (B+"0a191fc5521f48188493535a81710179~mv2.jpg", "GENTLEXS |DUBAI", "gentlexs-vip-male-escort-dubai"),
    (B+"2d6026548a9c4734b83f6109fc49edb1~mv2.jpg", "GIANNI |DUBAI", "gianni-vip-male-model-dubai"),
    (B+"f34e54be48c34fcdbd6f0d6354f225b4~mv2.jpg", "NAZAR |DUBAI", "jamie-vip-male-companion"),
    (B+"f12f321b7bd946e68f74e1d781466ad1~mv2.jpg", "MARCO |DUBAI", "jamie-vip-male-companion")])
city("amarican-luxury-male-companion", "\"Luxury Male Companions in America. Private, Discreet, and Secure.\"",
     "\"Luxury Male Models in America. Verified and supported by an agency with over 10 years of experience and a portfolio of international clients with high purchasing power.\"", "MALE MODELS IN AMERICA", [
    (B+"0d0d5346adec47168b333283c6f9dfa9~mv2.jpg", "IVAN |CHICAGO", "ivan-luxury-male-companion-chicago")])

# ------------------------------------------------------------------ FORMS (sent by e-mail until a form service is connected)
def field(label, typ="text", req=False, area=False):
    r = " required" if req else ""
    n = label.lower().replace(" ", "_").replace("?", "")
    inp = f'<textarea name="{n}" rows="4"{r}></textarea>' if area else f'<input type="{typ}" name="{n}"{r}>'
    return f'<div class="f"><label>{label}{" *" if req else ""}</label>{inp}</div>'
def form(fields, button, style="", btnstyle=""):
    return f'<form action="mailto:{EMAIL}" method="post" enctype="text/plain" style="{style}">{"".join(fields)}<button class="btn btn-gold" type="submit" style="{btnstyle}">{button}</button></form>'

page("book-online", "\"Book a Model Online | Explore Male VIP Models and Luxury Gigolos for Exclusive Experiences.\"",
     "\"Embark on a journey of refined companionship with elite male figures, celebrated adult stars, and VIP male models at Elite Male Models—the foremost Male Escort Agency in Europe and worldwide. Elevate your experiences with unmatched exclusivity. Secure your reservation online for an effortlessly sophisticated encounter in luxury.\"",
     bgsec("bcb899_4acab1fda52a45dba5f6b2e2253a8387~mv2.jpg", f'''<div class="wrap c" style="padding:416px 14px 120px;font-size:22px">
<h2 class="t-title" style="font-size:63px;font-weight:700">BOOK A MALE ESCORT COMPANION</h2>
<p style="font-weight:700;margin-top:24px">Please enter your details below to book online with one of our exclusive elite male escorts.</p>
<p>We recommend you to communicate with us by email preferably to <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p style="font-weight:700;margin-top:28px">Contact Line: +34 600 097 577 | 10:00am to 00:00am + 2 GMT.</p></div>''', 1045) +
     f'''<section class="cols2" style="display:grid;grid-template-columns:1fr 1fr;min-height:1042px;background:#111">
<div class="bg" style="background-image:url('{img("bcb899_2d74fcb3a5b345d18ff578468232b2d3~mv2.jpg", 1008, 2084)}');min-height:500px"></div>
<div style="padding:126px 30px 60px"><h2 class="t-title c" style="font-size:67px;color:#fff">BOOK ONLINE</h2>
<div style="padding:30px;margin-top:60px" class="panel"><h2 style="font-size:30px;font-weight:700;margin-bottom:30px">Contact Us</h2>''' +
     form([field("Name", req=True), field("Phone", req=True), field("Email", "email", True), field("Booking Requests", req=True, area=True)], "Send", btnstyle="width:147px;height:42px;border-radius:300px") +
     '</div></div></section>' + newsletter(white=True, bg="#111"))

page("vip-access", "Elite Male Models Companions | Agency of Male Models Discreet, Private, Exclusive, Professional.",
     "Elite Male Models is distinguished by Security , Privacy and Professionalism that we offer to our Exclusive Clients. Our portfolio of International Models has the Most Exclusive and Private Models of Spain and Europe. Only for Elite Customers.",
     bgsec("bcb899_56f86c7f8e284dbe99765efee46417cb~mv2.jpg", '''<div class="wrap c" style="padding:155px 60px 100px;font-size:20px">
<h2 class="t-title" style="font-size:52px">Get Membership!</h2>
<p style="font-weight:700;margin-top:40px">Meet exclusive top models and male companions in Europe and Worldwide.</p>
<p style="margin-top:30px">Membership Club is a private area is dedicated to gentlemen who exclusively ask for the best and finest VIP models. Our Club Members have exclusive access to pictures, selfies and videos of all our high profile models. Being one of our VIP members, you will get access to an impressive selection of Actors, Models, Bloggers and VIP Celebrities available all over the world. We provide the best experience to our regular callers!</p></div>''', 647) +
     '<section><div class="wrap c" style="padding:20px 14px 60px">' +
     block("VIP MEMBERS REWARDS", "As a VIP Member, you are invited to indulge in a realm of unparalleled luxury and exclusivity. Enjoy priority bookingsthat place your desires at the forefront, ensuring that your plans are seamlessly accommodated with the utmost efficiency. Benefit from special deals tailored exclusively for you, adding exceptional value to your experiences. Our dedicated VIP concierge services are at your beck and call, providing personalized assistance that caters to your every whim with impeccable attention to detail. Gain exclusive access to the world's most elite top model companions, individuals of extraordinary beauty and sophistication who are available only to our most esteemed clientele. Additionally, relish in unique special offers designed to elevate your experiences beyond the extraordinary, reaffirming your status within an inner circle of sophistication and privilege. With us, every aspect of your journey is meticulously crafted to exceed your highest expectations, allowing you to immerse yourself in a lifestyle where luxury knows no bounds.") +
     block("LAST MINUTE DEALS", "As a distinguished VIP Member, you will be granted the highest level of priority in all your interactions with us. Our dedicated and elite staff is at your service around the clock, committed to scheduling your bookings with unmatched promptness and efficiency. We understand that your time is invaluable and that plans can change unexpectedly; therefore, we excel at accommodating even the most spontaneous, last-minute requests with grace and discretion. Your desires are our commands, and we endeavor to not only meet but surpass your expectations by providing a seamless and personalized experience every time. With us, you can rest assured that every detail is handled with the utmost care, allowing you to indulge in life's luxuries without hesitation.") +
     block("THE MOST EXCLUSIVE COMPANIONS", "As a distinguished VIP Member, you will unlock an exclusive gateway to a world of unparalleled luxury and prestige. Immerse yourself in a curated network of exclusive VIP models, each one selected for their exceptional talent, beauty, and sophistication. These extraordinary individuals are accessible only to our most esteemed clients, offering you unique opportunities that transcend ordinary experiences. From private events in the world's most captivating locales to personalized encounters that cater to your every desire, we ensure that each moment is meticulously crafted to surpass your highest expectations. Our unwavering commitment to discretion and excellence guarantees that your engagements remain utterly confidential, allowing you to indulge in the epitome of elegance and exclusivity without compromise. Embrace a lifestyle where every door opens to new realms of opulence, and every experience is tailored exclusively for you.") +
     '<h4 class="blue" style="margin-top:44px">VIP MEMBERSHIP</h4><div style="font-size:18px">' +
     '<p class="grey" style="font-weight:700">Experience unparalleled luxury and discretion with our Exclusive VIP Membership, meticulously crafted for the discerning individual who seeks nothing but the finest. Reserved for our most esteemed clients, this membership is your gateway to a world where privacy, exclusivity, and personalized service are paramount.</p>' +
     '<p style="font-weight:700">Complimentary Membership for Valued Clients:</p>' +
     '<p class="grey">As a token of our appreciation, regular clients who make a reservation with us at least once every six months (with a minimum booking of two hours or more) are granted complimentary access to the VIP Membership. This ensures you continue to enjoy the exceptional services you\'ve come to expect, enhanced by exclusive privileges reserved only for our Gold members.</p>' +
     '<p style="font-weight:700">Elite Access for New Clientele:</p>' +
     '<p class="grey" style="font-weight:700">For new clients embarking on this luxurious journey, the VIP Membership is available for a one-time fee of €500. This amount isn\'t just a membership fee—it serves as a deposit towards your future reservations, reinforcing our commitment to fostering long-term relationships built on trust and excellence.</p>' +
     '<p style="font-weight:700">Unveil a World of Exclusive Privileges:</p><ul class="grey" style="list-style:disc inside">' +
     '<li>Private Curated Profiles: Gain access to a bespoke selection of elite profiles not available online. Each profile is carefully curated to align with your preferences and desires.</li>' +
     '<li>Ultimate Discretion: All VIP profiles and communications are delivered directly to you via private channels such as WhatsApp or email, ensuring complete confidentiality.</li>' +
     '<li>Personalized Service: Enjoy the dedicated attention of our concierge team, available to accommodate your every need and tailor experiences that exceed your expectations.</li></ul>' +
     '<p style="font-weight:700">Join the Pinnacle of Exclusivity:</p>' +
     '<p class="grey">Embrace the privileges that come with being a Gold Member. Contact us today to secure your membership and step into a world where your desires are not just met, but anticipated and surpassed. Your journey to unparalleled luxury and discretion begins here.</p>' +
     '<p style="font-weight:700">For Membership Inquiries:</p>' +
     '<p class="grey"><a href="book-online.html">Please reach out to our dedicated concierge team, who are available around the clock to assist you with the membership process and answer any questions you may have. Your privacy is our utmost priority, and all communications will be handled with the strictest confidentiality.</a></p>' +
     '</div></div></section>' +
     f'''<section class="cols2" style="display:grid;grid-template-columns:600px 340px;gap:40px;justify-content:center;padding:55px 14px 60px">
<div style="position:relative;min-height:780px"><h2 style="font-family:var(--title);font-size:56px;font-weight:400;width:300px">REQUEST VIP ACCESS</h2>
<img src="{img("bcb899_0448250dc748450990e0381377306c97~mv2.jpg", 566, 932)}" alt="" style="position:absolute;left:300px;top:160px;width:283px;height:466px;object-fit:cover">
<img src="{img("bcb899_b6a36c9d67c242acb45da4f1ab913c92~mv2.jpg", 620, 412)}" alt="" style="position:absolute;left:70px;top:530px;width:310px;height:206px;object-fit:cover"></div>
<div style="padding-top:120px">''' +
     form([field("Name", req=True), field("Phone Number", req=True), field("Email", "email", True), field("Are you already a client?", req=True), field("Type your message here...", area=True)],
          "Submit", btnstyle="width:100%;height:44px") + '</div></section>' + newsletter())

page("casting", "\"Casting at Elite Male Models | Europe's Premier Male Escort Agency, Setting the Standard Globally\"",
     "\"Explore a world of elite male companionship through our international luxury casting at Elite Male Models. Uncover upscale male escorts, renowned adult stars, and VIP male models—setting the standard in Europe and worldwide.\"",
     bgsec("bcb899_56f86c7f8e284dbe99765efee46417cb~mv2.jpg", '''<div class="wrap" style="padding:134px 14px 100px"><div class="c" style="width:450px;max-width:100%">
<h2 class="t-title" style="font-size:52px">Join Our Elite Male Models Agency</h2>
<p style="font-size:20px;font-weight:700;margin-top:24px">At Elite Male Models we continuously accept applications from new classy and handsome male escorts that wish to join us as a high class escort, image model or traveling companion, however, we do insist upon maintaining our high standards. Please read on before submitting your application.</p></div></div>''', 658) +
     f'''<section class="cols2" style="display:grid;grid-template-columns:1fr 1fr"><div style="padding:64px 20px 60px;font-size:18px">
<h4 class="blue">MALE MODELS CASTING</h4>
<p class="grey">As a luxury companion, you will meet elegant and worldly people, as an male companionship agency, we provide them VIP model companions for events, parties or travel vacations.</p><br>
<p class="grey">We provide excellent conditions, total discretion, privacy and security. We carefully screen, all clients, we're very selective, and our chosen clients are renowned businessman, important personalities and even famous celebrities. At the moment we are selecting only a few exclusive top level companions to join us.</p><br>
<h4 class="blue">EXPECTATIONS</h4><ul class="grey" style="padding-left:33px">''' +
     "".join(f"<li>{x}</li>" for x in ["You must be at least 18 years of age and not older than 40.", "You are a professional model or you look like a model.", "You are elegant, discreet and well-mannered.",
             "You have a charming, friendly and sophisticated personality and accommodating nature.", "You are in perfect health and pursue a healthy lifestyle.",
             "You speak English fluently (and preferably at least one other European language).", "You must be honest, serious and responsible, NO blacklisted models.",
             "You have another part or semi full time occupation (student, model, etc.)", "You are outgoing and open-minded.", "You are punctual, responsible and able to keep a scheduled agenda.",
             "You are able to work exclusively at our agency or you work only in few top agencies.", "You are independent and self-confident.", "You are available to travel internationally on short notice."]) +
     f'''</ul><br><p style="font-weight:700">If you feel you meet the requirements to fit the above profile, apply to join us by filling out the model application form.<br><br>If for some reason you are unable to do this, then send a detailed mail to:<br><a href="mailto:{EMAIL}">{EMAIL}</a></p><br>
<p class="grey">Please do not forget to attach a recent and clear picture of yourself, and a photocopy of your ID or Passport.</p><br>
<p class="grey">Please note that we have a very high amount of casting requests, your application can take up to 1/2 weeks to be reviewed and completed. Models who don't wish to be published in the website can also apply for a private profile.</p><br>
<p class="grey">We expect you to be discreet and professional towards our company and our clients. You can rest assured that we always treat all information you share with us with total confidentiality.<br><br>Once we have received and processed your application, you will be contacted shortly and we will give you further information. Therefore, please make sure that your contact information is correct.</p><br>
<p class="grey">To start your application, please complete the application form.</p></div>
<div class="bg parallax" style="background-image:url('{img("bcb899_0448250dc748450990e0381377306c97~mv2.jpg", 1008, 1800)}');min-height:500px"></div></section>''' +
     bgsec("bcb899_8f369c7c035a4ff081f030be6fd26ded~mv2.jpg", '<div class="wrap" style="padding:88px 14px 120px"><h2 class="t-title c" style="font-size:52px;color:#fff">Model Casting Form</h2>'
           '<div style="max-width:540px;margin:60px auto 0;padding:40px" class="panel"><h5 style="font-size:25px;font-weight:400;margin-bottom:30px">Join our team</h5>' +
           form(['<div style="display:grid;grid-template-columns:1fr 1fr;gap:0 28px">', field("Name"), field("Location"), field("Email", "email", True), field("Phone", "tel"),
                 field("Height"), field("Age"), field("Nationality"), field("Sexual Orientation"), '</div>',
                 '<div class="f"><label>Photos (attach them to the e-mail)</label></div>'],
                "Apply", style="", btnstyle="width:225px;height:49px;display:flex;margin:20px auto 0") +
           '</div></div>', 1420) + newsletter())

# ------------------------------------------------------------------ PRIVACY
PRIV = json.load(open(os.path.join(os.path.dirname(__file__), "privacy.json"), encoding="utf-8"))
page("privacy-policy", "Elite Male Models International Male Escort Agency", "Elite Male Models privacy policy.",
     '<section><div class="wrap" style="padding:60px 14px">' + '<h2 class="t-title c" style="font-size:52px;margin-bottom:30px">Privacy Policy</h2>' +
     "".join(f'<p style="font-size:15px;margin-bottom:12px;{"font-weight:700;" if h else ""}">{t}</p>' for t, h in PRIV) + '</div></section>' + newsletter())

# ------------------------------------------------------------------ NETWORK
page("network", "Elite Male Models Upscale Gigolo Escort Agency",
     "Meet upscale male celebrity companions, famous male porn stars and VIP male models at Elite Male Models, the Nº1 Male Escort Agency in Europe and worldwide.",
     bgsec("18a15b_503569f387d946f2bacec9807ad5b931~mv2.jpg", '''<div class="wrap c" style="padding:138px 14px 120px;color:#fff">
<h2 class="t-title" style="font-size:53px">Banner Exchange</h2>
<iframe src="https://www-elitemalemodels-com.filesusr.com/html/18a15b_fb9331ec1b2e8176dcc438657266a3eb.html" width="468" height="90" style="border:0;margin:20px auto;display:block;max-width:100%" title="banner"></iframe>
<a class="btn btn-line" href="mailto:info@elitemodelsvip.com" style="width:319px;height:53px">REQUEST LINK EXCHANGE</a>
<h1 style="font-family:var(--title);font-weight:400;font-size:46px;margin-top:60px">Network</h1></div>''', 705) +
     bgsec("18a15b_f80c6038c8e54063ad3738cc151f632a~mv2.jpg", '''<div class="wrap" style="padding:70px 14px 1500px"><iframe src="https://www-elitemalemodels-com.filesusr.com/html/18a15b_4fb97195fe921dbcb4cf741d3e7e012f.html" width="468" height="85" style="border:0;margin:0 auto;display:block;max-width:100%" title="network"></iframe></div>''', 2212))

# ------------------------------------------------------------------ MODEL PROFILES
for mo in M:
    gal = "".join(f'<img class="goldimg" src="{img(i, 676, 1014)}" alt="{E(mo["name"])}" loading="lazy">' for i in mo["gal"])
    info = ('<h4>ABOUT</h4>' + "".join(f"<p>{E(x)}</p>" for x in mo["about"]) + '<br><h4>PROFILE</h4>' + "".join(f"<p>{E(x)}</p>" for x in mo["profile"]) +
            '<br><h4>RATES</h4>' + "".join(f"<p>{E(x)}</p>" for x in mo["rates"]))
    body = (f'<section class="mhead"><h2>{E(mo["name"])}</h2><p>{E(mo["sub"])}</p></section><section class="slwrap"><button class="sl-arrow sl-prev" type="button" aria-label="Previous">&#8249;</button><div class="slider">{gal}</div><button class="sl-arrow sl-next" type="button" aria-label="Next">&#8250;</button></section>'
            f'<section class="mbody"><div class="info">{info}</div><div class="side goldframe"><div style="background-image:url(\'{img(mo["side"], 980, 2400)}\')"></div></div></section>'
            f'<section class="mfoot"><div class="btns"><a class="btn btn-line" href="{FB}">PROVIDE FEEDBACK</a><a class="btn btn-gold" href="book-online.html">BOOK THIS MODEL</a></div>'
            f'<p><a href="book-online.html" style="text-decoration:none">ADVANCE BOOKING RECOMMENDED for this model our High Class Male Escort available exclusively through Elite Male Models, the ultimate Male Escort Agency. Contact Us for more information and bookings.</a></p></section>')
    page(mo["slug"], mo["title"], mo["meta"], body)

shutil.copy(os.path.join(os.path.dirname(__file__), "style.css"), os.path.join(OUT, "style.css"))
shutil.copy(os.path.join(os.path.dirname(__file__), "marble-grey.jpg"), os.path.join(OUT, "marble-grey.jpg"))
print("pages:", len([f for f in os.listdir(OUT) if f.endswith(".html")]))
