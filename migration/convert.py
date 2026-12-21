"""One-time conversion: courses/*.Rmd -> Hugo content/*.md"""
import re, sys, glob, os, unicodedata
SRC, OUT = sys.argv[1:3]
S = r"""['"]([^'"]+)['"]"""
odd = []

def pandoc_id(text, seen):
    t = re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', text)
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r'(\*\*|\*|`|\^)', '', t).lower()
    t = re.sub(r'[^\w\s.-]', '', t)
    t = re.sub(r'\s+', '-', t.strip())
    t = re.sub(r'^[^a-z]+', '', t) or 'section'
    n = seen.get(t, 0); seen[t] = n + 1
    return t if n == 0 else f'{t}-{n}'

def chunk(head, body, f):
    """Hugo source for one R Markdown chunk."""
    b = '\n'.join(body).strip()
    m = re.search(r"child\s*=\s*" + S, head)
    if m:
        d, rest = m[1].split('/', 1)
        course = d[:-len('-output')].replace('-', '_').replace('pyqgis_masterclass', 'pyqgis')
        return ['{{% notebook "' + course + '/' + rest[:-3] + '.ipynb" %}}']
    m = re.search(r"readLines\(" + S + r"\)(?:\[-\(1:(\d+)\)\])?", head + b)
    if m:
        lang = {'r': 'text', 'py': 'python'}.get(head.split()[0].rstrip(','), head.split()[0].rstrip(','))
        p = m[1].removeprefix('code/')
        if m[2]: return [f'{{{{< code-file file="{p}" lang="{lang}" from={int(m[2])+1} >}}}}']
        return [f'{{{{< code-file "{p}" {lang} >}}}}']
    m = re.search(r"embed_url\(" + S, b)
    if m: return [f'{{{{< video "{m[1]}" >}}}}']
    if 'include_graphics' in b:
        src = re.search(r"include_graphics\(\s*" + S, b)[1]
        cap = re.search(r"""fig\.cap\s*=\s*(['"])(.*?)\1""", head)
        w = re.search(r"out\.width\s*=\s*['\"]([^'\"]+)", head)
        out = ['![](%s%s)' % (src.replace(' ', '%20'), ' "%s"' % cap[2] if cap else '')]
        w = (w[1] if w else '100%').replace('pt', 'px')
        if w != '75%': out.append('{width="%s"}' % w)
        return out
    if 'library(' in b or not b: return []
    if head.startswith('r'): odd.append((f, head, b)); return []
    lang = re.match(r'\w+', head)[0]
    lang = {'eval': 'text', 'py': 'python'}.get(lang, lang)
    return ['```' + lang] + b.split('\n') + ['```']

THUMB = r'\[!\[[^\]]*\]\(https://img\.youtube\.com/[^)]*\)\]\((https://www\.youtube\.com/[^)]*)\)'
FIG = r'\{\{< figure src="[^"]*" alt="[^"]*" width="\d+" link="(https://(?:www\.youtube|vimeo)\.com/[^"]*)" >\}\}'

def videos(t):
    """A linked thumbnail becomes a player. The text link under it goes too when it
    only says "Watch the Video"; "Start Module 1 Videos" stays, as it opens the playlist."""
    return re.sub(r'^(?:%s|%s)[ \t]*$(?:\n\s*(?:- )?\[Watch (?:the )?Video[^\]]*\]\([^)]*\)[ \t]*$)?' % (THUMB, FIG),
                  lambda m: '{{< video "%s" >}}' % (m[1] or m[2]), t, flags=re.M)

# Course videos for pages whose introduction showed only the slides.
INTRO_VIDEO = {
    'agentic-coding-geospatial': 'https://www.youtube.com/watch?v=tfSCoHd8g2g',
    'python-remote-sensing': 'https://www.youtube.com/watch?v=o9jPS2Z_q3U',
}
# Titles of the introduction decks, as on Google Slides, for pages with no list of presentations.
COURSE, WORKSHOP = 'Introduction and Course Overview', 'Introduction and Workshop Overview'
DECK = {
    'gdal-tools': COURSE, 'gee-water-resources-management': COURSE,
    'pyqgis-masterclass': COURSE, 'python-dataviz': COURSE, 'spatial-data-viz': COURSE,
    'gee-advanced': 'Reducers', 'gee-charts': WORKSHOP, 'gee-dynamic-world': WORKSHOP,
    'gee-dw-monitoring': 'Monitoring Landcover Changes with Dynamic World',
    'gee-introduction': 'Introduction to Google Earth Engine',
    'gee-satellite-embedding': 'Satellite Embedding Deep Dive',
    'qgis-actions': 'QGIS Automation using Actions',
    'qgis-cloud-native-geospatial': 'Cloud Native Geospatial Workflows with QGIS',
    'qgis-expressions': 'QGIS Expressions Masterclass',
    'qgis-gee-workshop': 'From Cloud to Desktop: Working with Earth Engine Data in QGIS',
    'qgis-plugin-workshop': 'Building Your First QGIS Plugin',
}

# Titles of the other presentations on those pages, as on Google Slides.
MODULE_DECK = {
    '1WMl2nkUS4fl2qJjPsi5s2X_ST1BXuEFiVQhg0BRf1EI': 'Raster Compression',
    '1Wbx3ru3lQM5h_vw53OpPx5192IX3cwwXkyszfT2ZeO8': 'Cloud-Optimized GeoTIFFs (COGs)',
    '1_MRRAlTLsfaiTmVTvpFP0nKv7Kbm75X82teMztZjwHY': 'Raster Algebra',
    '1Gav3_0P1BsOrdrYk-Hi2D4gbLHt1cJakAlARqjsGYzg': 'Pan Sharpening',
    '1vVNZQn0WVYIMSIeIhBi6GlfAEVK7tsyt8i5NJ7eogKo': 'Introduction to Supervised Classification',
    '12vXc6uxZTK9vK-zvUkdbIlwzXwLU0RbQeoyoVZptNZo': 'Map/Reduce',
    '1K91rkDQtmV6pWsdqxlPTIVl7z-9nekPBdyUj6Z1xlXY': 'Introduction to Earth Engine Apps',
    '15EIaoRWc-obUrl2kqzlw_mYIaSAzYn7aOOE9SyU6XKc': 'Surface Water Mapping',
    '1F_yRyBkItQdpbm-TXOTc4CkMXxynulfKY2p1TG0xS-g': 'Map/Reduce',
    '1G-v9Nz90DGGQ2OfTPxwD5j-HspPcIYUu9UB-nkNnGn4': 'Precipitation Time Series Analysis',
    '16jsxRrYG9RddvlUfa6Myt3_mc-ye4GgDcvYK6n7IgkU': 'Introduction to Machine Learning Methods',
    '1w1bTP49jI4LbHYTtQzEg4yytGGbCx_l5bhTisITXxKY': 'Flood Mapping',
    '1xdq172hcxkcjlHNexxankLRx6q60Py6VepNB3M9nepM': 'Drought Mapping and Monitoring',
    '1B4NiKObQpmL29yLk7CHR5lVu706TVNkWjqOtngP1wl8': 'Introduction to Earth Engine Apps',
    '1b4i1nEDR_uKJVu0IIqjoqrxeFD2a-tnj88JRXQW0JiA': 'Classes and Objects',
    '1eK75jjfKx1IznIPrfcEljokLLQwkbNJ2DoStXDkF_f4': 'GUI Programming Basics',
    '1wegCN-_aQ6G4-VyyN-lO4o0n7Kj9kU-xT2jSz1wL5Ec': 'QGIS Plugins',
    '1RraIdhQ0wv0ex66p_JGri7QzSYyLNU0elcxfxSGDS1Y': 'Writing QGIS Processing Scripts',
    '1wuGXVRBfZ2RxiiKY8zVs85JDKSgs0_NeZDS795hroCw': 'QGIS Actions',
    '1KjHC137pQQkl8Fs9Pj6T7wzBn-Mrj04vfRJ8bp-wLzE': 'Matplotlib Basics',
    '1k6mVu-u2Fq5OuAB8WJWngRh2GcTAst1SfripWrHo0J0': 'XArray Basics',
    '1aHJPScvjx4ioGkBUSBm2od8FoxKwARdgBJiJ2TSfySs': 'Streamlit Basics',
    '1tYNHx767FaoineBAYaBmRbOVVmv6RpRLGsgCyJK9w3Y': 'A Practical Introduction to GIS',
}

def intro(t, page):
    """The Introduction as `intro-media`: its text with the video beside it. The
    slides leave the introduction for the "Get the Presentations" section."""
    s = re.search(r'^# Introduction[ \t]*\n(.*?)(?=^#|^-{3,}$)', t, re.M | re.S)
    if not s: return t
    body = s[1]
    deck = re.search(r'https://docs\.google\.com/presentation/d/[^)"]+', body)
    body = re.sub(r'^[^\n]*https://docs\.google\.com/presentation[^\n]*\n', '', body, flags=re.M)
    m = re.search(r'^\{\{< video "([^"]+)" >\}\}$', body, re.M)
    video = m[1] if m else INTRO_VIDEO.get(page)
    if video:
        text, after = (body[:m.start()], body[m.end():]) if m else (body, '')
        text = re.sub(r'\n{3,}', '\n\n', text.strip())
        body = f'{{{{< intro-media video="{video}" >}}}}\n{text}\n{{{{< /intro-media >}}}}\n\n{after.strip()}'
    body = '\n' + re.sub(r'\n{3,}', '\n\n', body.strip()) + '\n\n'
    t = t[:s.start(1)] + body + t[s.end(1):]
    # The only presentation on this page is in its first module.
    if page == 'gee-advanced':
        return presentations(t, page, re.search(r'https://docs\.google\.com/presentation/[^)" ]*', t)[0])
    # This page already lists all its presentations, so the list only needs its heading.
    if page == 'end-to-end-gee':
        return t.replace('There are several slide decks', '# Get the Presentations\n\nThere are several slide decks', 1)
    return presentations(t, page, deck[0]) if deck and page in DECK else t

def presentations(t, page, url):
    """Add a "Get the Presentations" section: before the videos, or after the data package."""
    kind = 'workshop' if 'workshop' in (t.split('\n')[1] + page).lower() else 'course'
    m = re.search(r'^(#+) Get the [^\n]*Video', t, re.M)
    if m: level, at = m[1], m.start()
    else:
        m = re.search(r'^(#+) Get the (?:Data Package|Workshop Materials|Course Materials)', t, re.M)
        level = m[1]
        at = m.end() + re.search(r'^#{1,%d} ' % len(level), t[m.end():], re.M).start()
    decks = {url: DECK[page]}
    for u, d in re.findall(r'(https://docs\.google\.com/presentation/d/([\w-]+)[^)" ]*)', t):
        if u not in decks: decks[u] = MODULE_DECK[d]
    text = 'presentations used in this %s are' if len(decks) > 1 else 'presentation used in this %s is'
    items = '\n'.join(f'- {title}: [Google Slides]({u})' for u, title in decks.items())
    return t[:at] + f"""{level} Get the Presentations

The {text % kind} available as Google Slides.

{items}

""" + t[at:]

# Sections that open with a screenshot or a badge, and are not the start of a module.
NOT_MODULE = r'License|Get the |Configuration|Introduction\s*$|Installation|Software|Setting up|Notebooks'
LINK_LINE = r'(?:- )?\[.*\]\([^)]*\)'
# Links to the slides, which "Get the Presentations" lists. The thumbnail still opens them.
SLIDES = r'(?:- )?\[(?:Google Slides|PDF|(?:View|Access) the Presentation)[^\]]*\]\([^)]*\)\s*'

# A module with both a slide thumbnail and a video: keep the video and the link to the slides.
BOTH = r'\{\{< figure [^\n]*>\}\}\s*(\[View the Presentation[^\n]*)\s*This module is also available as video\.\s*(\{\{< video [^\n]*)'

def module_intros(t):
    """The opening of a module as `intro-media`: its text and links, with the video or
    image beside them. Top-level sections, and subsections that open with slides or with text and a video."""
    t = re.sub(BOTH, r'\2\n\n\1', t)
    lines = t.split('\n'); out = []; i = 0; fence = None
    while i < len(lines):
        l = lines[i]; out.append(l); i += 1
        f = re.match(r'\s*(```+|~~~+)', l)
        if fence:
            if re.match(r'\s*' + fence + r'\s*$', l): fence = None
            continue
        if f and not re.search(r'```.*```', l): fence = f[1]; continue
        h = re.match(r'(#{1,2}) (.*)|-{4}$', l)
        if not h or re.match(NOT_MODULE, h[2] or ''): continue
        level = len(h[1] or '#')
        j = i; text = []; links = []; media = None
        while j < len(lines):
            x = lines[j].strip()
            if not x or x.startswith('<!--'): j += 1; continue
            m = (re.fullmatch(r'\{\{< (video) "([^"]+)" >\}\}', x)
                 or re.fullmatch(r'\{\{< (figure) (.*) >\}\}', x)
                 or re.fullmatch(r'!\[\]\((?P<src>[^) ]+)(?: "(?P<cap>[^"]*)")?\)', x))
            if m and not media:
                media = m; j += 1
                if re.match(r'\{width=', lines[j]): j += 1
            elif media and re.fullmatch(LINK_LINE + r'(?: ' + LINK_LINE + ')*', x): links.append(x); j += 1
            elif media and (text or links or x.endswith(':') or x.startswith('[')): break
            elif re.match(r'[-*] ', x) and not media:
                if text and re.match(r'[-*] ', text[-1]): text[-1] += '\n' + lines[j]
                else: text.append(lines[j])
                j += 1
            elif re.match(r'[A-Z\[`*]\S|A ', x) and not m: text.append(x); j += 1
            else: break
        if not media or not (text or links): continue
        video = media.re.groups == 2 and media[1] == 'video'
        slides = 'presentation' in media[0]
        if h[2] and h[2].startswith('Assignment') and not video: continue
        if level == 2 and not (video and text or slides): continue
        if video: arg = f'video="{media[2]}"'
        elif media.re.groups == 2 and media[1] == 'figure':
            a = dict(re.findall(r'(\w+)="([^"]*)"', media[2]))
            arg = f'image="{a["src"]}"' + ''.join(f' {k}="{a[k]}"' for k in ('alt', 'link') if k in a)
            if 'caption' in a: links.insert(0, a['caption'])
        else: arg = f'image="/{media["src"]}"' + (f' caption="{media["cap"]}"' if media['cap'] else '')
        links = [x for x in (re.sub(SLIDES, '', x) for x in links) if x]
        out += ['', '{{< intro-media ' + arg + ' >}}', '\n\n'.join(text + links), '{{< /intro-media >}}', '']
        i = j
    return '\n'.join(out)

def colab(t):
    """"Open in Colab" badges become the `notebook-links` buttons."""
    badge = r'!\[Open In Colab\]\(https://colab\.research\.google\.com/assets/colab-badge\.svg\)'
    link = r'\[' + badge + r'\]\(https?://colab\.research\.google\.com/github/(\S+\.ipynb)\)'
    t = re.sub(r'^' + link + r'[ \t]*$', r'{{< notebook-links "\1" >}}', t, flags=re.M)
    t = re.sub(r'^([^\d\s].*?click the button below.*?)[ \t]*' + link + r'[ \t]*$', r'\1\n\n{{< notebook-links "\2" >}}', t, flags=re.M)
    t = re.sub(link, r'{{< notebook-links "\1" "inline" >}}', t)
    return re.sub(badge, '**Open in Colab**', t)

def logo(t):
    """The logo that opened a course page goes beside the text of its License section."""
    img = r'!\[\]\(images/spatial_thoughts_logo\.png\)\n(?:\{[^}]*\}\n)?'
    new, n = re.subn(r'(?:^\*{3,}[ \t]*\n\s*)?^' + img + r'(?:\s*^\*{3,}[ \t]*$)?', '', t, count=1, flags=re.M)
    if not n: return t
    s = re.search(r'^# License[^\n]*\n(.*?)(?=^# |\Z)', new, re.M | re.S)
    text = re.sub(r'\s*\*{3,}\s*$', '', s[1].strip())
    return (new[:s.start(1)] + '\n{{< intro-media image="/images/spatial_thoughts_logo.png" alt="Spatial Thoughts" width="250" >}}\n'
            + text + '\n{{< /intro-media >}}\n\n' + new[s.end():])

def convert(path):
    f = os.path.basename(path); t = open(path).read()
    fm, t = re.match(r'---\n(.*?)\n---\n(.*)', t, re.S).groups()
    get = lambda k: (re.search(rf'''^{k}:\s*['"]?(.*?)['"]?\s*$''', fm, re.M) or [0, ''])[1]
    out = ['---', f'title: "{get("title")}"']
    d = re.search(r'^\s+toc_depth: ([12])', fm, re.M)
    if d: out.append(f'tocDepth: {d[1]}')
    if get('subtitle'): out.append(f'description: "{get("subtitle")}"')
    if re.search(r'^\s+after_body: comment.html', fm, re.M): out.append('comments: true')
    out += ['---', '']
    lines = t.split('\n'); i = 0
    while i < len(lines):
        l = lines[i]
        m = re.match(r'^(\s*)(```+)\s*\{(.*)\}\s*$', l)
        if m:
            ind = m[1]; body = []; i += 1
            while not re.match(r'^\s*```+\s*$', lines[i]): body.append(lines[i][len(ind):] if lines[i].startswith(ind) else lines[i].lstrip() if not lines[i].strip() else lines[i]); i += 1
            new = chunk(m[3], body, f)
            if new:
                if out[-1].strip(): out.append('')
                out += [ind + x if x else x for x in new]
                if i + 1 < len(lines) and lines[i+1].strip(): out.append('')
            i += 1; continue
        m = re.match(r'^(\s*)(```+|~~~+)', l)
        if m and not re.search(r'```.*```', l):
            out.append(l); i += 1
            while i < len(lines) and not re.match(r'^\s*' + re.escape(m[2]) + r'\s*$', lines[i]): out.append(lines[i]); i += 1
            if i < len(lines): out.append(lines[i])
            i += 1; continue
        if l.strip() == r'\newpage': i += 1; continue
        l = re.sub(r'\{\s*target\s*=\s*["\'“]?_blank["\'”]?\s*\}', '', l)
        l = re.sub(r'^\*\[Back to Top\]\(#\).*$', '', l)
        # an animation: still image, with a link to the GIF as its caption
        m = re.match(r'^(\s*)!\[(\[.*?\]\(.*?\))\]\((.*?)\)\s*$', l)
        if m: l = f'{m[1]}{{{{< figure src="/{m[3]}" caption="{m[2]}" >}}}}'
        # a linked slide thumbnail: [![alt](img){width="400px"}](url)
        m = re.match(r'^(\s*)\[!\[(.*?)\]\((.*?)\)\{width="(\d+)px"\}\]\((.*?)\)(.*)$', l)
        if m: l = f'{m[1]}{{{{< figure src="/{m[3]}" alt="{m[2]}" width="{m[4]}" link="{m[5]}" >}}}}{m[6]}'
        out.append(l); i += 1
    name = '_index.md' if f == 'index.Rmd' else f[:-4] + '.md'
    open(f'{OUT}/{name}', 'w').write(logo(module_intros(intro(videos(colab('\n'.join(out))), f[:-4]))))

for p in sorted(glob.glob(SRC + '/*.Rmd')): convert(p)
print('unhandled:', odd)
