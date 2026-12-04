#!/usr/bin/env python3
"""Teal mosaic front page for Friday 4 December 2026 (build-time renderer)."""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (18, 38, 42); CREAM = (250, 246, 232); PAPER = (255, 252, 240)
TEAL = (0, 105, 110); DEEP = (4, 47, 56); MID = (13, 128, 128)
AQUA = (64, 190, 178); SAND = (238, 201, 120); RED = (190, 38, 44)
MUT = (86, 104, 104); WHITE = (255, 255, 255)

def font(size, bold=False):
    names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
             "LiberationSans-Bold.ttf" if bold else "LiberationSans-Regular.ttf"]
    for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/liberation/"):
        for n in names:
            try: return ImageFont.truetype(base + n, size)
            except OSError: pass
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), DEEP)
d = ImageDraw.Draw(img, "RGBA")
# mosaic tile field: deterministic teal checker of varied shades
shades = [(4,47,56),(6,64,72),(8,82,88),(5,58,70),(10,96,100),(3,40,50)]
for ty in range(0, H, 64):
    for tx in range(0, W, 64):
        d.rectangle([tx, ty, tx+63, ty+63], fill=shades[(tx//64*3+ty//64*5) % len(shades)])
        d.rectangle([tx, ty, tx+63, ty+63], outline=(255,255,255,18))

def box(x, y, w, h, fill=PAPER, outline=None, rad=10, width=1):
    d.rounded_rectangle([x, y, x+w-1, y+h-1], rad, fill=fill, outline=outline, width=width)

def wrap(text, f, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        t = (cur + " " + word).strip()
        if d.textlength(t, font=f) <= width: cur = t
        else: lines.append(cur); cur = word
    if cur: lines.append(cur)
    return lines

def para(x, y, text, f, width, fill=INK, lh=None, max_lines=9):
    lh = lh or f.size + 3
    for line in wrap(text, f, width)[:max_lines]:
        d.text((x, y), line, font=f, fill=fill); y += lh
    return y

# --- ticker, top-left ---
box(12, 12, 488, 106, fill=(255, 248, 220), rad=12)
d.rectangle([12, 12, 92, 42], fill=RED)
d.text((22, 17), "TICKER", font=font(17, True), fill=WHITE)
d.text((102, 17), "FRIDAY SNAPSHOTS - NOT CLOSES", font=font(13, True), fill=RED)
d.text((22, 48), "BTC near $51,100  |  Brent ~$93  |  Gold ~$3,735/oz",
       font=font(15, True), fill=INK)
d.text((22, 72), "Sensex 83,796.94 (+0.52%)  |  STOXX 654.91 (-0.25%)",
       font=font(14), fill=INK)
d.text((22, 93), "US payrolls -6,000  |  RBI 6.00%  |  OpenAI ~$50bn",
       font=font(14), fill=INK)

# --- masthead, top-right ---
box(512, 12, 500, 106, fill=(2, 34, 42), outline=AQUA, rad=12, width=2)
d.text((532, 20), "THE WORLD TODAY", font=font(15, True), fill=AQUA)
d.text((530, 40), "Friday 4 December 2026", font=font(33, True), fill=WHITE)
d.text((532, 84), "41 STORIES  -  13 LEAD CARDS  -  SOURCES ON EVERY CARD",
       font=font(13, True), fill=SAND)

CARDS = [
 (8, "INDIA - RATES", "RBI hikes repo rate 50bp to 6.00%",
  "MPC votes 5-1 on Friday. October retail inflation 6.09%, above the 6% tolerance cap; stance stays 'calibrated tightening'.",
  "RBI - Reuters", "OFFICIAL"),
 (1, "INDONESIA - PAPUA", "62 dead in Papua, 2 in Kendari",
  "Police announce Friday: 64 deaths in all, 69 injured, 11,111 displaced; Wamena 39 dead. Unrest was mainly 1-2 Dec.",
  "Reuters - AP", "OFFICIAL"),
 (12, "NORTH KOREA - SUB", "8,700-ton nuclear sub nears final stage",
  "South Korean military intelligence, disclosed Friday: exterior in final construction. Reactor fit and service date unclear.",
  "Reuters - Yonhap", "REPORTED"),
 (2, "RUSSIA - SAROV", "5 workers die at nuclear-weapons centre",
  "Thursday night 3 Dec, disclosed Friday: gunpowder self-exploded at a conventional facility; fire out, radiation normal.",
  "Reuters - AP", "OFFICIAL"),
 (3, "UKRAINE - WAR", "Kyiv says it struck Sverdlov explosives plant",
  "Dzerzhinsk overnight into Friday; Arsenal No.53 GRAU also targeted; governor: 2 industrial sites damaged.",
  "Reuters - Ukraine General Staff", "REPORTED"),
 (4, "GAZA - AID", "Displacement sites are 'disaster zones'",
  "Committee Friday urges move to higher ground. 22,500 tents flooded/damaged (Thu); child drowned Wed.",
  "Anadolu - ANTARA", "REPORTED"),
 (5, "IRAN - HORMUZ", "IRGC: 3 tankers hit mines and burned",
  "Claimed Friday, overnight: 2 north of Khasab, 1 near Musandam. No names or casualties given; not independently verified.",
  "AP - Arab News", "CLAIM"),
 (6, "RUSSIA - UK / FRANCE", "Transcript row: envoy calls it fake",
  "UK envoy Nigel Casey in Moscow Friday; France summons senior Russian official in Paris.",
  "Reuters - AP", "CONFIRMED"),
 (7, "UNITED STATES - JOBS", "November payrolls fall 6,000",
  "Far below +90,000 forecast; unemployment 4.1% to 4.0% as labour force shrank. October revised to +144,000.",
  "Reuters - BLS", "OFFICIAL"),
 (9, "MARKETS - CRYPTO", "Bitcoin tests $50,000 on Friday",
  "Near $51,100 in Friday snapshot, lowest since August 2024. US spot bitcoin ETFs lost $715.6m on Thursday.",
  "CoinDesk - Reuters", "TODAY"),
 (10, "TECH - OPENAI", "Revenue ~$50bn, flat for two months",
  "WSJ Friday: revenue to November ~20% below Q4 internal target; Nvidia about -4% early.",
  "WSJ - Investopedia", "REPORTED"),
 (11, "SOUTH KOREA - COURTS", "Yoon sentence cut 30 to 23 years",
  "Seoul appeals court Friday, North Korea drone case. Kim Yong-hyun also 23 years; Yeo In-hyung 10 years.",
  "Reuters - Yonhap", "CONFIRMED"),
 (13, "SAUDI - HOUTHI", "Cruise missile toward Riyadh intercepted",
  "Saudi air defences Friday, second straight night. Debris injuring four was Thursday.",
  "Al Jazeera - SPA", "REPORTED"),
]

ACCENTS = [TEAL, RED, (38, 84, 160), (120, 70, 20), (90, 60, 140), (170, 90, 20),
           RED, (60, 60, 120), (20, 110, 70), (190, 130, 10), (30, 120, 150),
           (110, 40, 90), (150, 60, 30)]

def scene(x, y, seed, col):
    """Small deterministic pictogram tile in a card corner."""
    box(x, y, 48, 28, fill=(232, 244, 240), rad=6)
    k = seed % 5
    if k == 0:
        for i, bh in enumerate((8, 14, 20)):
            d.rectangle([x+7+i*13, y+24-bh, x+15+i*13, y+24], fill=col)
    elif k == 1:
        d.ellipse([x+14, y+4, x+34, y+24], outline=col, width=3)
    elif k == 2:
        d.polygon([(x+8, y+23), (x+24, y+5), (x+40, y+23)], outline=col, width=3)
    elif k == 3:
        d.line([x+6, y+21, x+18, y+11, x+28, y+17, x+42, y+6], fill=col, width=3)
    else:
        for i in range(3):
            d.ellipse([x+7+i*14, y+9, x+17+i*14, y+19], fill=col)

def card(x, y, w, h, idx, hero=False):
    num, kick, head, body, src, status = CARDS[idx]
    col = ACCENTS[idx]
    box(x, y, w, h, fill=PAPER, outline=col, rad=10, width=2)
    d.ellipse([x+8, y+8, x+34, y+34], fill=col)
    t = str(num); f = font(15, True)
    d.text((x+21-d.textlength(t, font=f)/2, y+12), t, font=f, fill=WHITE)
    d.text((x+40, y+13), kick, font=font(10, True), fill=col)
    scene(x+w-58, y+6, num, col)
    yy = para(x+10, y+36, head, font(16 if hero else 15, True), w-20, lh=19 if hero else 17, max_lines=2)
    para(x+10, yy+1, body, font(10), w-20, fill=(44, 58, 60), lh=13, max_lines=4)
    d.line([x+10, y+h-22, x+w-10, y+h-22], fill=(210, 220, 214), width=1)
    d.text((x+10, y+h-18), src, font=font(10), fill=MUT)
    sf = font(10, True)
    d.text((x+w-10-d.textlength(status, font=sf), y+h-18), status, font=sf,
           fill=RED if status == "CLAIM" else TEAL)

# mosaic grid: hero row 8-1-12, then three rows, last card beside map
for i in range(3): card(12+i*254, 126, 244, 150, i, hero=True)
for r in range(3):
    for c in range(3): card(12+c*254, 284+r*140, 244, 132, 3+r*3+c)
card(380, 704, 184, 216, 12)

# --- map, bottom-left ---
mx, my, mw, mh = 12, 704, 360, 216
box(mx, my, mw, mh, fill=(6, 58, 74), outline=AQUA, rad=10, width=2)
d.text((mx+12, my+8), "WHERE IT HAPPENED", font=font(14, True), fill=SAND)
land = [(30,70,120,52),(95,120,70,44),(150,58,120,40),(185,102,74,52),
        (255,72,86,58),(292,132,52,34),(140,128,44,30)]
for lx, ly, lw, lh in land:
    d.rounded_rectangle([mx+lx, my+ly, mx+lx+lw, my+ly+lh], 18, fill=(38, 138, 128))
pins = [(70,86,"7"),(196,72,"2/6"),(178,88,"3"),(205,108,"4"),(222,118,"5"),
        (238,128,"13"),(282,104,"8"),(306,84,"11/12"),(322,146,"1")]
for px, py, lab in pins:
    d.ellipse([mx+px-7, my+py-7, mx+px+7, my+py+7], fill=RED, outline=WHITE, width=2)
    d.text((mx+px+9, my+py-6), lab, font=font(11, True), fill=WHITE)
para(mx+12, my+mh-34, "Pins = lead-card numbers. Hormuz pin is an unverified CLAIM.",
     font(11, True), mw-24, fill=WHITE, lh=14)

# --- date check + timeline, bottom of main column ---
dx, dy, dw, dh = 572, 704, 192, 216
box(dx, dy, dw, dh, fill=(255, 238, 234), outline=RED, rad=10, width=2)
d.text((dx+10, dy+8), "DATE CHECK", font=font(15, True), fill=RED)
para(dx+10, dy+30,
     "Not Friday news: 1-tanker Hormuz claim Thu; Gaza tents Thu, drowning Wed; "
     "Sarov blast Thu night; Houthi debris Thu; Papua unrest 1-2 Dec.",
     font(11), dw-20, lh=14)
d.line([dx+10, dy+128, dx+dw-10, dy+128], fill=RED, width=1)
d.text((dx+10, dy+134), "TIMELINE (UTC)", font=font(12, True), fill=TEAL)
para(dx+10, dy+152, "08:00 STOXX -0.25%  |  12:47 M5.3 Solomon Is.  |  Fri BTC ~$51,100",
     font(11), dw-20, lh=14)

ALSO = [
 "OECD lifts world growth to 3.2% in 2026, 3.3% in 2027-28 - OECD/Reuters",
 "EU duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 yrs - Reuters/MLex",
 "Mercosur leaders meet in Montevideo amid Milei-Lula tension - Reuters/CNA",
 "Abby Choi ex-husband and 2 ex-in-laws jailed for life in Hong Kong - AP/BBC",
 "Ethiopia amended constitution effective 8 Dec; approved Thu - Abay Times/EBC",
 "Paris: ~40 nations plan sanctions on Russia 'shadow fleet' - Reuters/Le Monde",
 "Estonia warns it would close Baltic Sea to Russia if attacked - RND/DW",
 "Kyiv mourning day; power sometimes 700MW of 1,600MW needed - Reuters/SRN",
 "Bodies of 4 Syrian officers reach Damascus; died Thu in Saudi - SANA/MEE",
 "Trump: Putin not expected at Florida G20, 14-15 Dec - AP/NY Post",
 "Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m - Reuters/AP",
 "Japan weighs ~70tn yen ($439bn) 5-yr defence budget vs 43tn plan - Reuters",
 "France to back EU Tesla assisted-driving approval; vote 15 Dec - Reuters",
 "Six EU public banks plan at least 500m euro defence funds - Reuters/Euronext",
 "Tesla sends assisted-driving upgrade to some China models Fri - Reuters",
 "Kioxia files draft US listing; buyback up to 25%, 2.2tn yen - Reuters",
 "AirAsia carbon surcharge RM2-RM15 international from 15 Jan - Reuters/AFP",
 "Sensex +429.57 (0.52%) to 83,796.94; Nifty +50.40 - Hindu BusinessLine",
 "Europe opens lower: STOXX 600 -0.25% to 654.91, 08:00 GMT - Reuters",
 "Brent ~$93 and gold ~$3,735/oz in Friday snapshot - Moneycontrol/HBL",
 "Verstappen fastest Abu Dhabi FP1, 1:26.381; Leclerc +0.254 - BBC/F1i",
 "Real Madrid extend captain Fede Valverde to 30 June 2031 - RM/Reuters",
 "Andhra chase 204/5 to beat Punjab 203/8, first SMAT final - IANS",
 "KL Rahul replaces Shreyas Iyer as India ODI vice-captain - Reuters",
 "Capt Amarinder Singh quits BJP, returns to Congress after 5 yrs - HBL",
 "Esther Wanja Muthoni back in Kenya with baby; sentence quashed 28 Nov",
 "M5.3 quake 12:47 UTC, 113km NW of Lata, Solomon Is, 10km deep - USGS",
 "Baroda 167/3 chase 162, beat Vidarbha by 7 wkts; final Sun - Hollywoodbets",
]

# --- ALSO rail, right vertical ---
ax, ay, aw, ah = 772, 126, 240, 794
box(ax, ay, aw, ah, fill=(255, 250, 235), outline=SAND, rad=10, width=2)
d.rectangle([ax, ay, ax+aw-1, ay+34], fill=TEAL)
d.text((ax+12, ay+8), "ALSO TODAY  14-41", font=font(16, True), fill=WHITE)
yy = ay + 40
for i, item in enumerate(ALSO):
    d.text((ax+8, yy), str(14+i), font=font(10, True), fill=RED)
    yy = para(ax+32, yy, item, font(10), aw-42, lh=12, max_lines=2)
    yy += 3
    if i < len(ALSO)-1:
        d.line([ax+10, yy-2, ax+aw-10, yy-2], fill=(225, 218, 195), width=1)

# --- bottom KPI strip ---
box(12, 928, 1000, 84, fill=(2, 34, 42), outline=AQUA, rad=12, width=2)
kpis = [("64", "Papua+Kendari deaths"), ("6.00%", "RBI repo rate"),
        ("-6,000", "US Nov payrolls"), ("~$50bn", "OpenAI revenue"),
        ("8,700t", "N. Korea submarine"), ("41", "stories, all sourced")]
for i, (big, small) in enumerate(kpis):
    x = 32 + i*164
    d.text((x, 938), big, font=font(26, True), fill=SAND if i % 2 else AQUA)
    d.text((x, 972), small, font=font(12), fill=WHITE)
    if i: d.line([x-14, 940, x-14, 1000], fill=(40, 100, 108), width=1)

img = img.convert("RGB")
img.save("entry.png", optimize=True)
print("entry.png", img.size)
