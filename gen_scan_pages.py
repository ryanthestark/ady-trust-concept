#!/usr/bin/env python3
"""Generate working QR scan landing pages + printable QR tag PDF for the ADY concept demo."""
import io
import qrcode
from PIL import Image, ImageDraw, ImageFont

BASE = "https://ryanthestark.github.io/ady-trust-concept"

SHELL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="theme-color" content="#000000">
<title>{title}</title>
<style>
* {{ margin:0; padding:0; box-sizing:border-box; -webkit-tap-highlight-color:transparent; }}
html,body {{ min-height:100%; background:#000; color:#f4f6fa;
  font-family:-apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", Roboto, sans-serif; }}
body::before {{ content:""; position:fixed; inset:0; z-index:0; pointer-events:none;
  background:
    radial-gradient(ellipse 60% 40% at 20% 10%, {glow1} 0%, transparent 70%),
    radial-gradient(ellipse 55% 45% at 85% 30%, {glow2} 0%, transparent 70%),
    radial-gradient(ellipse 70% 50% at 50% 100%, {glow3} 0%, transparent 70%);
  filter:blur(30px); opacity:.75; }}
body::after {{ content:""; position:fixed; inset:0; z-index:1; pointer-events:none;
  background:radial-gradient(ellipse at center, transparent 50%, rgba(0,0,0,0.7) 100%); }}
.wrap {{ position:relative; z-index:5; max-width:430px; margin:0 auto; padding:26px 20px 60px; min-height:100vh; display:flex; flex-direction:column; }}
.brandtag {{ text-align:center; font-size:10px; letter-spacing:2.5px; text-transform:uppercase; color:rgba(244,246,250,0.4); margin-bottom:26px; }}
.brandtag b {{ color:rgba(244,246,250,0.75); }}
.card {{ border-radius:22px; padding:22px 19px; margin-bottom:14px;
  background:linear-gradient(160deg, rgba(255,255,255,0.09), rgba(255,255,255,0.03));
  border:1px solid rgba(255,255,255,0.12);
  backdrop-filter:blur(24px); -webkit-backdrop-filter:blur(24px);
  box-shadow:0 14px 44px rgba(0,0,0,0.5), inset 0 1px 0 rgba(255,255,255,0.14); }}
h1 {{ font-size:23px; font-weight:750; letter-spacing:-0.4px; line-height:1.2; }}
.sub {{ color:rgba(244,246,250,0.6); font-size:13.5px; line-height:1.55; margin-top:8px; }}
.action {{ display:flex; align-items:center; justify-content:center; gap:9px; width:100%; border:none; border-radius:15px;
  padding:16px; margin-top:10px; font-family:inherit; font-size:15px; font-weight:700; cursor:pointer; text-decoration:none; color:#fff;
  transition:transform .15s cubic-bezier(.3,1.6,.5,1); }}
.action:active {{ transform:scale(.96); }}
.a-primary {{ background:linear-gradient(90deg, rgba(52,230,168,0.9), rgba(52,230,168,0.55)); box-shadow:0 6px 24px rgba(52,230,168,0.28); color:#04150e; }}
.a-secondary {{ background:rgba(255,255,255,0.09); border:1px solid rgba(255,255,255,0.16); }}
.a-urgent {{ background:linear-gradient(90deg, rgba(252,110,110,0.9), rgba(252,110,110,0.6)); box-shadow:0 6px 24px rgba(252,110,110,0.28); }}
.row {{ display:flex; align-items:center; gap:11px; padding:10px 0; border-bottom:1px solid rgba(255,255,255,0.06); font-size:13.5px; }}
.row:last-child {{ border-bottom:none; }}
.row b {{ font-weight:650; }}
.row .lbl {{ color:rgba(244,246,250,0.45); font-size:11px; text-transform:uppercase; letter-spacing:0.8px; width:86px; flex-shrink:0; }}
.verified-pill {{ display:inline-flex; align-items:center; gap:6px;
  background:rgba(52,230,168,0.1); border:1px solid rgba(52,230,168,0.35);
  color:rgb(52,230,168); font-size:11.5px; padding:4px 11px; border-radius:20px; margin-top:12px; }}
#statusBox {{ display:none; text-align:center; padding:16px 4px 4px; }}
.pulse-ring {{ width:64px; height:64px; margin:4px auto 14px; position:relative; }}
.pulse-ring .core {{ position:absolute; inset:20px; border-radius:50%; background:rgb(52,230,168); box-shadow:0 0 22px rgba(52,230,168,0.8); animation:cb 1.2s ease-in-out infinite; }}
.pulse-ring .wave {{ position:absolute; inset:0; border-radius:50%; border:1.5px solid rgba(52,230,168,0.5); animation:wo 1.6s ease-out infinite; }}
.pulse-ring .wave:nth-child(2) {{ animation-delay:.55s; }}
.pulse-ring .wave:nth-child(3) {{ animation-delay:1.1s; }}
@keyframes wo {{ from{{transform:scale(.4);opacity:1}} to{{transform:scale(1.3);opacity:0}} }}
@keyframes cb {{ 0%,100%{{transform:scale(1)}} 50%{{transform:scale(1.2)}} }}
.foot {{ margin-top:auto; padding-top:26px; text-align:center; font-size:10px; color:rgba(244,246,250,0.3); line-height:1.6; }}
#distLine {{ font-size:13px; color:rgba(244,246,250,0.55); margin-top:8px; min-height:18px; }}
.medical-flag {{ background:rgba(252,110,110,0.12); border:1px solid rgba(252,110,110,0.4); border-radius:12px; padding:11px 13px; margin-top:12px; font-size:13px; line-height:1.5; color:rgba(255,200,200,0.95); }}
</style>
</head>
<body>
<div class="wrap">
  <div class="brandtag"><b>ADY</b> · verified scan · concept demo</div>
  {body}
  <div class="foot">Concept demonstration with illustrative data.<br>Vision and product names belong to Actions Define You.</div>
</div>
{script}
</body>
</html>
"""

def page(filename, title, glow1, glow2, glow3, body, script=""):
    html = SHELL.format(title=title, glow1=glow1, glow2=glow2, glow3=glow3, body=body, script=script)
    with open(filename, "w") as f:
        f.write(html)
    print("wrote", filename)

EMERALD = "rgba(52,230,168,0.20)"
CYAN = "rgba(96,205,250,0.20)"
AZURE = "rgba(88,140,255,0.20)"
VIOLET = "rgba(167,139,250,0.18)"
RED = "rgba(252,110,110,0.20)"

# ---------- 1. Found item: Emma's backpack ----------
page("found-emma.html", "Found — Emma's Backpack", EMERALD, CYAN, AZURE, """
  <div class="card">
    <h1>You found Emma Keller's backpack</h1>
    <div class="sub">Thank you. The owner has already been told someone scanned this tag. You don't need anyone's phone number — everything routes through verified channels.</div>
    <div class="verified-pill">
      <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><path d="M20 6L9 17l-5-5"/></svg>
      Owner identity verified · ADY-UID ········4471-E
    </div>
    <div id="statusBox">
      <div class="pulse-ring"><div class="wave"></div><div class="wave"></div><div class="wave"></div><div class="core"></div></div>
      <div class="sub" style="margin-top:0"><b style="color:#fff">Owner notified.</b> Dana Keller received your scan with approximate location. Expect contact within minutes.</div>
    </div>
    <button class="action a-primary" onclick="notifyOwner(this)">I have it — notify the owner</button>
    <a class="action a-secondary" href="sms:+15555550142&body=Hi%2C%20I%20found%20Emma%27s%20backpack%20scanned%20via%20the%20ADY%20tag.">Message the guardian</a>
  </div>
  <div class="card">
    <div class="row"><span class="lbl">Item</span><b>Blue backpack, unicorn keychain</b></div>
    <div class="row"><span class="lbl">Owner</span><b>Emma Keller, age 9</b></div>
    <div class="row"><span class="lbl">Guardian</span><b>Dana Keller — verified parent</b></div>
    <div class="row"><span class="lbl">Reward</span><b>The Kellers say thank you in advance</b></div>
  </div>
""", """
<script>
function notifyOwner(btn){
  btn.style.display='none';
  document.getElementById('statusBox').style.display='block';
  if(navigator.geolocation){
    navigator.geolocation.getCurrentPosition(()=>{}, ()=>{}, {timeout:5000});
  }
}
</script>
""")

# ---------- 2. Found pet: Max ----------
page("found-max.html", "Found — Max", VIOLET, CYAN, EMERALD, """
  <div class="card">
    <h1>You found Max — small brown dog, red collar</h1>
    <div class="sub">He is probably very happy to see you. His family has already been notified of this scan. Please keep him close — he is friendly and knows his name.</div>
    <div class="verified-pill">
      <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><path d="M20 6L9 17l-5-5"/></svg>
      Registered animal · verified owner · ADY Things
    </div>
    <div id="statusBox">
      <div class="pulse-ring"><div class="wave"></div><div class="wave"></div><div class="wave"></div><div class="core"></div></div>
      <div class="sub" style="margin-top:0"><b style="color:#fff">The Martinez-Keller family is on their way.</b> They can see the scan location.</div>
    </div>
    <button class="action a-primary" onclick="notifyOwner(this)">I have Max — bring me home</button>
    <a class="action a-secondary" href="sms:+15555550142&body=Hi%2C%20I%20have%20Max%21%20Scanned%20his%20tag.">Message the family</a>
  </div>
  <div class="card">
    <div class="row"><span class="lbl">Animal</span><b>Dachshund mix, 4 yrs, friendly</b></div>
    <div class="row"><span class="lbl">Medical</span><b>No conditions · microchipped</b></div>
    <div class="row"><span class="lbl">Note</span><b>Will come if you crouch down. Loves cheese.</b></div>
  </div>
""", """
<script>
function notifyOwner(btn){
  btn.style.display='none';
  document.getElementById('statusBox').style.display='block';
  if(navigator.geolocation){ navigator.geolocation.getCurrentPosition(()=>{}, ()=>{}, {timeout:5000}); }
}
</script>
""")

# ---------- 3. Emergency ICE card: Dana Keller ----------
page("ice-dana.html", "Emergency — Dana Keller", RED, CYAN, AZURE, """
  <div class="card">
    <h1>Emergency information — Dana Keller</h1>
    <div class="sub">You scanned an emergency contact card. If Dana is unresponsive or needs help, the information below is shared deliberately by Dana for exactly this situation.</div>
    <div class="verified-pill">
      <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><path d="M20 6L9 17l-5-5"/></svg>
      Verified identity · shared by the owner, nothing more exposed
    </div>
    <a class="action a-urgent" href="tel:911">Call 911 first if life-threatening</a>
    <a class="action a-primary" href="tel:+15555550143">Call Marcus Keller — spouse</a>
    <a class="action a-secondary" href="sms:+15555550143&body=Emergency%20contact%20scan%20for%20Dana%20Keller.">Text Marcus — emergency scan</a>
  </div>
  <div class="card">
    <div class="row"><span class="lbl">Name</span><b>Dana Keller</b></div>
    <div class="row"><span class="lbl">Blood type</span><b>O+</b></div>
    <div class="row"><span class="lbl">Organ donor</span><b>Yes</b></div>
    <div class="medical-flag"><b>Allergies:</b> Penicillin — severe. Carries an epinephrine auto-injector in bag.<br><b>Conditions:</b> Asthma. No cardiac history.</div>
    <div class="row" style="margin-top:8px"><span class="lbl">Children</span><b>Emma (9) and Luke (13) — if with Dana and unattended, call Marcus immediately</b></div>
  </div>
  <div class="card">
    <div class="sub" style="margin-top:0; font-size:12px">This page exposes exactly what Dana chose to share for emergencies — nothing else. No account, no tracking, no data broker. That is the point of verified selective disclosure.</div>
  </div>
""")

# ---------- 4. Activity check-in with real geolocation ----------
page("checkin-trailhead.html", "Check in — Trailhead Cleanup", EMERALD, AZURE, CYAN, """
  <div class="card">
    <h1>Trailhead Cleanup — Santa Rosa Plateau</h1>
    <div class="sub">City-verified community service · Parks Volunteer Corps · service hours count for school credit</div>
    <div id="distLine">Locating you…</div>
    <div id="statusBox">
      <div class="pulse-ring"><div class="wave"></div><div class="wave"></div><div class="wave"></div><div class="core"></div></div>
      <div class="sub" style="margin-top:0"><b style="color:#fff">Checked in — presence verified.</b><br>+50 participation points · +50 ADY credits · service timer started. Remember to check out when you leave so hours count.</div>
    </div>
    <button class="action a-primary" id="ckbtn" onclick="doCheckIn(this)">Check in — verify my presence</button>
  </div>
  <div class="card">
    <div class="row"><span class="lbl">Window</span><b>Open now — closes 11:30am</b></div>
    <div class="row"><span class="lbl">Verified by</span><b>Authorized community leader · City of Temecula</b></div>
    <div class="row"><span class="lbl">How</span><b>QR scan + geolocation inside the geofence + organizer roster</b></div>
  </div>
""", """
<script>
// Santa Rosa Plateau visitor center approx
var SITE = {lat: 33.5380, lon: -117.2700};
function mi(lat1, lon1, lat2, lon2){
  var R = 3958.8, dLat = (lat2-lat1)*Math.PI/180, dLon = (lon2-lon1)*Math.PI/180;
  var a = Math.sin(dLat/2)*Math.sin(dLat/2) + Math.cos(lat1*Math.PI/180)*Math.cos(lat2*Math.PI/180)*Math.sin(dLon/2)*Math.sin(dLon/2);
  return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
}
if(navigator.geolocation){
  navigator.geolocation.getCurrentPosition(function(pos){
    var d = mi(pos.coords.latitude, pos.coords.longitude, SITE.lat, SITE.lon);
    var el = document.getElementById('distLine');
    el.innerHTML = d < 0.5
      ? '<b style="color:rgb(52,230,168)">You are inside the check-in geofence</b> (' + d.toFixed(2) + ' mi from trailhead)'
      : 'You are ' + d.toFixed(1) + ' mi from the trailhead — check-in works for demo purposes';
  }, function(){
    document.getElementById('distLine').textContent = 'Location unavailable — check-in works for demo purposes';
  }, {timeout: 6000});
} else {
  document.getElementById('distLine').textContent = 'Geolocation not supported — demo mode';
}
function doCheckIn(btn){
  btn.style.display='none';
  document.getElementById('statusBox').style.display='block';
  try { localStorage.setItem('ady_trailhead_checkin', new Date().toISOString()); } catch(e) {}
}
</script>
""")

# ---------- QR code PDF sheet ----------
def make_qr(url, size=300):
    qr = qrcode.QRCode(border=1, box_size=10)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    return img.resize((size, size), Image.NEAREST)

# letter at 200dpi: 1700x2200
W, Hh = 1700, 2200
sheet = Image.new("RGB", (W, Hh), "white")
d = ImageDraw.Draw(sheet)
try:
    font_big = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 64)
    font_mid = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 40)
    font_sm = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 32)
except Exception:
    font_big = font_mid = font_sm = ImageFont.load_default()

def center_text(y, text, font, fill=(10, 10, 10)):
    bb = d.textbbox((0, 0), text, font=font)
    d.text(((W - (bb[2] - bb[0])) / 2, y), text, font=font, fill=fill)

center_text(60, "ADY Concept — Live Scan Test Tags", font_big)
center_text(140, "Scan any code with a phone camera. Each opens a working page.", font_sm, (90, 90, 90))

tags = [
    ("Emma's Backpack", f"{BASE}/found-emma.html", "LOST & FOUND — kid item tag"),
    ("Max (dog collar)", f"{BASE}/found-max.html", "LOST & FOUND — pet tag"),
    ("Emergency Card", f"{BASE}/ice-dana.html", "ICE — wallet / medical card"),
    ("Trailhead Check-in", f"{BASE}/checkin-trailhead.html", "ACTIVITY — verified check-in poster"),
]
positions = [(90, 240), (890, 240), (90, 1150), (890, 1150)]
for (label, url, kind), (x, y) in zip(tags, positions):
    d.rounded_rectangle([x - 20, y - 20, x + 740, y + 920], radius=28, outline=(180, 180, 180), width=4)
    center_off = x + 110
    qr = make_qr(url, size=520)
    sheet.paste(qr, (center_off, y + 60))
    bb = d.textbbox((0, 0), label, font=font_mid)
    d.text((x + 360 - (bb[2] - bb[0]) / 2, y + 610), label, font=font_mid, fill=(0, 0, 0))
    bb = d.textbbox((0, 0), kind, font=font_sm)
    d.text((x + 360 - (bb[2] - bb[0]) / 2, y + 670), kind, font=font_sm, fill=(110, 110, 110))
    short = "ryanthestark.github.io/ady-trust-concept"
    bb = d.textbbox((0, 0), short, font=font_sm)
    d.text((x + 360 - (bb[2] - bb[0]) / 2, y + 740), short, font=font_sm, fill=(150, 150, 150))
    bb = d.textbbox((0, 0), "concept demo — illustrative data", font=font_sm)
    d.text((x + 360 - (bb[2] - bb[0]) / 2, y + 830), "concept demo — illustrative data", font=font_sm, fill=(190, 190, 190))

sheet.save("ady-qr-test-tags.pdf", "PDF", resolution=200.0)
print("wrote ady-qr-test-tags.pdf")
