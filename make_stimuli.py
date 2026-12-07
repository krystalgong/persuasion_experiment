"""Build the participant-facing stimuli from arguments.csv.

For every row (one argument per topic x condition) this script
  1. fills `argument_id` = TOPIC-condition (e.g. PHONE-pro-logos),
  2. renders the `updated arguments` text as a social-media post card -> post_urls/<argument_id>.png
     (fictional platform "Relay", a random fictional author, no like/repost/view counts),
  3. scores the text with the Persuasion Index and draws a bar chart comparing each dimension with a typical argument
     -> PI_urls/<argument_id>.png (x-axis fitted to each chart, symmetric around 0),
  4. writes `argument_url` and `PI_url` (GitHub URLs of those files) back into arguments.csv.

Run from the project root:  python make_stimuli.py   (add --charts-only to redraw just the PI charts)
Needs: pandas, matplotlib, pillow, persuasion-index (+ PI_helper resources), Google Chrome (headless, for the post cards).
Authors, times and avatar colours are drawn with a fixed seed, so reruns give the same posts.
"""
from pathlib import Path
import html, os, random, subprocess, sys, tempfile

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import matplotlib.patches as mpatches
plt.rcParams['hatch.linewidth'] = .9
from PIL import Image

ROOT = Path(__file__).resolve().parent
CSV = ROOT / 'arguments.csv'
TEXT_COL = 'updated arguments'
POST_DIR, PI_DIR = ROOT / 'post_urls', ROOT / 'PI_urls'
URL_BASE = 'https://raw.githubusercontent.com/krystalgong/persuasion_experiment/main'   # raw file URLs (direct image links)
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
SEED = 20261207

# ---------------------------------------------------------------- authors (fictional)
NAMES = ['Maya Thompson', 'Daniel Okafor', 'Priya Raman', 'Lucas Moreno', 'Hannah Kim', 'Marcus Bell', 'Sofia Alvarez',
         'Ethan Brooks', 'Aisha Rahman', 'Owen Fitzgerald', 'Grace Liu', 'Jordan Hayes', 'Nadia Petrova', 'Caleb Turner',
         'Leah Goldberg', 'Andre Washington', 'Mei Tanaka', 'Ryan Callahan', 'Fatima Haddad', 'Noah Lindqvist',
         'Chloe Martin', 'Victor Nguyen', 'Zoe Adeyemi', 'Samuel Ortiz', 'Ellie Chambers', 'Kofi Mensah', 'Isabel Duarte',
         'Tyler Jensen', 'Amara Osei', 'Ben Whitaker', 'Rosa Delgado', 'Jamal Carter', 'Lena Fischer', 'Arjun Mehta']
AVATAR_COLORS = ['#F6D5C8', '#D8E7F5', '#DCEFD9', '#EFE0F7', '#FCEBC2', '#D7F0EE', '#F5D9E4', '#E4E4F6']

def make_authors(n, rng):
    names = rng.sample(NAMES, n)
    out = []
    for name in names:
        first, last = name.lower().split()[0], name.lower().split()[-1]
        style = rng.choice(['{f}{l}{d}', '{f}.{l}', '{f}_{l}{d}', '{fi}{l}{d}', '{f}{li}{d}'])
        handle = style.format(f=first, l=last, fi=first[0], li=last[0], d=rng.randint(7, 99))
        out.append({'name': name, 'handle': handle, 'initials': ''.join(p[0] for p in name.split()).upper(),
                    'color': rng.choice(AVATAR_COLORS)})
    return out

def make_time(rng):
    day = rng.randint(1, 6); minute = rng.randint(8 * 60, 22 * 60)
    h, m = divmod(minute, 60)
    return f'{(h - 1) % 12 + 1}:{m:02d} {"AM" if h < 12 else "PM"} · Dec {day}, 2026'

# ---------------------------------------------------------------- post card (HTML -> PNG with headless Chrome)
ICON = {
    'back': '<path d="M19 12H5M11 6l-6 6 6 6"/>',
    'reply': '<path d="M21 11.5a8.4 8.4 0 0 1-9 8.4 8.6 8.6 0 0 1-3.8-.9L3 21l1.9-5.1A8.4 8.4 0 1 1 21 11.5z"/>',
    'repost': '<path d="M17 2l4 4-4 4"/><path d="M3 11V9a3 3 0 0 1 3-3h15"/><path d="M7 22l-4-4 4-4"/><path d="M21 13v2a3 3 0 0 1-3 3H3"/>',
    'like': '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21l7.8-7.5 1-1.1a5.5 5.5 0 0 0 0-7.8z"/>',
    'save': '<path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/>',
    'share': '<path d="M4 12v7a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-7"/><path d="M16 6l-4-4-4 4"/><path d="M12 2v13"/>',
}
svg = lambda name, color, size=22, sw=2: (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
                                          f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</svg>')
PURPLE, INK, GREY, RULE = '#5B3FD6', '#1D1A2E', '#6F6B80', '#E7E5EF'

def post_html(text, a, when):
    actions = ''.join(f'<div class="act">{svg(k, PURPLE if k == "like" else GREY)}</div>' for k in ['reply', 'repost', 'like', 'save', 'share'])
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:740px;background:#fff;font-family:-apple-system,"SF Pro Text","Helvetica Neue",Arial,sans-serif;color:{INK};-webkit-font-smoothing:antialiased}}
.top{{display:flex;align-items:center;justify-content:space-between;padding:20px 38px 18px;border-bottom:1px solid {RULE}}}
.top .l{{display:flex;align-items:center;gap:22px;font-size:22px;font-weight:700}}
.brand{{display:flex;align-items:center;gap:10px;color:{PURPLE};font-size:21px;font-weight:700;letter-spacing:-.2px}}
.wrap{{padding:24px 38px 8px}}
.author{{display:flex;align-items:center;justify-content:space-between}}
.who{{display:flex;align-items:center;gap:17px}}
.av{{width:63px;height:63px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:23px;font-weight:600;color:#3a3550;background:{a["color"]}}}
.name{{font-size:23px;font-weight:700;letter-spacing:-.3px;line-height:1.2}}
.handle{{font-size:18.5px;color:{GREY};margin-top:2px}}
.follow{{background:#EEE9FD;color:{PURPLE};font-weight:600;font-size:17.5px;padding:10px 25px;border-radius:9px}}
.text{{font-size:21px;line-height:1.5;margin-top:22px;letter-spacing:-.1px}}
.time{{font-size:17.5px;color:{GREY};margin-top:24px;padding-bottom:22px;border-bottom:1px solid {RULE}}}
.acts{{display:flex;justify-content:space-around;padding:18px 0 22px}}
</style></head><body>
<div class="top"><div class="l">{svg("back", PURPLE, 24)}<span>Post</span></div>
<div class="brand"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="{PURPLE}" stroke-width="2.6" stroke-linecap="round"><path d="M3 10L21 3"/><path d="M3 21L21 14"/></svg>Relay</div></div>
<div class="wrap">
<div class="author"><div class="who"><div class="av">{html.escape(a["initials"])}</div>
<div><div class="name">{html.escape(a["name"])}</div><div class="handle">@{html.escape(a["handle"])}</div></div></div>
<div class="follow">Follow</div></div>
<div class="text">{html.escape(text)}</div>
<div class="time">{html.escape(when)}</div>
<div class="acts">{actions}</div>
</div></body></html>'''

def render_post(page, out_png):
    with tempfile.TemporaryDirectory() as td:
        src, shot = Path(td) / 'post.html', Path(td) / 'shot.png'
        src.write_text(page, encoding='utf-8')
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2',
                        '--window-size=740,1600', f'--screenshot={shot}', src.as_uri()], check=True, capture_output=True, timeout=120)
        im = Image.open(shot).convert('RGB')
    arr = np.asarray(im); rows = np.where((arr < 250).any(axis=(1, 2)))[0]
    im.crop((0, 0, im.width, min(im.height, rows.max() + 1 + 8))).save(out_png, optimize=True)

# ---------------------------------------------------------------- PI chart
PI_GROUPS = {'logos': ['Evidence', 'Specificity', 'Logic/Cohesion', 'Argumentation', 'Opponent’s View'],
             'ethos': ['Authority/Credibility', 'Politeness', 'Commitment', 'Style'],
             'pathos': ['Sentiment', 'Impact', 'Engagement', 'Reciprocity', 'Scarcity/Urgency', 'Propaganda']}
GROUP_LABEL = {'logos': 'Logos (reasoning)', 'ethos': 'Ethos (credibility)', 'pathos': 'Pathos (emotion)'}
# Colour-blind-safe (Okabe-Ito blue and orange + a dark red; no red/green pair), and each group also has its own fill pattern
# so the groups stay distinct without colour: pathos solid, logos dots, ethos diagonal lines.
GROUP_COLORS = {'logos': '#0072B2', 'ethos': '#E69F00', 'pathos': '#B2182B'}
GROUP_HATCH = {'logos': '...', 'ethos': '////', 'pathos': None}

def bar_style(g):
    c = GROUP_COLORS[g]
    if GROUP_HATCH[g] is None: return dict(facecolor=c, edgecolor=c, hatch=None, linewidth=.8)
    tint = mcolors.to_hex([1 - .22 * (1 - x) for x in mcolors.to_rgb(c)])          # light tint behind the pattern
    return dict(facecolor=tint, edgecolor=c, hatch=GROUP_HATCH[g], linewidth=.8)
# Reference "typical argument": median of each dimension in the UKPConvArg1 argument corpus, as used by the PI web demo
# (https://pi.umiacs.umd.edu/), on the 0-100 scale. The chart itself only says "a typical argument".
TYPICAL = {'Evidence': 25, 'Specificity': 30, 'Logic/Cohesion': 77, 'Argumentation': 50, 'Opponent’s View': 1,
           'Authority/Credibility': 12, 'Politeness': 35, 'Commitment': 4, 'Style': 56,
           'Sentiment': 40, 'Impact': 8, 'Engagement': 35, 'Reciprocity': 2, 'Scarcity/Urgency': 16, 'Propaganda': 10}
DIMS = [d for g in PI_GROUPS.values() for d in g]
DIM_GROUP = {d: g for g, ds in PI_GROUPS.items() for d in ds}

def pi_scores(texts):
    helper = ROOT / 'PI_helper'
    for env, path in {'PI_CONCRETENESS_FILE': helper / 'Brysbaert_concretness_dataset.xlsx',
                      'PI_MWE_CONCRETENESS_FILE': helper / 'MultiwordExpression_Concreteness_Ratings.csv',
                      'PI_LIWC_FILE': helper / 'en_liwc.txt',
                      'PI_NRC_VAD_FILE': helper / 'NRC-VAD-Lexicon-v2.1' / 'Unigrams' / 'unigrams-NRC-VAD-Lexicon-v2.1.txt'}.items():
        if path.is_file(): os.environ[env] = str(path)
        else: print(f'PI resource missing, PI falls back: {path.name}')
    from persuasion_index import score_batch
    _, dims = score_batch(pd.DataFrame({'text': list(texts)}), text_col='text', lexicon='expanded')
    dims.columns = dims.columns.str.removesuffix('.mean')
    return 100 * dims[DIMS]

def axis_limit(diff):
    # each chart gets its own symmetric x-range (zero stays centred), fitted to its largest bar with room for the labels
    return max(30, 10 * np.ceil(np.abs(diff.to_numpy()).max() * 1.2 / 10))

def pi_chart(diff, out_png):
    lim = axis_limit(diff)
    fig, ax = plt.subplots(figsize=(6.4, 5.4))
    y = np.arange(len(DIMS))[::-1]
    for yi, d in zip(y, DIMS):
        v = diff[d]
        ax.barh(yi, v, height=.66, zorder=3, **bar_style(DIM_GROUP[d]))
        lab = '0' if round(v) == 0 else f'{v:+.0f}'
        ax.text(v + (.012 * 2 * lim if v >= 0 else -.012 * 2 * lim), yi, lab, va='center',
                ha='left' if v >= 0 else 'right', fontsize=8, color='#333333', zorder=4)
    for b in [len(PI_GROUPS['logos']), len(PI_GROUPS['logos']) + len(PI_GROUPS['ethos'])]:   # thin rules between groups
        ax.axhline(len(DIMS) - b - .5, color='#e3e3e3', lw=.8, zorder=1)
    ax.axvline(0, color='#222222', lw=1, zorder=4)
    ax.set_yticks(y, DIMS, fontsize=9, color='#222222')
    ax.set_xlim(-lim, lim); ax.set_ylim(-.7, len(DIMS) - .3)
    ax.tick_params(axis='x', labelsize=8, colors='#555555'); ax.tick_params(axis='y', length=0)
    ax.grid(axis='x', color='#eeeeee', lw=.8, zorder=0)
    for s in ['top', 'right', 'left']: ax.spines[s].set_visible(False)
    ax.spines['bottom'].set_color('#bbbbbb')
    ax.set_title('How this argument compares with a typical argument', fontsize=11, color='#222222', loc='left', pad=10)
    ax.set_xlabel('← less than a typical argument          more than a typical argument →\n(difference in points on a 0–100 scale)',
                  fontsize=8.5, color='#444444')
    handles = [mpatches.Patch(label=GROUP_LABEL[g], **bar_style(g)) for g in PI_GROUPS]
    ax.legend(handles=handles, loc='upper center', bbox_to_anchor=(.42, -.16), ncol=3, fontsize=8, frameon=False, handlelength=2.2, handleheight=1.2)
    fig.tight_layout(); fig.savefig(out_png, dpi=200, bbox_inches='tight', facecolor='white'); plt.close(fig)

# ---------------------------------------------------------------- main
def main(charts_only=False):
    df = pd.read_csv(CSV, dtype=str, keep_default_na=False, encoding='utf-8-sig')
    assert TEXT_COL in df and df[TEXT_COL].str.strip().all(), f'every row needs text in "{TEXT_COL}"'
    df['argument_id'] = [aid.strip() or f'{t}-{c}' for aid, t, c in zip(df.argument_id, df.topic_id, df.condition)]
    assert df.argument_id.is_unique, 'argument_id must be unique'
    POST_DIR.mkdir(exist_ok=True); PI_DIR.mkdir(exist_ok=True)

    if charts_only:                                      # redraw PI_urls/ only; post cards and the CSV are left untouched
        scores = pi_scores(df[TEXT_COL].str.strip()); diff = scores - pd.Series(TYPICAL)[DIMS]
        for i, r in df.iterrows(): pi_chart(diff.iloc[i], PI_DIR / f'{r.argument_id}.png')
        print(f'wrote {len(df)} PI charts to {PI_DIR.name}/ (x-range fitted per chart); CSV not changed'); return

    rng = random.Random(SEED)
    authors = make_authors(len(df), rng)
    for (i, r), a in zip(df.iterrows(), authors):
        render_post(post_html(r[TEXT_COL].strip(), a, make_time(rng)), POST_DIR / f'{r.argument_id}.png')
        df.at[i, 'argument_url'] = f'{URL_BASE}/post_urls/{r.argument_id}.png'
    print(f'wrote {len(df)} post cards to {POST_DIR.name}/')

    scores = pi_scores(df[TEXT_COL].str.strip())
    diff = scores - pd.Series(TYPICAL)[DIMS]
    for i, r in df.iterrows():
        pi_chart(diff.iloc[i], PI_DIR / f'{r.argument_id}.png')
        df.at[i, 'PI_url'] = f'{URL_BASE}/PI_urls/{r.argument_id}.png'
    print(f'wrote {len(df)} PI charts to {PI_DIR.name}/ (x-range fitted per chart)')

    df.to_csv(CSV, index=False, encoding='utf-8')
    print('updated', CSV.name)

if __name__ == '__main__':
    main(charts_only='--charts-only' in sys.argv)
