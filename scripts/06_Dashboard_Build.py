"""
ARCHIVED: earlier dashboard design, not part of the current pipeline.

This is the project's *previous* dashboard build script (7 charts, led with the
k-means segmentation result) from before the v12 rescoping (see docs/CHANGELOG.md)
that moved segmentation and several other advanced-method results out of the core
deliverable. It's kept here to show that design history, not as a runnable build
step: it reads from results/h5_dashboard_bins.json, a file no script in this repo
produces, so it cannot run as-is (this was true even before the v12 rescoping).

The dashboard actually in use is dashboard/Dashboard_Demo.html (6 findings, no
segmentation chart), built by hand to match README.md / docs/README_Findings.md.
Do not run this file expecting it to reproduce that dashboard. Its text on social
environment vs. media (H2) is superseded, see docs/CHANGELOG.md v19.
"""
import json
with open("results/h1_h2_results.json") as f:
    r = json.load(f)
with open("results/v2_extension.json") as f:
    v2 = json.load(f)
with open("results/segmentation.json") as f:
    seg = json.load(f)
with open("results/h5_dashboard_bins.json") as f:
    h5bins = json.load(f)
import csv
sources = []
with open("results/q10_sources_gen_y.csv") as f:
    for row in csv.DictReader(f):
        sources.append(row)

TEAL = "#007A70"
ORANGE = "#D9531E"
BLUE = "#2E6F9E"
GRAY = "#8A9199"

def hbar(items, max_val, width=560, bar_h=26, gap=10, color=TEAL, label_w=170):
    svg = []
    y = 0
    for label, val, suffix in items:
        w = round((val / max_val) * (width - label_w - 70))
        svg.append(f'<text x="0" y="{y+bar_h*0.65}" font-size="13" fill="#1f2933">{label}</text>')
        svg.append(f'<rect x="{label_w}" y="{y+3}" width="{w}" height="{bar_h-8}" rx="3" fill="{color}"/>')
        svg.append(f'<text x="{label_w+w+8}" y="{y+bar_h*0.65}" font-size="12" fill="#52606d">{suffix}</text>')
        y += bar_h + gap
    return f'<svg viewBox="0 0 {width} {y}" width="100%" style="max-width:640px">{"".join(svg)}</svg>', y

# Chart 1: Gen Y vs Gen Z crypto-asset preference (H4)
h4 = v2["h4_crypto_asset_pref_ztest"]
c1_items = [
    ("Generation Y", h4["share_y"]*100, f"{h4['share_y']*100:.1f}%"),
    ("Generation Z", h4["share_z"]*100, f"{h4['share_z']*100:.1f}%"),
]
c1_svg, c1_h = hbar(c1_items, 50, color=TEAL, label_w=140)

# Chart 2: info sources (channel mix) - reuse v1 data, business labels
src_items = [(s["source"].replace("Socialni media","Social media").replace("Online platformy","Online platforms")
              .replace("Kolegove","Colleagues (word of mouth)").replace("Online zpravy","Online news")
              .replace("Klasicka media","Classical media (TV/radio/press)").replace("Diskusni fora","Discussion forums")
              .replace("Pratele a rodina","Friends & family").replace("Vysoka skola","University")
              .replace("Podcasty","Podcasts").replace("Chaty","Chats").replace("Blogy","Blogs"),
              float(s["pct_of_respondents"]), f"{s['pct_of_respondents']}%") for s in sources]
src_items.sort(key=lambda x: -x[1])
c2_svg, c2_h = hbar(src_items, max(x[1] for x in src_items), color=BLUE, label_w=190)

# Chart 3: investment asset preference
asset_table = v2["asset_preference"]["table"]
def eng_label(item):
    if " (" in item:
        return item.split(" (")[1].rstrip(")").capitalize()
    return item
c3_items = [(eng_label(a["item"]), a["pct"], f"{a['pct']}%") for a in asset_table]
c3_svg, c3_h = hbar(c3_items, max(x[1] for x in c3_items), color=ORANGE, label_w=130)

# Chart 4: perceived benefits, inverted so higher bar = more valued (scale is 1=high importance..4=low, so invert: 5-mean)
ben_table = v2["crypto_benefits"]["table"]
c4_items = [(b["item"].split(" (")[1].rstrip(")").capitalize(), round(5-b["mean"],2), f"{round(5-b['mean'],2)}") for b in ben_table]
c4_items.sort(key=lambda x: -x[1])
c4_svg, c4_h = hbar(c4_items, max(x[1] for x in c4_items), color=TEAL, label_w=200)

# Chart 5: perceived risks (objections), same inversion
risk_table = v2["crypto_risks"]["table"]
c5_items = [(b["item"].split(" (")[1].rstrip(")").capitalize(), round(5-b["mean"],2), f"{round(5-b['mean'],2)}") for b in risk_table]
c5_items.sort(key=lambda x: -x[1])
c5_svg, c5_h = hbar(c5_items, max(x[1] for x in c5_items), color=ORANGE, label_w=200)

# Chart 6 (NEW): Segmentation - cluster crypto-asset interest, sorted descending, renumbered by rank
seg_sorted = sorted(seg["clusters"], key=lambda c: -c["pct_crypto_asset"])
c6_items = [
    (f"Segment {rank+1} (exp={c['experience']}, income={c['income']}, {c['pct_gen_y']:.0f}% Gen Y)",
     c["pct_crypto_asset"], f"{c['pct_crypto_asset']:.0f}%  (n={c['n']})")
    for rank, c in enumerate(seg_sorted)
]
c6_svg, c6_h = hbar(c6_items, 80, color=BLUE, label_w=300, width=640)

# Chart 7 (NEW): H5 - experience tier vs belief that crypto "pays off"
c7_items = [(b["tier"], b["agreement_score"], f"{b['agreement_score']}/4  (n={b['n']})") for b in h5bins]
c7_svg, c7_h = hbar(c7_items, 4, color=TEAL, label_w=190)

html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Crypto Market Research: Dashboard</title>
<style>
  body {{ font-family: -apple-system, Segoe UI, Roboto, sans-serif; max-width: 900px; margin: 40px auto; color:#1f2933; padding:0 20px; }}
  h1 {{ font-size: 22px; margin-bottom:4px; }}
  h2 {{ font-size: 16px; margin-top:42px; border-bottom:1px solid #e4e7eb; padding-bottom:6px; }}
  .sub {{ color:#52606d; font-size:13px; margin-top:0; }}
  .rec {{ background:#f0f7f5; border-left:3px solid {TEAL}; padding:10px 14px; font-size:13px; margin-top:10px; }}
  .cards {{ display:flex; gap:16px; flex-wrap:wrap; margin:16px 0; }}
  .card {{ background:#f5f7fa; border-radius:8px; padding:14px 18px; flex:1; min-width:170px; }}
  .card .n {{ font-size:24px; font-weight:700; color:{TEAL}; }}
  .card .l {{ font-size:12px; color:#52606d; }}
</style></head>
<body>
<h1>Crypto Adoption: Who to Target, Where, and With What Message</h1>
<p class="sub">Consumer research for a crypto platform's go-to-market strategy, derived from a 1,360-person survey (Nov&ndash;Dec 2019) · n=498 for asset/risk/benefit/segmentation questions (dotaznik1 respondents only)</p>

<div class="cards">
  <div class="card"><div class="n">1,360</div><div class="l">survey respondents</div></div>
  <div class="card"><div class="n">71%</div><div class="l">crypto interest in the sharpest segment (vs 16% in the weakest)</div></div>
  <div class="card"><div class="n">33.7%</div><div class="l">would consider Bitcoin specifically</div></div>
  <div class="card"><div class="n">62%</div><div class="l">reached via social media</div></div>
</div>

<h2>1. The real target: an experience-and-income segment, not a generation</h2>
{c6_svg}
<div class="rec"><b>Recommendation:</b> k-means segmentation on risk appetite, experience and income (not age) finds a 167-person cluster (70% Gen Y, higher income and experience) at 71% crypto-asset interest, against 16&ndash;27% elsewhere. Raw risk appetite alone is a poor predictor: the highest-risk-seeking cluster has the <i>lowest</i> interest, because it's also the least experienced and lowest-income group. Target by experience + income signals, not age bracket, when the data is available; use generation as the fallback proxy. Cross-checked with a second clustering method and a 500-resample bootstrap stability check (both in the technical notes).</div>

<h2>2. Generation Y over Generation Z, as a usable proxy</h2>
{c1_svg}
<div class="rec"><b>Recommendation:</b> where you can't target by experience/income directly, 25&ndash;42-year-olds are still 1.6&times; as likely to be open to crypto as an asset as Gen Z (p=0.0002): a solid fallback acquisition filter.</div>

<h2>3. Experience compounds belief: design for both ends</h2>
{c7_svg}
<div class="rec"><b>Recommendation:</b> agreement that "crypto investment pays off" rises steadily with self-reported experience (r&sup2;=20.3% of variance explained, two independent correlation methods confirm it). This is an association, not proof experience <i>causes</i> the belief; it likely runs both ways. Either way: build onboarding content that builds experience for newcomers (the lowest-belief group), and retention/referral programs for the highest-experience users, who are already your strongest believers and best advocates.</div>

<h2>4. Channel mix: where Generation Y gets its information</h2>
{c2_svg}
<div class="rec"><b>Recommendation:</b> social media and online platforms reach the widest audience, but word-of-mouth (colleagues, friends, discussion communities) statistically outweighs classical and online media as an influence on opinion (&chi;&sup2;=7.75, p=0.003): referral programs and community-building deserve real budget, not just paid media, though the gap is modest (53% vs 47%), so don't abandon paid channels for it.</div>

<h2>5. Competitive set: what Generation Y is already considering</h2>
{c3_svg}
<div class="rec"><b>Recommendation:</b> Bitcoin (33.7%) already sits close to stocks (42.6%) in respondents' consideration set, ahead of gold and bonds: position crypto as a mainstream portfolio option, not a speculative curiosity.</div>

<h2>6. Messaging: lead with these benefits</h2>
{c4_svg}
<p class="sub">Relative importance (higher = more valued), shown as 5&minus;mean agreement on the original 1&ndash;5 scale; see docs/README_Findings.md &sect;3 for the raw scores; anonymity and inflation protection outrank speed and price growth.</p>

<h2>7. Objection handling: address these concerns first</h2>
{c5_svg}
<p class="sub">Relative concern (higher = bigger objection), shown as 5&minus;mean agreement on the original 1&ndash;5 scale; see docs/README_Findings.md &sect;3 for the raw scores; exchange-rate volatility and regulatory risk outweigh hacking fears.</p>

<p class="sub" style="margin-top:40px;">Source: README.md and docs/README_Findings.md document the full hypothesis tests, effect sizes and methodology behind each chart.</p>
</body></html>
"""
with open("dashboard_v3.html", "w") as f:
    f.write(html)
print("written", len(html), "bytes")
