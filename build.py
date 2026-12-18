#!/usr/bin/env python3
"""Majoe TechWave static site generator. Edit content below, then run: python3 build.py  (writes to ./public)"""
import json, os, html, re
# Hosting config. Defaults = Netlify (root domain, Netlify Forms). The GitHub Pages workflow sets these three automatically.
S = os.environ.get("SITE_URL", "https://majoetechwaves.netlify.app").rstrip("/")  # full site URL (used for canonical URLs + sitemap)
BASE = os.environ.get("BASE_PATH", "").rstrip("/")  # "" at a domain root, "/repo-name" for a GitHub project site
FORM = os.environ.get("FORM_ENDPOINT", "")  # empty = Netlify Forms; set to a FormSubmit URL for GitHub Pages
HOST = "GitHub Pages" if "github.io" in S else "Netlify"
FORMNOTE = "Form submissions are emailed to us through the FormSubmit service." if FORM else "Netlify also processes form submissions."
LM = "/industries/limousine-chauffeur-website-design/"
E = "majoetechwave@gmail.com"
W = "https://wa.me/2348145429211"
L = "https://ng.linkedin.com/in/majolagbe-inioluwa-00b403422"
OUT = "public"; SITEMAP = []; esc = html.escape
ICONS = ('<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48"><link rel="icon" type="image/png" sizes="48x48" href="/favicon-48x48.png">'
         '<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png"><link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">'
         '<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">')
NAV = [("Home", "/"), ("Services", "/services/"), ("Industries", "/industries/"), ("Our Work", "/work/"), ("About Us", "/about/"), ("Contact", "/contact/")]

# ---------- content ----------
SV = [
 dict(s="seo-services", n="Search Engine Optimization (SEO)", c="Explore SEO Solutions", d="Help your business become more visible when potential customers search for your services online.",
  h="SEO Services for Small and Service Businesses", t="SEO Services for Small Businesses | Majoe TechWave",
  m="Practical SEO for service businesses: keyword research, on-page and technical SEO, internal linking and local SEO, without ranking guarantees.",
  i="Customers search before they call. Our SEO work helps your business appear for the services you actually sell, with a site structure search engines can understand and pages that answer what buyers are asking.",
  p=["Your site doesn't appear for the services you offer", "Pages lack clear titles, headings and internal links", "You're unsure which searches are worth targeting"],
  x=["Keyword research and search intent analysis", "On-page and content optimization", "Technical SEO improvements", "Internal linking and SEO-friendly structure", "Local SEO strategy", "Search performance monitoring and recommendations"],
  b=["Clear priorities instead of guesswork", "A site search engines can crawl and understand", "Content planned around real customer searches"],
  f=[("How long does SEO take?", "SEO is gradual and results vary with competition, site history and market. We focus on fixes and content that give you the best chance to improve visibility over time."), ("Do you guarantee first-page rankings?", "No. Nobody can honestly guarantee a specific ranking. We show you what we change and why, and track progress.")], r=["google-business-profile-optimization", "website-design", "conversion-booking-optimization"]),
 dict(s="website-design", n="Professional Website Design", c="Build Your Website", d="Modern, responsive, user-friendly websites that communicate your value, build credibility and encourage visitors to act.",
  h="Professional Website Design for Service Businesses", t="Website Design for Service Businesses | Majoe TechWave",
  m="Modern, mobile-first website design for service businesses: clear structure, service pages, inquiry forms and an SEO-friendly foundation.",
  i="Your website is often the first impression a potential customer has of your business. We design clear, fast, mobile-friendly sites that explain what you do and make the next step obvious.",
  p=["Your site looks dated or works poorly on phones", "Visitors can't quickly tell what you do", "There is no obvious next step to contact or book"],
  x=["Business website design", "Landing page and service page development", "Responsive mobile-first layouts", "Contact and inquiry forms", "Website structure and navigation", "Speed, usability and SEO-friendly foundations"],
  b=["Credibility at first glance", "An easier path from visit to inquiry", "A foundation that is easy to expand"],
  f=[("What do you need from me to start?", "Your services, brand assets such as a logo, any existing content or photos, and a sense of your goals. We handle structure and layout from there."), ("Will my site work on phones?", "Yes. Every site is designed mobile-first and checked on phones, tablets and desktops.")], r=["website-redesign", "seo-services", "conversion-booking-optimization"]),
 dict(s="google-business-profile-optimization", n="Google Business Profile Optimization", c="Improve Your Local Visibility", d="Help local customers discover and understand your business through Google Search and Google Maps.",
  h="Google Business Profile Optimization", t="Google Business Profile Optimization | Majoe TechWave",
  m="Google Business Profile setup and optimization: categories, services, descriptions, photos and local visibility strategy for service businesses.",
  i="For many local customers, your Google listing is the first thing they see. We make sure it is complete, accurate and clear about what you offer, so people searching nearby understand and contact you.",
  p=["Your listing is incomplete or inconsistent", "Local customers can't find your services on Maps", "Your profile doesn't explain what you offer"],
  x=["Profile setup and optimization", "Business information improvements", "Service and category optimization", "Business description improvements", "Photo and content recommendations", "Review management guidance"],
  b=["A more complete, trustworthy listing", "Clearer service information for local searchers", "Consistency across Search and Maps"],
  f=[("Can you fix a suspended profile?", "We can review common causes and help prepare an appeal, but reinstatement is Google's decision and can't be guaranteed."), ("Do you write reviews for us?", "No. Fake reviews break Google's rules. We advise on ethical ways to ask real customers for reviews.")], r=["seo-services", "website-design", "conversion-booking-optimization"]),
 dict(s="conversion-booking-optimization", n="Website Conversion & Booking Optimization", c="Improve Your Conversions", d="Make it easy for potential customers to contact you, request a quote or book your service.",
  h="Website Conversion & Booking Optimization", t="Website Conversion & Booking Optimization | Majoe TechWave",
  m="Improve calls to action, quote forms, booking journeys and mobile experience so more website visitors turn into inquiries.",
  i="Getting visitors is only half the job. We look at how people move through your site and remove the friction between interest and inquiry.",
  p=["Visitors leave without contacting you", "Your quote or booking form is long or confusing", "Mobile visitors can't easily call or book"],
  x=["Clear calls to action", "Better inquiry and quote forms", "Booking journey improvements", "Mobile user experience fixes", "Contact accessibility", "Conversion-focused landing pages"],
  b=["Fewer steps between interest and inquiry", "A smoother mobile experience", "Pages that guide visitors to one clear action"],
  f=[("Can you promise more leads?", "No. We remove friction and clarify the journey; results depend on traffic, your offer and your market."), ("Do you work with my existing booking software?", "Usually. We review your current setup and recommend what fits before changing anything.")], r=["website-design", "payment-gateway-integration", "website-redesign"]),
 dict(s="payment-gateway-integration", n="Payment Gateway Integration", c="Simplify Online Payments", d="Make it easier for customers to pay through your website, with solutions suited to your platform and location.",
  h="Payment Gateway Integration for Your Website", t="Payment Gateway Integration Services | Majoe TechWave",
  m="Payment gateway integration for business websites: payment buttons, deposits, checkout improvements and confirmation flows.",
  i="If customers can't pay or leave a deposit online, bookings stall. We help you add a payment option that suits your platform, location and business requirements.",
  p=["Customers can't pay or leave a deposit online", "Your checkout feels unclear or untrustworthy", "You're unsure which gateway suits your location"],
  x=["Payment gateway integration", "Online payment functionality", "Deposit and advance payment flows", "Payment button integration", "Checkout experience improvements", "Payment confirmation flow"],
  b=["Easier payments for customers", "Clear deposit and confirmation steps", "A setup that fits your platform and country"],
  f=[("Which gateways do you work with?", "It depends on your platform, location and business type. Options such as Stripe, PayPal or Square may apply; we confirm availability for your case first."), ("Do you handle my customers' card data?", "No. The payment provider processes payments, and card details never pass through our code.")], r=["conversion-booking-optimization", "website-design", "website-redesign"]),
 dict(s="website-redesign", n="Website Redesign & Improvement", c="Redesign Your Website", d="Improve the appearance, structure, usability and inquiry-generating ability of an outdated website.",
  h="Website Redesign Services", t="Website Redesign Services | Majoe TechWave",
  m="Website redesign for service businesses: modern design, better navigation, mobile responsiveness, SEO structure and conversion improvements.",
  i="An outdated website changes how customers see your business. We redesign sites to look current, work well on every device and make contacting you easy, while protecting what already works.",
  p=["Your site looks outdated next to competitors", "Navigation and content are hard to follow", "Pages are slow or break on mobile"],
  x=["Modern visual redesign", "Structure and navigation improvements", "Mobile responsiveness", "Content and layout improvements", "SEO structure improvements", "Conversion and performance improvements"],
  b=["A fresher, more credible look", "Existing search visibility protected where possible", "Easier to update going forward"],
  f=[("Will I lose my Google rankings?", "A careful redesign keeps URLs and content structure where possible and redirects anything that changes, to protect existing visibility."), ("Can you keep my current content?", "Yes. We reuse what works and improve what doesn't.")], r=["website-design", "seo-services", "conversion-booking-optimization"]),
]
SVD = {s["s"]: s for s in SV}
PROC = [("Discover", "We learn about your business, services, target customers, and goals."), ("Plan", "We identify opportunities and develop a strategy suited to your business."),
        ("Build & Optimize", "We design, develop, improve, and optimize your digital presence."), ("Launch & Improve", "We launch the solution and identify opportunities for continued improvement.")]
WHY = [("Business-Focused Approach", "We focus on what your website needs to achieve for your business."), ("Modern Design", "We create professional digital experiences that help your brand stand out."),
       ("SEO Awareness", "We consider search visibility and website structure when planning your digital presence."), ("Customer-Focused Experience", "We make it easier for potential customers to understand your services and contact you."),
       ("Practical Solutions", "We recommend improvements based on business needs rather than unnecessary features."), ("Growth-Oriented Thinking", "We look beyond appearance and consider visibility, inquiries, bookings, and conversions.")]
PROJ = [("Breakdance Fitness", "Fitness & wellness", "A bold, red-and-black website for a London gym that puts its training programs and contact options front and center.", "Website design", ["Prominent training programs", "Clear contact options", "High-contrast red-and-black identity"], "#111", "#d00000"),
        ("The Gathering Co.", "Weddings & events", "An earthy, editorial website for a boutique wedding planner with a personal, couple-first approach.", "Website design", ["Editorial layout", "Couple-first messaging", "Earthy, personal tone"], "#f1ebe0", "#7a5c3e")]
# ---------- industries, works, images (edit here to add projects) ----------
# To add a project: drop its screenshot in tools/originals/<id>.jpg, run `python3 tools/prepare_images.py`, add a dict to WORKS, then `python3 build.py`.
SVIMG = {"seo-services": "/img/svc-seo.svg", "website-design": "/img/svc-website-design.webp", "google-business-profile-optimization": "/img/svc-gbp.svg",
         "conversion-booking-optimization": "/img/svc-booking.webp", "payment-gateway-integration": "/img/svc-payment.svg", "website-redesign": "/img/svc-redesign.webp"}
IC = {  # 24x24 stroke icons
 "transportation": '<path d="M3 13l2-5a2 2 0 012-1h10a2 2 0 012 1l2 5v5h-3v-2H6v2H3z"/><circle cx="7.5" cy="13.5" r="1"/><circle cx="16.5" cy="13.5" r="1"/>',
 "home-improvement": '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
 "real-estate": '<path d="M4 21V5l8-3v19"/><path d="M12 9h8v12"/><path d="M8 8h1M8 12h1M8 16h1M16 13h1M16 17h1"/>',
 "healthcare": '<path d="M12 21s-8-5-8-11a4.5 4.5 0 018-2.5A4.5 4.5 0 0120 10c0 6-8 11-8 11z"/>',
 "beauty": '<path d="M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2z"/>',
 "professional": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 012-2h2a2 2 0 012 2v2M3 13h18"/>',
 "events": '<path d="M8 3h8l-1 9a3 3 0 01-6 0z"/><path d="M12 15v6M9 21h6"/>',
 "fitness": '<path d="M6 7v10M3 9v6M18 7v10M21 9v6M6 12h12"/>',
 "automotive": '<path d="M14 6a4 4 0 005 5l-9 9a2 2 0 01-3-3l9-9a4 4 0 01-2-2z"/>',
 "retail": '<path d="M5 8h14l-1 12H6z"/><path d="M9 8V6a3 3 0 016 0v2"/>',
 "education": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
 "travel": '<path d="M21 3L3 11l6 2 2 6z"/><path d="M9 13l12-10"/>',
}
INDS = [
 dict(k="transportation", n="Transportation & Mobility", bg="linear-gradient(160deg,#0a3b86,#021a3d)", d="Limousine, chauffeur, car rental and event transport companies win bookings with clear fleet pages, fast quote forms and a strong local search presence."),
 dict(k="home-improvement", n="Home Improvement & Construction", bg="linear-gradient(160deg,#0a3b86,#021a3d)", d="Contractors, roofers, remodelers and plumbers get found by homeowners searching by service and area. Service pages and simple estimate requests turn searches into jobs."),
 dict(k="real-estate", n="Real Estate & Property", bg="linear-gradient(160deg,#0a3b86,#021a3d)", d="Listings, search filters and trust signals help agents, developers and rental brands present properties clearly and capture serious buyer and renter inquiries."),
 dict(k="healthcare", n="Healthcare & Wellness", bg="linear-gradient(160deg,#0a3b86,#021a3d)", d="Clinics, dental practices and wellness brands need calm, trustworthy websites that explain services and make booking an appointment simple."),
 dict(k="beauty", n="Beauty & Personal Care", bg="linear-gradient(160deg,#0a3b86,#021a3d)", d="Salons, spas and cosmetic clinics sell through visuals. Polished galleries, service menus and easy booking turn browsers into clients."),
 dict(k="professional", n="Professional & Business Services", bg="linear-gradient(160deg,#0a3b86,#021a3d)", d="Law firms, consultants and advisors are judged on credibility before the first call. Clear positioning and proof of expertise make that first impression count."),
 dict(k="events", n="Events & Hospitality", bg="linear-gradient(160deg,#0a3b86,#021a3d)", d="Restaurants, venues and event planners need atmosphere, menus and inquiry paths that feel as polished as the experience itself."),
 dict(k="fitness", n="Fitness & Sports", bg="linear-gradient(160deg,#1a1a1a,#d00000)", d="Gyms, studios and coaches need programs, schedules and sign-up paths that work on a phone."),
 dict(k="automotive", n="Automotive Services", bg="linear-gradient(160deg,#0a3b86,#021a3d)", d="Repair shops, detailers and tuning garages win customers with clear services, trust signals and one-tap booking."),
 dict(k="retail", n="Retail & E-commerce", bg="linear-gradient(160deg,#0a3b86,#021a3d)", d="Online stores need fast pages, clear categories and a checkout customers trust, with payment integration set up properly."),
 dict(k="education", n="Education & Training", bg="linear-gradient(160deg,#03306f,#021a3d 60%,#7a0000)", d="Schools, tutors and training providers need clear course information and simple enrollment or inquiry steps."),
 dict(k="travel", n="Travel & Tourism", bg="linear-gradient(160deg,#0a3b86,#021a3d)", d="Hotels, resorts, tours and travel agencies sell the experience first. Strong imagery and a simple booking path help visitors commit."),
]
INDD = {i["k"]: i for i in INDS}
WORKS = [  # best first; within each industry the first two are shown in the industry pop-up
 dict(id="limo-booking", i="transportation", t="Limo & Chauffeur Booking Website", d="A booking-first design for a chauffeur service: a reservation panel on the hero, service cards for corporate, airport and event rides, and a filterable fleet.", tg=["Booking panel", "Fleet filter", "City pages"]),
 dict(id="luxury-real-estate", i="real-estate", t="Luxury Real Estate Website", d="A refined property site with a location search bar, featured listings, an about section and client testimonials.", tg=["Property search", "Listings grid", "Testimonials"]),
 dict(id="home-remodeling", i="home-improvement", t="Kitchen & Bath Remodeling Website", d="A warm, high-trust design with service tiles, a filterable project showcase and clear quote buttons.", tg=["Project gallery", "Service tiles", "Quote CTA"]),
 dict(id="wellness-brand", i="healthcare", t="Health & Wellness Brand Website", d="A fresh green design with clear services, trust badges and a prominent appointment button.", tg=["Service cards", "Trust badges", "Booking button"]),
 dict(id="beauty-salon", i="beauty", t="Beauty Salon Website", d="An elegant green-and-cream site with a service gallery, a special-offer banner and client reviews.", tg=["Service gallery", "Offer banner", "Reviews"]),
 dict(id="law-practice", i="professional", t="Law Practice Website", d="A confident dark-and-gold design with credentials, practice area cards and a free-quote button.", tg=["Credentials", "Practice areas", "Quote CTA"]),
 dict(id="wedding-planner", i="events", t="Wedding Planner Website", d="A warm, editorial design led by photography, with service tiers and a personal tone.", tg=["Photo-led design", "Service tiers", "Inquiry CTA"]),
 dict(id="auto-repair", i="automotive", t="Auto Repair Website", d="A bold dark design with a clear schedule-service button, a service carousel and a trust-building about section.", tg=["Service carousel", "Schedule CTA", "About story"]),
 dict(id="luxury-car-rental", i="transportation", t="Luxury Car Rental Website", d="A black-and-gold rental site with a pick-up search bar, vehicle categories, featured fleet pricing and a membership offer.", tg=["Search bar", "Fleet showcase", "Membership"]),
 dict(id="roofing-estimate", i="home-improvement", t="Roofing Company Website", d="A bold orange-and-navy layout with a service grid, before-and-after projects, reviews and a free-estimate call to action.", tg=["Free estimate CTA", "Before & after", "Reviews"]),
 dict(id="pharma-company", i="healthcare", t="Pharmaceutical Company Website", d="A clean clinical-blue design with product categories, company credentials and customer testimonials.", tg=["Product categories", "Credentials", "Testimonials"]),
 dict(id="med-spa", i="beauty", t="Med Spa Website", d="A calm, neutral design with featured treatments, starting prices and a before-and-after gallery.", tg=["Treatment menu", "Pricing", "Before & after"]),
 dict(id="business-consulting", i="professional", t="Business Consulting Website", d="A modern green design with capability cards, key figures and a free-consultation button.", tg=["Capabilities", "Key figures", "Consultation CTA"]),
 dict(id="cosmetics-store", i="retail", t="Beauty & Cosmetics Online Store", d="A product-led store design with category browsing, promo banners and an about section.", tg=["Categories", "Promo banners", "Shop CTA"]),
 dict(id="luxury-resort", i="travel", t="Luxury Resort Website", d="A warm gold-and-brown design with room cards, nightly rates and a book-your-stay button.", tg=["Room cards", "Rates", "Booking CTA"]),
 dict(id="performance-garage", i="automotive", t="Performance Garage Website", d="A high-energy red-and-black layout with a key-stats bar, service icons and a clear booking button.", tg=["Stats bar", "Booking CTA", "Service icons"]),
 dict(id=None, i="events", t=PROJ[1][0], d=PROJ[1][2], tg=PROJ[1][4], bg=PROJ[1][5], fg=PROJ[1][6]),
 dict(id=None, i="fitness", t=PROJ[0][0], d=PROJ[0][2], tg=PROJ[0][4], bg=PROJ[0][5], fg=PROJ[0][6]),
 dict(id="supercar-rental", i="transportation", t="Supercar Rental Website", d="A dark, cinematic design for premium vehicle rental with a find-a-car search and curated collections.", tg=["Search bar", "Collections", "Concierge services"]),
 dict(id="eco-homes", i="real-estate", t="Eco-Friendly Homes Website", d="A nature-inspired design with a property finder, featured homes and clear contact paths.", tg=["Property finder", "Featured homes", "Green identity"]),
 dict(id="dental-clinic", i="healthcare", t="Dental Clinic Website", d="A bright, friendly layout with service highlights, doctor profiles and a book-a-call button.", tg=["Services", "Doctor profiles", "Book a call"]),
 dict(id="cosmetic-clinic", i="beauty", t="Cosmetic Clinic Website", d="A polished clinic site with procedure cards, a before-and-after gallery, patient reviews and a consultation button.", tg=["Procedures", "Before & after", "Consultation CTA"]),
 dict(id="financial-advisory", i="professional", t="Financial Advisory Website", d="A clean, orange-accented layout with service cards, a step-by-step process and a consultation form.", tg=["Service cards", "Process steps", "Consultation form"]),
 dict(id="roofing-premium", i="home-improvement", t="Premium Roofing Website", d="A dramatic dark editorial design with large typography, featured roofing systems and project highlights.", tg=["Editorial layout", "Featured services", "Projects"]),
 dict(id="property-rentals", i="real-estate", t="Property Rentals Website", d="A rental browsing layout with a search panel and photo-led listing cards.", tg=["Search panel", "Listing cards", "Ratings"]),
 dict(id="plumbing-services", i="home-improvement", t="Plumbing Services Website", d="A friendly blue-and-white design with a clear headline, service highlights and quote buttons.", tg=["Service highlights", "Quote buttons", "Friendly design"]),
 dict(id="restaurant", i="events", t="Restaurant Website", d="A dark, moody design with hero dish photography, a story section and a menu highlights gallery.", tg=["Menu highlights", "Dark theme", "Reservation CTA"]),
]
FEAT = [w for w in WORKS if w["id"] in ("limo-booking", "luxury-real-estate", "beauty-salon")]
SVC_OPTS = ["SEO", "Website Design", "Google Business Profile Optimization", "Website Conversion & Booking Optimization", "Payment Gateway Integration", "Website Redesign", "Multiple Services", "Other"]
BLOG = ["Why Every Limousine Company Needs a Professional Website", "How Limousine Companies Can Improve Their Google Visibility", "Website Features That Help Chauffeur Businesses Get More Inquiries", "Why Your Business Website Needs Better Calls to Action",
        "How Local SEO Helps Service Businesses Attract Customers", "Common Website Mistakes That Can Cost Businesses Leads", "How to Improve Your Online Booking Experience", "Website Redesign: Signs Your Business Website Needs an Upgrade"]

# ---------- helpers ----------
def a(h, t, c=""): return f'<a{f" class={chr(34)}{c}{chr(34)}" if c else ""} href="{h}">{t}</a>'
def sh(h, p=""): return f"<h2>{esc(h)}</h2>" + (f'<p class="sub">{esc(p)}</p>' if p else "")
def card(t, d, u="", c="", b=""): return '<div class="c">' + (f'<div class="i">{b}</div>' if b else "") + f"<h3>{esc(t)}</h3><p>{esc(d)}</p>" + (f'<a class="more" href="{u}">{esc(c)} →</a>' if u else "") + "</div>"
def grid(x, cls=""): return f'<div class="g {cls}">' + "".join(x) + "</div>"
def sec(x, cls=""): return f'<section class="{cls}"><div class="w">{x}</div></section>'
def top(h, p): return f'<section class="top"><div class="w"><h1>{esc(h)}</h1><p class="lead">{esc(p)}</p></div></section>'
def ul(x): return '<ul class="ck">' + "".join(f"<li>{esc(i)}</li>" for i in x) + "</ul>"
def band(h, p, b1, u1, b2="", u2=""): return f'<section class="band"><div class="w"><h2>{esc(h)}</h2><p>{esc(p)}</p><p class="bt">{a(u1, esc(b1), "btn")}' + (f' {a(u2, esc(b2), "btn o")}' if b2 else "") + "</p></div></section>"
def proc(): return sec(sh("A Clear Process. A Stronger Digital Presence.") + grid([card(t, d, b=str(i + 1)) for i, (t, d) in enumerate(PROC)], "g4"), "alt")
def faq(x): return "".join(f"<details><summary>{esc(q)}</summary><p>{esc(an)}</p></details>" for q, an in x)

# ---------- components: founder, industries, works, services ----------
FOUNDER = ('<figure class="fv"><div class="fv-frame"><img src="/img/founder.webp" width="760" height="1089" fetchpriority="high" alt="Majolagbe Inioluwa, founder of Majoe TechWave"></div>'
           '<figcaption><strong>Majolagbe Inioluwa</strong><span>Founder · Website &amp; SEO Specialist</span></figcaption></figure>')
VIEWER = ('<dialog class="vw" id="viewer" aria-label="Full design preview"><div class="vw-bar"><strong class="vw-t">Design preview</strong>'
          '<button type="button" class="vw-x" data-close>Close ✕</button></div><div class="vw-body"><img alt="Full website design preview"></div></dialog>')
def works_of(k): return [w for w in WORKS if w["i"] == k]
def ic(k): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{IC[k]}</svg>'
def work_card(w):
    if w["id"]:
        m = (f'<a class="wk-m view" href="/img/work/{w["id"]}.webp" data-full="/img/work/{w["id"]}.webp" data-title="{esc(w["t"])}" aria-label="View full design: {esc(w["t"])}">'
             f'<img src="/img/work/{w["id"]}-t.webp" width="640" height="480" loading="lazy" alt="{esc(w["t"])} homepage design"><span class="wk-badge">View full design</span></a>')
    else:
        m = f'<div class="wk-m pvx" style="background:{w["bg"]};color:{w["fg"]}">{esc(w["t"])}</div>'
    return (f'<article class="wk" data-ind="{w["i"]}">{m}<div class="wk-b"><p class="kind">{esc(INDD[w["i"]]["n"])}</p><h3>{esc(w["t"])}</h3><p>{esc(w["d"])}</p>'
            '<ul class="tags">' + "".join(f"<li>{esc(t)}</li>" for t in w["tg"]) + "</ul></div></article>")
def ind_card(i):
    ws = works_of(i["k"]); img = next((w["id"] for w in ws if w["id"]), None); n = len(ws)
    bg = f'<img src="/img/work/{img}-p.webp" width="560" height="700" loading="lazy" alt="">' if img else f'<span class="ind-bg" style="background:{i["bg"]}"></span>'
    sm = (f"{n} project{'s' if n != 1 else ''} · View work" if n else "Portfolio coming soon")
    return f'<a class="ind-card" href="/work/#{i["k"]}" data-ind="{i["k"]}">{bg}<span class="ind-ic">{ic(i["k"])}</span><span class="ind-tx"><strong>{esc(i["n"])}</strong><small>{sm} →</small></span></a>'
def ind_dialog(i):
    ws = works_of(i["k"]); show = [work_card(w) for w in ws[:2]]
    while len(show) < 2:
        show.append('<div class="c cta"><h3>Your project could be next</h3><p>We design and redesign websites for ' + esc(i["n"]) + ' businesses. Tell us about yours and we will review your current site for free.</p>' + a("/free-audit/", "Request a free audit", "btn") + "</div>")
        if not ws: break
    more = a(f'/work/#{i["k"]}', f"See all {len(ws)} projects", "btn") if len(ws) > 2 else a("/work/", "Browse all our work", "btn")
    extra = " " + a(LM, "Limousine & chauffeur websites", "btn o dk") if i["k"] == "transportation" else ""
    return (f'<dialog class="dlg" id="d-{i["k"]}" aria-labelledby="dt-{i["k"]}"><button class="dlg-x" type="button" data-close aria-label="Close">✕</button><div class="dlg-in">'
            f'<p class="eb dk">Industry</p><h2 id="dt-{i["k"]}">{esc(i["n"])}</h2><p class="sub">{esc(i["d"])}</p><div class="g g2">{"".join(show)}</div>'
            f'<p class="bt">{more} {a("/free-audit/", "Get a free audit", "btn o dk")}{extra}</p></div></dialog>')
def ind_grid(): return '<div class="gi">' + "".join(ind_card(i) for i in INDS) + "</div>" + "".join(ind_dialog(i) for i in INDS)
def svc_sq(s, i): return (f'<a class="sq" href="/services/{s["s"]}/"><img src="{SVIMG[s["s"]]}" width="640" height="640" loading="lazy" alt=""><span class="sq-n">{i + 1}</span>'
                          f'<span class="sq-t"><strong>{esc(s["n"])}</strong><small>{esc(s["d"])}</small><em>{esc(s["c"])} →</em></span></a>')
def svc_grid(): return '<div class="gs">' + "".join(svc_sq(s, i) for i, s in enumerate(SV)) + "</div>"
def top_v(h, p, s): return (f'<section class="top"><div class="w tv"><div><h1>{esc(h)}</h1><p class="lead">{esc(p)}</p></div>'
                            f'<div class="sq sqv"><img src="{SVIMG[s["s"]]}" width="640" height="640" alt=""><span class="sq-t"><strong>{esc(s["n"])}</strong></span></div></div></section>')
def brand(img, w, h): return f'<a class="brand" href="/" aria-label="Majoe TechWave home"><img src="{img}" width="{w}" height="{h}" alt=""><span>Majoe <b>TechWave</b></span></a>'

def form(name, fields, btn):
    ac = {"name": "name", "email": "email", "website": "url"}; r = ""
    for i, l, t, req, *o in fields:
        k = f"{name}-{i}"; rq = " required" if req else ""
        if t == "select": inp = f'<select id="{k}" name="{i}"{rq}><option value="">Select…</option>' + "".join(f"<option>{esc(x)}</option>" for x in o[0]) + "</select>"
        elif t == "textarea": inp = f'<textarea id="{k}" name="{i}" rows="5"{rq}></textarea>'
        else: inp = f'<input id="{k}" name="{i}" type="{t}"{rq}' + (f' autocomplete="{ac[i]}"' if i in ac else "") + ">"
        r += f'<p><label for="{k}">{esc(l)}{"" if req else " (optional)"}</label>{inp}</p>'
    if FORM:  # static hosting (GitHub Pages): FormSubmit emails each submission to the address in FORM
        head = (f'<form name="{name}" method="POST" action="{FORM}" data-ajax="1"><input type="hidden" name="_subject" value="New {name} inquiry - Majoe TechWave"><input type="hidden" name="_captcha" value="false">'
                f'<input type="hidden" name="_template" value="table"><input type="hidden" name="_next" value="{S}/thank-you/">'
                f'<p class="hp"><label>Leave this blank <input name="_honey" tabindex="-1" autocomplete="off"></label></p>')
    else:
        head = (f'<form name="{name}" method="POST" action="/thank-you/" data-netlify="true" netlify-honeypot="bot-field"><input type="hidden" name="form-name" value="{name}">'
                f'<p class="hp"><label>Leave this blank <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>')
    return head + f'{r}<button class="btn" type="submit">{esc(btn)}</button><p class="msg" role="status" aria-live="polite"></p></form>'

def header():
    li = "".join(f'<li><a href="{u}">{t}</a></li>' for t, u in NAV)
    return (f'<a class="skip" href="#main">Skip to content</a><header><div class="w bar">{brand("/logo.png", 72, 34)}'
            f'<nav aria-label="Main"><ul>{li}<li><a class="btn" href="/free-audit/">Get a Free Audit</a></li></ul></nav><button id="mb" type="button" aria-label="Toggle menu" aria-expanded="false">Menu</button></div></header>')

def footer():
    col = lambda t, x: f"<div><h3>{t}</h3><ul>" + "".join(f'<li><a href="{u}">{esc(n)}</a></li>' for n, u in x) + "</ul></div>"
    return ('<footer><div class="w fg"><div>' + brand("/logo-light.png", 62, 29) + '<p>Get Found. Get More Inquiries. Grow Your Business.</p>'
            '<p class="sm">SEO, Website Design, Local Search Optimization, and Digital Growth Solutions for Service Businesses.</p></div>'
            + col("Company", [("Home", "/"), ("About Us", "/about/"), ("Services", "/services/"), ("Industries", "/industries/"), ("Our Work", "/work/"), ("Contact", "/contact/"), ("Blog", "/blog/")])
            + col("Services", [("SEO", "/services/seo-services/"), ("Website Design", "/services/website-design/"), ("Google Business Profile Optimization", "/services/google-business-profile-optimization/"), ("Conversion & Booking Optimization", "/services/conversion-booking-optimization/"), ("Payment Gateway Integration", "/services/payment-gateway-integration/"), ("Website Redesign", "/services/website-redesign/")])
            + col("Contact", [(E, f"mailto:{E}"), ("WhatsApp", W), ("LinkedIn", L), ("Privacy Policy", "/privacy/")])
            + '</div><p class="w copy">© <span class="yr">2026</span> Majoe TechWave. All Rights Reserved.</p></footer>')

def page(path, title, desc, body, crumbs=None, schema=None, fn=None, index=True):
    url = S + path; ld = []
    if crumbs: ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": S + u} for i, (n, u) in enumerate([("Home", "/")] + crumbs)]})
    if schema: ld.append(schema)
    ldh = "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ld)
    robots = "" if index else '<meta name="robots" content="noindex">'
    h = (f'<!doctype html><html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><meta name="description" content="{esc(desc)}">'
         f'<link rel="canonical" href="{url}"><meta name="theme-color" content="#03306f">{robots}<meta property="og:type" content="website"><meta property="og:site_name" content="Majoe TechWave">'
         f'<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{S}/og-image.jpg">'
         f'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">{ICONS}<link rel="manifest" href="/site.webmanifest">'
         f'<link rel="stylesheet" href="/style.css"><noscript><style>nav ul{{display:flex!important;position:static!important}}#mb{{display:none!important}}</style></noscript>{ldh}</head>'
         f'<body>{header()}<main id="main">{body}</main>{footer()}{VIEWER}<a class="wa" href="{W}" rel="noopener">WhatsApp</a><script src="/app.js" defer></script></body></html>')
    p = os.path.join(OUT, fn) if fn else os.path.join(OUT, path.strip("/"), "index.html")
    if BASE: h = re.sub(r'(href|src|action|data-full)="/(?!/)', lambda m: f'{m.group(1)}="{BASE}/', h)
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w", encoding="utf-8").write(h)
    if index: SITEMAP.append(path)

ORG = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Majoe TechWave", "url": S, "logo": S + "/logo.png", "image": S + "/og-image.jpg", "email": E, "sameAs": [L],
       "areaServed": "United States", "description": "SEO, website design and digital growth solutions for service businesses."}

# ---------- pages ----------
home = (f'<section class="hero"><div class="w hg"><div><p class="eb">SEO · Website Design · Digital Growth</p><h1>Get Found. Get More Inquiries. Grow Your Business.</h1>'
        '<p class="lead">Your website should do more than exist online. It should help your business attract customers, build trust, and generate new opportunities.</p>'
        '<p>Majoe TechWave provides strategic SEO, professional website design, local search optimization, and conversion-focused digital solutions that help service businesses grow.</p>'
        f'<p class="bt">{a("/free-audit/", "Get a Free Website &amp; SEO Audit", "btn")} {a("/services/", "Explore Our Services", "btn o")}</p></div>{FOUNDER}</div></section>'
        + sec(sh("Your Digital Presence Should Work as Hard as Your Business.", "Potential customers are searching online every day for services like yours. If your business is hard to find, your website is outdated, or your inquiry process is complicated, you could be losing valuable opportunities.")
              + grid([card("Be More Visible", "Improve your online visibility through strategic SEO and local search optimization.", b="1"), card("Build More Trust", "Present your business professionally with a modern, responsive website.", b="2"),
                      card("Generate More Inquiries", "Improve calls to action, contact forms, booking journeys, and conversion opportunities.", b="3"), card("Make It Easier to Buy", "Simplify customer journeys through booking optimization and payment integration.", b="4")], "g4"))
        + sec(sh("Digital Solutions Designed to Move Your Business Forward.", "From building your website to improving your visibility on Google, we provide practical digital solutions designed around your business goals.")
              + svc_grid(), "alt")
        + sec(sh("Websites Designed for Every Industry.", "We design and redesign websites for all kinds of businesses. Select an industry to see past work.")
              + ind_grid() + f'<p class="bt">{a("/industries/", "Explore all industries", "btn o dk")}</p>')
        + sec(sh("Helping Transportation Businesses Get More Bookings Online.", "Your customers are searching for airport transfers, executive transportation, private chauffeurs and special-event travel. We help limousine and transportation businesses strengthen their digital presence and create smoother booking experiences.")
              + f'<p class="bt">{a("/industries/limousine-chauffeur-website-design/", "Get a Free Transportation Website Audit", "btn")} {a("/contact/", "Discuss Your Business Goals", "btn o dk")}</p>', "alt")
        + sec(sh("A Look at What We Create.", "Great digital experiences combine attractive design, clear communication, functionality and a strong user journey.")
              + f'<div class="gw">{"".join(work_card(w) for w in FEAT)}</div>' + f'<p class="bt">{a("/work/", "View all our work", "btn")}</p>')
        + sec(sh("More Than a Website. A Better Digital Foundation for Growth.", "A business website should support real business objectives. We combine design, search visibility and customer experience improvements.") + grid([card(t, d) for t, d in WHY]), "alt")
        + proc()
        + band("Not Sure What's Holding Your Website Back?", "Your website may have opportunities to improve its design, search visibility, mobile experience, or ability to generate inquiries. Let us review your current digital presence and identify practical areas for improvement.", "Request Your Free Website & SEO Audit", "/free-audit/")
        + band("Ready to Build a Stronger Online Presence?", "Whether you need a new website, better Google visibility, improved booking functionality, or a complete redesign, Majoe TechWave can help you take the next step.", "Let's Talk About Your Business", "/contact/", "View Our Services", "/services/"))
page("/", "Majoe TechWave | SEO & Website Design for Service Businesses", "SEO, website design and digital growth solutions that help service businesses get found online, attract customers and generate more inquiries.", home, schema=ORG)

page("/services/", "SEO, Website Design & Digital Services | Majoe TechWave", "Explore Majoe TechWave services: SEO, website design, Google Business Profile optimization, conversion and booking optimization, payment integration and redesign.",
     top("Digital Solutions Designed to Move Your Business Forward", "From building your website to improving your visibility on Google, we provide practical digital solutions designed around your business goals.")
     + sec(svc_grid()) + proc() + band("Not sure which service you need?", "Request a free audit and we'll point you to the practical next steps.", "Get a Free Website & SEO Audit", "/free-audit/"), crumbs=[("Services", "/services/")])
for s in SV:
    pth = f'/services/{s["s"]}/'
    body = (top_v(s["h"], s["i"], s) + sec(f'<div class="g g2"><div><h2>Problems this solves</h2>{ul(s["p"])}</div><div><h2>What\'s included</h2>{ul(s["x"])}</div></div>')
            + sec(sh("Benefits") + grid([card(t, "", b=str(i + 1)).replace("<p></p>", "") for i, t in enumerate(s["b"])]), "alt") + proc()
            + sec(sh("Frequently asked questions") + faq(s["f"])) + sec(sh("Related services") + grid([card(SVD[r]["n"], SVD[r]["d"], f"/services/{r}/", SVD[r]["c"]) for r in s["r"]]), "alt")
            + band("Ready to talk about " + s["n"].split(" (")[0] + "?", "Tell us about your business and goals and we'll suggest practical next steps.", "Get a Free Website & SEO Audit", "/free-audit/", "Contact Majoe TechWave", "/contact/"))
    page(pth, s["t"], s["m"], body, crumbs=[("Services", "/services/"), (s["n"], pth)],
         schema={"@context": "https://schema.org", "@type": "Service", "name": s["n"], "description": s["m"], "url": S + pth, "areaServed": "United States", "provider": {"@type": "ProfessionalService", "name": "Majoe TechWave", "url": S}})

page("/industries/", "Industries We Serve | Majoe TechWave", "Website design and redesign for every industry: transportation, home improvement, real estate, healthcare, beauty, professional services, events, fitness, automotive, retail, education and travel.",
     top("Websites Built for Every Kind of Business", "We design and redesign websites across industries. Choose yours to see past work, or tell us about a business we haven't listed.")
     + sec(ind_grid())
     + band("Don't see your industry?", "If you run a service business, we can likely help. Tell us about it.", "Contact Majoe TechWave", "/contact/"), crumbs=[("Industries", "/industries/")])
page(LM, "Limousine & Chauffeur Website Design and SEO | Majoe TechWave", "Website design, local SEO, Google Business Profile optimization and booking optimization for limousine, chauffeur, black car and party bus companies.",
     top("Helping Transportation Businesses Get More Bookings Online", "Your customers are searching for airport transfers, executive transportation, private chauffeurs, special-event transportation and luxury travel services online. We help limousine and transportation businesses strengthen their digital presence and create smoother booking experiences.")
     + sec(sh("How we can help") + ul(["Limousine company website design", "Chauffeur service landing pages", "Local SEO for transportation businesses", "Google Business Profile optimization", "Airport transportation service pages", "Wedding and event transportation pages", "Online quote request forms", "Reservation and booking optimization", "Mobile-friendly inquiry experiences", "Payment gateway integration", "Website redesign and improvements"]))
     + sec(sh("What matters most on a transportation website") + grid([card("Service pages that match searches", "Separate pages for airport transfers, weddings, corporate travel and events help search engines and customers find the right service."), card("A fast quote or booking path", "Most customers decide on a phone. Short forms and tap-to-call options reduce drop-off."), card("A complete local profile", "A well-optimized Google Business Profile helps nearby customers understand and contact you."), card("Trust at first glance", "Clear fleet, service-area and contact information makes a professional first impression.")]), "alt")
     + sec(sh("Recent transportation websites", "A few of the booking-focused designs we have created for chauffeur, limousine and car rental brands.") + f'<div class="gw">{"".join(work_card(w) for w in works_of("transportation"))}</div>') + band("Get a free review of your transportation website", "We'll look at design, search visibility, mobile experience and booking flow, then share practical improvements.", "Get a Free Transportation Website Audit", "/free-audit/", "Discuss Your Business Goals", "/contact/"),
     crumbs=[("Industries", "/industries/"), ("Limousine & Chauffeur", LM)])

chips = '<div class="fb-bar" role="group" aria-label="Filter by industry"><button type="button" class="fb on" data-f="all" aria-pressed="true">All</button>' + "".join(f'<button type="button" class="fb" data-f="{i["k"]}" aria-pressed="false">{esc(i["n"])}</button>' for i in INDS if works_of(i["k"])) + "</div>"
page("/work/", "Our Work | Majoe TechWave", "Selected website designs by Majoe TechWave across transportation, home improvement, real estate, healthcare, beauty, professional services, events, automotive, retail and travel.",
     top("A Look at What We Create", "We believe great digital experiences should combine attractive design, clear communication, functionality and a strong user journey. Filter by industry to see projects like yours.")
     + sec(chips + f'<div class="gw">{"".join(work_card(w) for w in WORKS)}</div>') + band("Want a site like these?", "Let's talk about your business and goals.", "Let's Talk About Your Business", "/contact/"), crumbs=[("Our Work", "/work/")])
page("/about/", "About Majoe TechWave | Website & SEO Specialists", "Majoe TechWave is a digital solutions business helping service businesses strengthen their online presence with website design, SEO and practical digital solutions.",
     top("About Majoe TechWave", "A digital solutions business focused on helping service-based businesses strengthen their online presence and create better opportunities for growth.")
     + sec("<p>We believe a successful digital presence involves more than having a website. Businesses need to be discoverable, communicate their value clearly, build trust, and make it easy for customers to take action. That is why we combine professional website design, search engine optimization, local search visibility, conversion improvements and practical digital solutions.</p>")
     + sec('<div class="ab">' + FOUNDER + '<div><p class="eb dk">Meet the founder</p><h2>Majolagbe Inioluwa</h2><p class="tag">Founder · Website &amp; SEO Specialist</p><p>Majolagbe designs and builds websites on WordPress and Wix, optimizes Google Business Profiles and helps service businesses get found online. Every project starts with understanding how your customers search and decide, then building a site that makes it easy to contact you.</p><p>As founder, Majolagbe leads Majoe TechWave and its approach to practical, business-focused digital work.</p>' + f'<p class="bt">{a("/contact/", "Talk to Majolagbe", "btn")} {a("/work/", "See our work", "btn o dk")}</p></div></div>', "alt")
     + sec(grid([card("Our Mission", "To help businesses build stronger digital experiences, improve online visibility, and turn digital opportunities into meaningful customer inquiries."), card("Our Vision", "To become a trusted digital growth partner for service-based businesses by delivering thoughtful, effective, and business-focused digital solutions.")], "g2") + "<h2>Our Values</h2>" + ul(["Quality", "Transparency", "Innovation", "Customer satisfaction", "Continuous improvement", "Practical problem-solving", "Long-term business growth"]))
     + band("Ready to talk?", "Tell us about your business and goals.", "Let's Talk About Your Business", "/contact/"), crumbs=[("About Us", "/about/")])
page("/contact/", "Contact Majoe TechWave | Website & SEO Help", "Contact Majoe TechWave about a new website, SEO, Google visibility, booking optimization or a website redesign.",
     top("Let's Talk About Your Business.", "Have a project in mind? Need a new website? Want to improve your Google visibility or make it easier for customers to contact and book your services? We would love to learn about your business.")
     + sec('<div class="g g2 cf"><div>' + form("contact", [("name", "Full Name", "text", 1), ("business", "Business Name", "text", 1), ("email", "Email Address", "email", 1), ("website", "Website URL", "url", 0), ("industry", "Business Industry", "select", 1, [i["n"] for i in INDS] + ["Other"]),
                                                      ("service", "Service Required", "select", 1, SVC_OPTS), ("message", "Tell Us About Your Project", "textarea", 1)], "Send My Inquiry")
           + f'</div><div class="c"><h2>Other ways to reach us</h2><ul class="ck"><li>Email: {a("mailto:" + E, E)}</li><li>{a(W, "Message us on WhatsApp")}</li><li>{a(L, "Connect on LinkedIn")}</li></ul></div></div>'), crumbs=[("Contact", "/contact/")])
page("/free-audit/", "Free Website & SEO Audit Request | Majoe TechWave", "Request a free website and SEO audit from Majoe TechWave. We review design, search visibility, mobile experience and inquiry flow.",
     top("Request Your Free Website & SEO Audit", "We'll review your current digital presence (design, search visibility, mobile experience and ability to generate inquiries) and point out practical areas for improvement.")
     + sec('<div class="narrow">' + form("audit", [("name", "Name", "text", 1), ("business", "Business Name", "text", 1), ("email", "Email", "email", 1), ("website", "Website URL", "url", 1), ("challenge", "Main Challenge", "textarea", 1)], "Request My Free Audit") + "</div>"), crumbs=[("Free Audit", "/free-audit/")])
page("/blog/", "Resources & Blog | Majoe TechWave", "Upcoming guides on SEO, website design, local search and booking optimization for service businesses.",
     top("Resources", "Practical guides for service businesses are being prepared. Planned topics:") + sec(grid([card(t, "Coming soon.") for t in BLOG])), crumbs=[("Blog", "/blog/")])
page("/privacy/", "Privacy Policy | Majoe TechWave", "How Majoe TechWave collects and uses information submitted through its website forms.",
     top("Privacy Policy", "How we handle information you share with us.") + sec(f"<h2>What we collect</h2><p>When you submit the contact or audit form, we receive the details you enter: name, business name, email address, website URL and your message. If you email or message us on WhatsApp, we receive what you send.</p><h2>How we use it</h2><p>We use it only to respond to your inquiry, prepare any audit you request and discuss potential work. We do not sell your information.</p><h2>Hosting, cookies and tracking</h2><p>This site is hosted on {HOST}, which keeps standard server logs. {FORMNOTE} The site does not currently use advertising cookies or analytics tools. If that changes, this policy will be updated.</p><h2>Your choices</h2><p>To access, correct or delete your information, email {a('mailto:' + E, E)}.</p>"), crumbs=[("Privacy Policy", "/privacy/")])
page("/thank-you/", "Thank You | Majoe TechWave", "Thanks for contacting Majoe TechWave.", top("Thank you", "Your inquiry has been received. We will reply by email as soon as we can.") + sec(f'<p>{a("/", "Back to home", "btn")}</p>'), index=False)
page("/404", "Page Not Found | Majoe TechWave", "This page could not be found.", top("Page not found", "The page you're looking for doesn't exist or has moved.") + sec(f'<p>{a("/", "Go to homepage", "btn")} {a("/contact/", "Contact us", "btn o dk")}</p>'), fn="404.html", index=False)

# ---------- sitemap, robots, manifest ----------
open(f"{OUT}/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{S}{p}</loc></url>" for p in SITEMAP) + "</urlset>")
open(f"{OUT}/robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {S}/sitemap.xml\n")
json.dump({"name": "Majoe TechWave", "short_name": "Majoe", "start_url": BASE + "/", "display": "standalone", "theme_color": "#03306f", "background_color": "#ffffff",
           "icons": [{"src": BASE + "/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": BASE + "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, open(f"{OUT}/site.webmanifest", "w"))
print("built", len(SITEMAP), "indexable pages")
