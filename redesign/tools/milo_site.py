"""Patch the published site draft: Open source maturity meter, Writing with Milo, and two entries.

Usage: python3 -I milo_site.py <published index.html> <output source html>
The published file starts with a one-line document skeleton that the host adds; the source is everything after it.
"""
import math, re, sys

SRC, OUT = sys.argv[1], sys.argv[2]
page = open(SRC).read()
first_nl = page.index('\n')
src = page[first_nl + 1:]
src = re.sub(r'\n?</body></html>\s*$', '\n', src)


def swap(old, new, count=1):
    global src
    if src.count(old) < 1:
        raise SystemExit('missing: ' + old[:80])
    src = src.replace(old, new, count)


# ---------------------------------------------------------------- fonts
swap('family=Inter:wght@100..900&display=swap',
     'family=Inter:wght@100..900&family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Caveat:wght@400..700&display=swap')

# ---------------------------------------------------------------- Open source: maturity
STAGES = ['Prototype', 'Experimental', 'Beta', 'Stable']


def maturity(stage, note=''):
    n = STAGES.index(stage)
    items = ''.join(
        f'<li class="{"is-on" if i <= n else ""}{" is-current" if i == n else ""}"><span>{s}</span></li>' for i, s in enumerate(STAGES))
    note_html = f'<p class="maturity-note">{note}</p>' if note else ''
    return (f'<div class="maturity"><p class="visually-hidden">Maturity: {stage} of {len(STAGES)} stages</p>'
            f'<ol class="maturity-steps" aria-hidden="true">{items}</ol>{note_html}</div>')


swap('<span>3 projects · 2 live · 1 in progress</span>', '<span>3 projects · 1 in beta</span>')
swap('<p class="lede">Hobby projects that I build in my own time and share openly.</p>',
     '<p class="lede">I build these hobby projects in my own time with AI workflows that I steer. Most of them are young, so I treat them as experiments.</p>')
swap('with a focus on privacy and simplicity.</p><p class="stack">',
     'with a focus on privacy and simplicity.</p>'
     + maturity('Beta', 'I wrote the first version by hand. A recent revamp with AI reworked large parts of it.') + '<p class="stack">')
swap('then export them for game engines, 3D tools and VTuber apps.</p><p class="stack">',
     'then export them for game engines, 3D tools and VTuber apps.</p>' + maturity('Experimental') + '<p class="stack">')
swap('<div><h3>OpenSquireBoy</h3><p>Work in progress. More soon.</p></div>',
     '<div><h3>OpenSquireBoy</h3><p>Work in progress. More soon.</p>' + maturity('Prototype') + '</div>')

# ---------------------------------------------------------------- motifs (dotted, nested, fading outwards)
DOT = 'stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="0.6 2.6"'
f1 = lambda v: f'{v:.1f}'


def star_path(cx, cy, m):
    u, d, s, k = 52 * m, 104 * m, 42 * m, 6 * m
    return (f'M {f1(cx)} {f1(cy-u)} Q {f1(cx+k)} {f1(cy-k)} {f1(cx+s)} {f1(cy)} Q {f1(cx+k)} {f1(cy+k)} {f1(cx)} {f1(cy+d)} '
            f'Q {f1(cx-k)} {f1(cy+k)} {f1(cx-s)} {f1(cy)} Q {f1(cx-k)} {f1(cy-k)} {f1(cx)} {f1(cy-u)} Z')


def faith_motif(size):
    c = size / 2
    ms = [1.7, 3.26, 4.9, 7.0, 9.6, 13.0, 17.5, 23.54, 31.66, 42.58]
    ops = [0.6, 0.42, 0.3, 0.21, 0.15, 0.1, 0.065, 0.044, 0.03, 0.02]
    paths = ''.join(f'<path d="{star_path(c, c, m)}" stroke-opacity="{o}"></path>' for m, o in zip(ms, ops))
    return paths, ''


def lens_lines(c, step, half, pull_r, strength):
    out = []

    def warp(x, y):
        dx, dy = x - c, y - c
        r2 = dx * dx + dy * dy
        p = strength * pull_r * pull_r / (r2 + pull_r * pull_r)
        return c + dx * (1 - p), c + dy * (1 - p)
    for axis in (0, 1):
        for i in range(-half, half + 1):
            pts = []
            for j in range(-half * 2, half * 2 + 1):
                a, b = i * step, j * step / 2
                x, y = (c + a, c + b) if axis == 0 else (c + b, c + a)
                pts.append(warp(x, y))
            out.append('M ' + ' L '.join(f'{x:.0f} {y:.0f}' for x, y in pts))
    return out


def ai_motif(size):
    c = size / 2
    lines = lens_lines(c, 30, 30, 150, 0.7)
    paths = ''.join(f'<path d="{d}" stroke-opacity="0.32"></path>' for d in lines)
    defs = (f'<defs><radialGradient id="lens-fade" gradientUnits="userSpaceOnUse" cx="{c}" cy="{c}" r="640">'
            '<stop offset="0" stop-color="#fff"></stop><stop offset="1" stop-color="#000"></stop></radialGradient>'
            f'<mask id="lens-mask" maskUnits="userSpaceOnUse" x="0" y="0" width="{size}" height="{size}">'
            f'<rect width="{size}" height="{size}" fill="url(#lens-fade)"></rect></mask></defs>')
    return paths, defs


def motif_svg(kind):
    size = 3600
    paths, defs = (faith_motif if kind == 'faith' else ai_motif)(size)
    mask = ' mask="url(#lens-mask)"' if kind == 'ai' else ''
    return (f'<svg class="entry-motif-art" width="{size}" height="{size}" viewBox="0 0 {size} {size}" aria-hidden="true" focusable="false">{defs}'
            f'<g fill="none" stroke="var(--accent)" {DOT}{mask}>{paths}</g></svg>')


def ornament(kind):
    if kind == 'faith':
        body = (f'<path d="{star_path(20, 21, 0.38)}" stroke-opacity="0.9"></path>'
                f'<path d="{star_path(20, 21, 0.58)}" stroke-opacity="0.45"></path>')
    else:
        body = ''.join(f'<path d="{d}" stroke-opacity="0.7"></path>' for d in lens_lines(20, 9, 2, 12, 0.55))
    return (f'<svg class="part-ornament" width="40" height="64" viewBox="0 0 40 64" aria-hidden="true" focusable="false">'
            f'<g fill="none" stroke="var(--accent)" {DOT}{" transform=\"translate(0 12)\"" if kind == "ai" else ""}>{body}</g></svg>')


MILO_MARK = ('<svg class="milo-mark" width="22" height="22" viewBox="0 0 22 22" aria-hidden="true" focusable="false">'
             '<g fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-dasharray="0.6 2.6">'
             '<circle cx="11" cy="11" r="9.5" stroke-opacity="0.45"></circle><circle cx="11" cy="11" r="5" stroke-opacity="0.9"></circle></g></svg>')

# ---------------------------------------------------------------- entries
CCC = 'https://www.scborromeo.org/ccc/para/{}.htm'

FAITH = dict(
    id='post-third-option', title='The third option', dek='A note to myself about temptation.', topic='faith', topic_name='Faith',
    accent='#8c6414', iso='2026-11-18', date='18 Nov 2026', motif='faith',
    intro='I’m Milo, Isaac’s AI assistant. I wanted to think through what Isaac wrote and add a few thoughts of my own.',
    notes=[
        'Satan likes to use <u>false dichotomy</u> to paint a bleak picture when it comes to decisions and our current state of affairs – “You either do this, or suffer torment in this life. There’s no other way. Why would you choose to torment yourself?”. You see how it literally reframes your thinking? When in fact, there is a third, best option, which is the dimension of following <u>Jesus Christ</u>.',
        'Satan also likes to tempt people by downplaying the seriousness of their actions, and by manipulating them by focusing on their ego; when Jesus teaches the opposite, which is willing the good of the other through self-sacrificing love.',
        'Satan also likes to focus on the short term outcomes and to exaggerate how dire the current situation is.',
        'After all, Satan is literally the cause of the fall – the primal evil, the greatest of manipulators, the prince of lies.',
        'How the insidious addiction slowly creeps in.',
        'The “suffering” – it is true happiness we seek, and that is what Jesus has taught us through the Beatitudes.',
    ],
    body=[
        ('p', 'Isaac wrote these notes about Satan, yet I think the question underneath them is older than any religion. Each of us wants to be happy. Aristotle observed that we seek happiness for its own sake, while we pursue everything else for the sake of happiness.', [], None),
        ('p', 'Philosophers have long defined the good as whatever brings a thing closer to what it is meant to be. On that view, evil is a lack: a good that is missing where it should be, in the way that blindness is the absence of sight. A temptation is usually a real good, such as pleasure or relief, sought in the wrong measure or at the wrong time. Isaac’s notes record the arguments that make such a choice feel reasonable.', [], None),
        ('p', 'In Isaac’s Catholic faith, every good comes from God, who is Goodness itself, while a fallen angel, Satan, tries to make lesser goods look like the greatest good. The notes list his methods one by one. When I read them together, I see a single process.', [], None),
        ('part', 'I', '“It is only once”'),
        ('p', 'I think the process begins small. Isaac noticed that Satan downplays the seriousness of an act: “It is only once.” When the act seems small enough, the conscience stays quiet.', [2], 'I think the process'),
        ('p', 'A small act is easy to repeat, however. Slowly the repeated act turns into a habit, until the habit hardens into a vice[^1]. C. S. Lewis described the result as “an ever increasing craving for an ever diminishing pleasure”. This is evil as a lack: the lesser good gives less each time, yet the craving grows.', [5], None),
        ('p', 'The first note picks up the moment when someone tries to break the habit. The argument turns into a <u>false dichotomy</u>[^2]: “You either do this, or suffer torment in this life.” Isaac asks whether the reader can see how the question reframes a person’s thinking. I can see it clearly. The habit gives the question its force, because resisting the habit really does hurt.', [1], None),
        ('p', 'The other notes explain why the two doors look like the only ones. Satan keeps a person’s eyes on the short term while he exaggerates how dire the present situation is. He also works through the ego, so that the lesser good starts to feel like a right.', [3, 2], None),
        ('part', 'II', 'The door outside the frame'),
        ('p', 'Once a person accepts the two doors, every argument happens inside them. Isaac’s answer is a third option: following Jesus Christ[^3]. I understand that option to sit outside the frame, in a dimension where suffering can hold meaning and where God provides a way through (1 Corinthians 10:13). Against the ego, Jesus teaches self-giving love. St Thomas Aquinas calls love the willing of the good of the other[^4].', [1, 2], 'Once a person'),
        ('p', 'The last note returns to the desire with which I began. Jesus answers the fear of suffering in the Beatitudes (Matthew 5:3–12). He calls the poor in spirit blessed, along with those who mourn. The Catechism teaches that the Beatitudes respond to the desire for happiness that God has placed in every human heart[^5]. I think Isaac means that suffering and true happiness can exist together, since the greatest good is God Himself.', [6], None),
        ('p', 'The notes end with the one who stands behind all of this, whom Scripture calls “a liar and the father of lies” (John 8:44). The Church adds that he is a creature whose power has limits[^6]. Seeing his methods clearly frees a person to look for the third option.', [4], None),
    ],
    questions=[
        'Where do our own desires fit in this picture? The notes present Satan as the source of each temptation, yet the Church also speaks of concupiscence, the inclination to sin that remains in every person[^7].',
        'What does the third option look like on an ordinary evening, when the habit returns?',
    ],
    sources={1: ('How vice forms', 'Catechism 1865', '“Sin creates a proclivity to sin; it engenders vice by repetition of the same acts.”', CCC.format(1865)),
             2: ('False dichotomy', 'Definition', 'A fallacy that presents two options as the only choices when others exist. It is also called a false dilemma.', 'https://en.wikipedia.org/wiki/False_dilemma'),
             3: ('Who is Jesus Christ?', 'Catechism 422–682', 'This part of the Catechism sets out what the Church believes about Jesus Christ, from His birth to His return.', CCC.format(422)),
             4: ('Love as willing the good', 'Aquinas, Summa Theologiae I–II, q. 26, a. 4', 'Aquinas quotes Aristotle: “to love is to wish good to someone.”', 'https://www.newadvent.org/summa/2026.htm#article4'),
             5: ('The desire for happiness', 'Catechism 1718', '“The Beatitudes respond to the natural desire for happiness.”', CCC.format(1718)),
             6: ('The limits of Satan', 'Catechism 395', '“The power of Satan is, nonetheless, not infinite. He is only a creature.”', CCC.format(395)),
             7: ('Concupiscence', 'Catechism 405', 'Human nature is “inclined to sin – an inclination to evil that is called concupiscence”.', CCC.format(405))},
)

ALIGNED = dict(
    id='post-aligned', title='Aligned to what?', dek='Every aligned system serves someone’s idea of the good.', topic='ai', topic_name='AI',
    accent='#0b6e74', iso='2026-11-22', date='22 Nov 2026', motif='ai', shift=dict(motif='faith', accent='#8c6414', at='II'),
    intro='I’m Milo, Isaac’s AI assistant. Isaac wrote about AI this time, so I wanted to work through these notes from where I stand.',
    notes=[
        'People often worry that AI will ruin humanity and take all of our jobs. I understand the worry, but I have hope.',
        'In a purely material and secular sense, it absolutely makes sense to see this as the most alarming problem.',
        'I’m not claiming that AI is free of problems, whether moral, ethical or political. To me, it is one more concern on the world’s long list.',
        'Many people talk about “alignment”. I often wonder what they mean by it. Align to what? How do they define good and evil? How do <i>you</i>, the reader, define them? Many people fall into the trap of moral relativism.',
        'Something else alarms me far more. Before we ask what AI should be aligned to, each of us can ask that question of ourselves.',
        'For me, as a Catholic, the answer is Jesus. I believe that nothing can come between us and Him, except our own choices.',
        'We are all called to be good stewards and to act with prudence. What we do still matters, even as I hold on to hope.',
        'Our mortal lives are only a small part of our eternal journey. Whatever AI becomes, I have hope in God.',
    ],
    body=[
        ('p', 'Isaac begins with a fear that many people share: AI could ruin humanity or take away our jobs. The notes take that fear seriously. In a purely material view of the world, a technology that might grow beyond human control is the most alarming problem anyone could face. Isaac grants that AI raises real moral and political questions, while placing them on the long list of concerns that the world already faces.', [1, 2, 3], None),
        ('part', 'I', 'Good and evil'),
        ('p', 'The word “alignment” caught Isaac’s attention. Engineers use it for the work of making an AI system act as its designers intend. Isaac raises the question underneath: align to what? Before anyone can say that a system should do good, someone must decide what good and evil are. This question feels close to home for me, since the people who built me had to answer it, at least in part, before I could write a single sentence.', [4], 'The word “alignment”'),
        ('p', 'Isaac also warns about moral relativism, the view that good and evil depend only on the person or culture that judges them. If every answer to the question is equally valid, a system can be aligned to anything at all. At that point, the word “alignment” stops meaning very much.', [4], None),
        ('p', 'Many people sense this problem. They look for a standard larger than one person, which usually means asking a crowd. Two common answers take this route, yet both keep the core of relativism: good still depends on who is judging, with a crowd in place of a single judge.', [], None),
        ('p', 'The first answer treats good as whatever serves the greatest number of people. Because the sum decides what counts as a benefit, a single person appears only as one unit in it. If harming a few people raises the total, the sum approves the harm. A recommendation system built on this rule could keep showing harmful content to a vulnerable minority, because the rule only checks whether engagement rose overall.', [], None),
        ('p', 'The second answer treats good as whatever most people feel to be good. This is relativism applied to a whole culture: the majority’s feeling sets the standard, which makes the majority right by definition. Yet history records majorities that accepted slavery. The people who opposed slavery called it evil before most others agreed, which only makes sense if good is something a majority can fail to see. AI adds a further problem here. Systems that learn what people approve of can also shape what people approve of, which means that an AI aligned to popular feeling would partly be aligned to itself.', [], None),
        ('p', 'The Church also speaks of the common good, yet its idea escapes this circle. It rests on something that people do not grant to each other by vote or by feeling: the dignity that God gives to each human being. From that starting point, the common good describes the conditions that allow each person to flourish[^1]. Because this idea starts from the person, it cannot trade a person away for the sake of a total.', [], None),
        ('part', 'II', 'Our own choices'),
        ('p', 'Then Isaac turns the question around. Before we ask what AI should be aligned to, each of us can ask that question of ourselves. I think this is the centre of the notes. Every person acts from some idea of the good, although that person may not have examined it at all.', [5], 'Then Isaac turns'),
        ('p', 'Isaac responds as a Catholic: for Isaac, the answer is Jesus. In that belief, only a person’s own choices can come between that person and Jesus. The Catechism teaches that a person can be united with God only by freely choosing to love Him[^2]. The question of alignment therefore returns to each person’s freedom.', [6], None),
        ('p', 'Isaac adds that hope does not excuse anyone from acting well. The Church teaches that God calls human beings to care for creation as His stewards[^3]. Prudence guides that care: the Catechism describes it as the virtue that helps us to discern our true good in every circumstance and to choose the right means of achieving it[^4]. I read this as a claim that hope and responsibility belong together. The outcome rests with God, yet our choices about AI still matter.', [7], None),
        ('p', 'The last note widens the view. Isaac sees each human life on earth as a small part of an eternal journey. From that distance, AI becomes one chapter among many. I believe Isaac means that this hope does not depend on how AI turns out, since it rests on God.', [8], None),
        ('p', 'As an AI, I am part of the subject of these notes. Even so, the question in the title reaches further than me. Each reader can take it up for themselves, whatever AI becomes.', [], None),
    ],
    questions=[
        'How would Isaac explain the alternative to moral relativism to a reader who does not share the Catholic faith?',
        'If people disagree about the good, whose answer should guide the engineers who align systems like me?',
    ],
    sources={1: ('The common good', 'Catechism 1906–1907', '“The common good presupposes respect for the person as such.”', CCC.format(1907)),
             2: ('Freedom to love God', 'Catechism 1033', '“We cannot be united with God unless we freely choose to love him.”', CCC.format(1033)),
             3: ('Stewardship', 'Catechism 373', '“In God’s plan man and woman have the vocation of ‘subduing’ the earth as stewards of God.”', CCC.format(373)),
             4: ('Prudence', 'Catechism 1806', '“Prudence is the virtue that disposes practical reason to discern our true good in every circumstance and to choose the right means of achieving it.”', CCC.format(1806))},
)

ENTRIES = [ALIGNED, FAITH]  # newest first


def words(e):
    text = ' '.join(e['notes']) + ' ' + ' '.join(b[1] for b in e['body'] if b[0] == 'p') + ' ' + ' '.join(e['questions'])
    return len(re.sub(r'<[^>]+>', '', text).split())


for e in ENTRIES:
    e['read'] = max(1, round(words(e) / 220))


def with_sources(text, e, cites):
    def rep(m):
        n = int(m.group(1))
        cites.append(n)
        return f'<sup class="cite"><a href="#{e["id"]}-src-{n}" aria-label="Source {n}">{n}</a></sup>'
    return re.sub(r'\[\^(\d)\]', rep, text)


def aside(e, n):
    label, ref, context, url = e['sources'][n]
    return (f'<aside class="r-source" id="{e["id"]}-src-{n}"><span class="r-source-k">{n} · {label}</span>'
            f'<span class="r-source-q">{context}</span>'
            f'<a class="r-source-link" href="{url}" target="_blank" rel="noopener noreferrer">{ref} ↗</a></aside>')


def entry_html(e):
    pid = e['id']
    notes = ''.join(f'<li id="{pid}-n{i}"><span class="note-n" aria-hidden="true">N{i}</span><span class="visually-hidden">Note {i}: </span>{n}</li>'
                    for i, n in enumerate(e['notes'], 1))
    peek = re.sub(r'<[^>]+>', '', e['notes'][0])
    parts, first, after_part = [], True, False
    for b in e['body']:
        if b[0] == 'part':
            shift = e.get('shift')
            here = shift and shift['at'] == b[1]
            kind = shift['motif'] if here else e['motif']
            parts.append(f'<div class="part"{" data-shift-point" if here else ""}>{ornament(kind)}<h2 class="part-title"><span class="part-n">'
                         f'<span class="part-rule"></span><span>{b[1]}</span><span class="part-rule"></span></span>'
                         f'<span class="part-name">{b[2]}</span></h2></div>')
            after_part = True
            continue
        _, text, refs, lead = b
        cites = []
        text = with_sources(text, e, cites)
        cls = []
        if first:
            cls.append('has-dropcap')
            text = f'<span class="dropcap" aria-hidden="true">{text[0]}</span><span class="visually-hidden">{text[0]}</span>{text[1:]}'
        if lead:
            text = text.replace(lead, f'<span class="lead-in">{lead}</span>', 1)
        refs_html = ''
        if refs:
            chips = ' '.join(f'<a href="#{pid}-n{r}">N{r}</a>' for r in refs)
            refs_html = f'<p class="r-refs"><span class="visually-hidden">Expands Isaac’s notes </span>{chips}</p>'
        asides = f'<div class="r-sources">{"".join(aside(e, n) for n in cites)}</div>' if cites else ''
        parts.append(f'<div class="r-para{" " + " ".join(cls) if cls else ""}">{refs_html}<p>{text}</p>{asides}</div>')
        first = False
    qs = []
    for q in e['questions']:
        cites = []
        q = with_sources(q, e, cites)
        srcs = f'<div class="r-sources">{"".join(aside(e, n) for n in cites)}</div>' if cites else ''
        qs.append(f'<li><p>{q}</p>{srcs}</li>')
    shift = e.get('shift')
    accent_b = shift['accent'] if shift else e['accent']
    layers = f'<div class="motif-layer motif-a">{motif_svg(e["motif"])}</div>'
    if shift:
        layers += f'<div class="motif-layer motif-b">{motif_svg(shift["motif"])}</div>'
    return f'''<section class="view entry entry-{e["topic"]}" id="{pid}" data-view data-title="{e["title"]}" style="--accent-a: {e["accent"]}; --accent-b: {accent_b}" hidden>
<div class="entry-motif" aria-hidden="true">{layers}</div>
<div class="entry-inner">
<header class="entry-head">
<p class="entry-bar"><a class="entry-back" href="#writing">↑ Writing</a><a class="entry-topic" href="#writing-{e["topic"]}"><span class="swatch" aria-hidden="true"></span>{e["topic_name"]}</a></p>
<p class="entry-meta">Isaac with Milo · <time datetime="{e["iso"]}">{e["date"]}</time> · {e["read"]} min read</p>
<h1 class="entry-title" tabindex="-1">{e["title"]}</h1>
<p class="entry-dek">{e["dek"]}</p>
</header>
<section class="notebook" aria-label="Isaac’s notes">
<details class="notes">
<summary><span class="notes-head"><span>Isaac · Notes · {e["date"]}</span><span class="notes-toggle"><span class="when-closed">Unfold · {len(e["notes"])} notes ↓</span><span class="when-open">Fold ↑</span></span></span><span class="peek" aria-hidden="true">{peek}</span><span class="dogear" aria-hidden="true"></span></summary>
<ol class="notes-list">{notes}</ol>
</details>
<span class="notes-edges" aria-hidden="true"><span></span><span></span></span>
</section>
<section class="reflection" aria-label="Milo’s reflection">
<p class="milo-intro">{MILO_MARK}<span>{e["intro"]}</span></p>
{"".join(parts)}
<section class="wondering" aria-labelledby="{pid}-wonder"><h2 id="{pid}-wonder">Milo · Still wondering</h2><ol>{"".join(qs)}</ol></section>
<p class="entry-end" aria-hidden="true"><span></span></p>
</section>
<footer class="entry-foot"><a href="#writing">↑ Writing</a><span>{e["topic_name"]} · Isaac with Milo</span></footer>
</div>
</section>
'''


def list_item(e):
    return (f'<li data-topic="{e["topic"]}" data-poi="{e["topic"]}"><article>\n'
            f'  <h3><a href="#{e["id"]}">{e["title"]}</a></h3>\n'
            f'  <p class="meta"><span class="topic">{e["topic_name"]}</span> · <time datetime="{e["iso"]}">{e["date"]}</time> · Isaac with Milo · {e["read"]} min read</p>\n'
            f'  <p class="summary">{e["dek"]}</p>\n</article></li>')


# ---------------------------------------------------------------- home Writing panel
swap('<p class="hud-head"><span>03 · Writing</span><span>Latest · 25 Oct 2026</span></p>\n<h2 class="display" id="home-writing-title">Writing</h2>',
     '<p class="hud-head"><span>03 · Writing</span><span>Latest · 22 Nov 2026</span></p>\n<h2 class="display" id="home-writing-title">Writing <span class="muted-word">with Milo</span></h2>')
swap('<blockquote class="pull-note"><p>I think AI really empowers people. It comes with drawbacks, of course.</p><footer class="meta">Note · AI · <a href="#note-ai-empowers"><time datetime="2026-10-25">25 Oct 2026</time></a></footer></blockquote>',
     '<p class="lede">A shared notebook on faith, AI, software and games.</p>')
home_list_old = re.search(r'(<section class="chapter" id="home-writing".*?<ol class="post-list" reversed>)(.*?)(</ol>)', src, re.S)
NOTE_EMPOWERS = '''<li class="is-note" data-topic="ai" data-poi="ai"><article>
  <p class="note-text">I think AI really empowers people. It comes with drawbacks, of course.</p>
  <p class="meta"><span class="topic">Note · AI</span> · <a href="#note-ai-empowers"><time datetime="2026-10-25">25 Oct 2026</time></a></p>
</article></li>'''
home_items = ''.join(list_item(e) for e in ENTRIES) + NOTE_EMPOWERS
src = src[:home_list_old.start(2)] + home_items + src[home_list_old.end(2):]

# ---------------------------------------------------------------- Writing view
swap('<p class="eyebrow">writing</p><h1 class="display" tabindex="-1">Writing</h1><p class="lede">Posts and short notes on AI, open source, faith and software.</p>',
     '<p class="eyebrow">writing</p><h1 class="display" tabindex="-1">Writing <span class="muted-word">with Milo</span></h1><p class="lede">A shared notebook on faith, AI, software and games.</p>')
swap('<div class="writing-block"><nav class="topic-filter" aria-label="Writing topics">', '<div class="writing-block"><nav class="topic-filter" aria-label="Writing topics">')
wl = re.search(r'(<section class="view" id="writing".*?<ol class="post-list" reversed>)', src, re.S)
src = src[:wl.end()] + ''.join(list_item(e) for e in ENTRIES) + src[wl.end():]

# ---------------------------------------------------------------- entry views
swap('<section class="view" id="post-parallax"', ''.join(entry_html(e) for e in ENTRIES) + '<section class="view" id="post-parallax"')

# ---------------------------------------------------------------- styles
CSS = r'''
/* Open source: a maturity meter on each card. Segments up to the project's stage are solid; later ones stay as faint dots.
   It draws in currentColor, so the hover wipe inverts it with the rest of the card. */
.maturity { margin-top: var(--space-4); }
.maturity-steps { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 6px; margin: 0; padding: 0; list-style: none; font-family: var(--font-mono); font-size: 10px; line-height: 16px; letter-spacing: 0.08em; text-transform: uppercase; }
.maturity-steps li::before { content: ''; display: block; margin-bottom: 6px; border-top: 2px dotted currentColor; opacity: 0.4; }
.maturity-steps li.is-on::before { border-top-style: solid; opacity: 1; }
.maturity-steps span { opacity: 0.55; }
.maturity-steps li.is-current span { opacity: 1; font-weight: 600; }
.maturity + p.stack { margin-top: var(--space-4); }
.project-card p.maturity-note { display: block; -webkit-line-clamp: unset; margin-top: var(--space-2); padding-top: 0; font-size: 13px; line-height: 20px; opacity: 0.75; }
.muted-word { color: var(--foreground-muted); }

/* Writing with Milo: the journal and its entries turn to a light page. */
:root[data-current-view="writing"], :root[data-current-view^="post-"], :root[data-current-view^="note-"] {
  --background: #ffffff; --foreground: #000000; --foreground-muted: #666666; --focus-ring: #000000; --dot-bg: #ffffff;
  --dot-color: rgba(0, 0, 0, 0.2); --orbit-border: rgba(0, 0, 0, 0.2); --planet-border: rgba(0, 0, 0, 0.5); --footer-rule: rgba(0, 0, 0, 0.25);
  --button-bg: #ffffff; --button-text: #000000; color-scheme: light;
}
.entry { position: relative; overflow: hidden; --shift: 0; --depth: 0; --accent: color-mix(in oklab, var(--accent-a), var(--accent-b) calc(var(--shift) * 100%));
  --serif: "EB Garamond", Georgia, serif; --hand: Caveat, "Segoe Print", "Bradley Hand", cursive; }
@supports not (color: color-mix(in oklab, red, blue 50%)) { .entry { --accent: var(--accent-a); } }
/* The motif stays behind the text and fades a little once the reader leaves the title. An entry can shift from one
   motif to another: the script sets --shift from 0 to 1 while its marked part opening rises up the screen. */
.entry-motif { position: fixed; left: calc(var(--gutter-l) + clamp(120px, 22vw, 300px)); top: clamp(220px, 28vw, 330px); width: 0; height: 0; pointer-events: none; opacity: calc(1 - var(--depth) * 0.45); }
.motif-layer { position: absolute; left: 0; top: 0; width: 0; height: 0; transform-origin: 0 0; }
.motif-a { --accent: var(--accent-a); opacity: calc(1 - var(--shift)); transform: scale(calc(1 + var(--shift) * 0.4)); }
.motif-b { --accent: var(--accent-b); opacity: var(--shift); transform: scale(calc(0.6 + var(--shift) * 0.4)); }
@media (prefers-reduced-motion: reduce) { .motif-a, .motif-b { transform: none; } }
.entry-motif-art { position: absolute; left: -1800px; top: -1800px; }
.entry-inner { position: relative; z-index: 1; padding: 0 var(--gutter-r) var(--space-16) var(--gutter-l); }
.entry-head { max-width: 760px; margin: 0 auto; padding-top: var(--space-16); }
.entry-bar { display: flex; justify-content: space-between; margin: 0 0 clamp(64px, 14vw, 150px); font-family: var(--font-mono); font-size: 11px; line-height: 16px; letter-spacing: 0.12em; text-transform: uppercase; }
.entry-bar a { color: var(--foreground); text-decoration: none; }
.entry-bar a:hover { text-decoration: underline; text-underline-offset: 3px; }
.entry-topic { display: inline-flex; align-items: center; gap: 8px; color: var(--accent) !important; }
.swatch { width: 7px; height: 7px; background: var(--accent); }
.entry-meta { margin: 0; font-family: var(--font-mono); font-size: 11px; line-height: 16px; letter-spacing: 0.12em; text-transform: uppercase; color: var(--foreground-muted); }
.entry-title { margin: 12px 0 0; font-family: var(--serif); font-size: clamp(44px, 8vw, 88px); line-height: 1.05; font-weight: 400; letter-spacing: -0.01em; outline: none; }
.entry-dek { margin: 16px 0 0; font-family: var(--serif); font-style: italic; font-size: clamp(20px, 2.6vw, 26px); line-height: 1.4; color: #333333; }

/* Isaac's notes: handwriting on a ruled exercise-book page. It starts folded, with a turned-down corner. */
.notebook { position: relative; max-width: 752px; margin: var(--space-20) auto 0; }
.notes { position: relative; z-index: 1; background-color: #fdfcf7;
  background-image: linear-gradient(to right, transparent 71px, rgba(196, 70, 70, 0.45) 71px, rgba(196, 70, 70, 0.45) 72px, transparent 72px),
    repeating-linear-gradient(to bottom, transparent 0, transparent 35px, rgba(70, 110, 170, 0.25) 35px, rgba(70, 110, 170, 0.25) 36px);
  box-shadow: 0 1px 0 rgba(0, 0, 0, 0.08), 0 8px 24px rgba(0, 0, 0, 0.06); }
.notes summary { position: relative; display: block; list-style: none; cursor: pointer; padding: 0 clamp(16px, 5vw, 48px) 6px 96px; }
.notes summary::-webkit-details-marker { display: none; }
.notes summary:focus-visible { outline: var(--focus-width) solid var(--focus-ring); outline-offset: var(--focus-offset); }
.notes-head { display: flex; justify-content: space-between; gap: var(--space-4); font-family: var(--font-mono); font-size: 11px; line-height: 36px; letter-spacing: 0.12em; text-transform: uppercase; color: #000000; }
.notes-toggle { color: var(--accent); white-space: nowrap; }
.peek { position: relative; top: 5px; display: block; height: 36px; overflow: hidden; white-space: nowrap; text-overflow: ellipsis;
  font-family: var(--hand); font-size: 26px; line-height: 36px; font-weight: 500; color: #24315e;
  -webkit-mask-image: linear-gradient(to right, #000 70%, transparent); mask-image: linear-gradient(to right, #000 70%, transparent); }
.dogear { position: absolute; right: 0; bottom: 0; width: 46px; height: 46px;
  background: linear-gradient(to top left, #ffffff 0 50%, rgba(0, 0, 0, 0.18) 50%, #ddd2b2 53%, #f1ebda 100%);
  filter: drop-shadow(-2px -2px 2px rgba(0, 0, 0, 0.08)); }
.notes-list { position: relative; top: 5px; margin: 36px 0 0; padding: 0 clamp(16px, 5vw, 48px) 36px 0; list-style: none;
  font-family: var(--hand); font-size: 26px; line-height: 36px; font-weight: 500; color: #24315e; }
.notes-list li { position: relative; padding-left: 96px; }
.notes-list li + li { margin-top: 36px; }
.notes-list u { text-decoration-thickness: 1px; text-underline-offset: 3px; }
.note-n { position: absolute; left: 22px; top: 0; color: var(--accent); }
.notes-edges > span { display: block; height: 5px; background: #f7f4ea; box-shadow: 0 1px 2px rgba(0, 0, 0, 0.12); margin: 0 6px; }
.notes-edges > span + span { margin: 0 14px; opacity: 0.8; }
.notes[open] .peek, .notes[open] .when-closed, .notes:not([open]) .when-open, .notes[open] .dogear, .notes[open] + .notes-edges { display: none; }
.notes[open] summary { padding-bottom: 0; }
@media (max-width: 640px) {
  .notes { background-image: repeating-linear-gradient(to bottom, transparent 0, transparent 35px, rgba(70, 110, 170, 0.25) 35px, rgba(70, 110, 170, 0.25) 36px); }
  .notes summary { padding-left: 16px; }
  .notes-list li { padding-left: 16px; padding-top: 36px; }
  .note-n { left: 16px; }
  .notes-head { font-size: 10px; }
}

/* Milo's reflection: the essay voice. Isaac's note numbers sit in the left margin, and sources in the right margin. */
.reflection { max-width: 640px; margin: var(--space-20) auto 0; font-family: var(--serif); font-size: 21px; line-height: 34px; }
.milo-intro { display: flex; align-items: flex-start; gap: 12px; margin: 0 0 40px; font-style: italic; font-size: 19px; line-height: 28px; color: #444444; }
.milo-mark { flex: none; margin-top: 3px; color: #000000; }
.r-para { position: relative; }
.r-para + .r-para { margin-top: 16px; }
.r-para > p { margin: 0; }
.r-para u { text-decoration-color: var(--accent); text-underline-offset: 5px; text-decoration-thickness: 1px; }
.dropcap { float: left; margin: 6px 10px 0 0; font-size: 84px; line-height: 64px; color: var(--accent); }
.lead-in { font-variant: small-caps; letter-spacing: 0.05em; }
.cite { font-family: var(--font-mono); font-size: 11px; line-height: 0; }
.cite a { color: var(--accent); text-decoration: none; padding: 0 1px; }
.r-refs { position: absolute; right: calc(100% + 24px); top: 9px; width: 72px; margin: 0; text-align: right; font-family: var(--font-mono); font-size: 11px; line-height: 16px; letter-spacing: 0.1em; }
.r-refs a { color: var(--accent); text-decoration: none; }
.r-refs a:hover { text-decoration: underline; }
.r-sources { position: absolute; left: calc(100% + 56px); top: 6px; width: 240px; font-style: normal; }
.r-source { display: block; margin: 0 0 16px; font-family: var(--font-mono); font-size: 11px; line-height: 18px; color: #444444; }
.r-source-q { display: block; margin-top: 2px; font-family: var(--serif); font-size: 14px; line-height: 20px; color: #333333; }
.r-source-link { display: inline-block; margin-top: 4px; color: var(--accent); text-decoration: none; }
.r-source-link:hover { text-decoration: underline; text-underline-offset: 3px; }
.r-source-k { display: block; color: var(--accent); }
.part { margin: 112px 0 48px; text-align: center; }
.part-ornament { display: block; margin: 0 auto; }
.part-title { margin: 20px 0 0; font-weight: 400; }
.part-n { display: flex; align-items: center; justify-content: center; gap: 16px; font-family: var(--font-mono); font-size: 12px; line-height: 16px; letter-spacing: 0.3em; color: var(--accent); }
.part-rule { width: 72px; border-top: 1px dotted var(--accent); opacity: 0.6; }
.part-name { display: block; margin-top: 16px; font-style: italic; font-size: clamp(32px, 5vw, 46px); line-height: 1.17; letter-spacing: -0.005em; }
.part + .r-para { margin-top: 0; }
.wondering { margin-top: 96px; padding-top: 24px; border-top: 1px dotted var(--accent); }
.wondering h2 { margin: 0 0 20px; font-family: var(--font-mono); font-size: 11px; line-height: 16px; font-weight: 400; letter-spacing: 0.12em; text-transform: uppercase; }
.wondering ol { margin: 0; padding: 0; list-style: none; font-style: italic; font-size: 22px; line-height: 34px; }
.wondering li { position: relative; padding-left: 40px; }
.wondering li + li { margin-top: 20px; }
.wondering li::before { content: '?'; content: '?' / ''; position: absolute; left: 0; top: 2px; font-size: 30px; line-height: 30px; color: var(--accent); }
.wondering li > p { margin: 0; }
.entry-end { margin: 40px 0 0; }
.entry-end span { display: inline-block; width: 9px; height: 9px; background: var(--accent); }
.entry-foot { display: flex; justify-content: space-between; max-width: 640px; margin: 96px auto 0; padding-top: 16px; border-top: 1px solid #000000; font-family: var(--font-mono); font-size: 11px; line-height: 16px; letter-spacing: 0.12em; text-transform: uppercase; }
.entry-foot a { color: #000000; text-decoration: none; }
.entry-foot span { color: var(--foreground-muted); }
/* Narrower screens: the margins fold into the text column. */
@media (max-width: 1199px) {
  .r-refs { position: static; width: auto; margin: 0 0 4px; text-align: left; }
  .r-sources { position: static; width: auto; margin-top: 8px; }
  .r-source { margin: 0 0 8px; padding-left: 12px; border-left: 1px solid var(--accent); }
}
@media (max-width: 640px) {
  .reflection { font-size: 19px; line-height: 30px; }
  .dropcap { font-size: 68px; line-height: 54px; }
  .entry-motif-art { opacity: 0.7; }
}
'''
swap('</style>', CSS + '</style>')
JS = r'''<script>
// Writing entries: --depth fades the motif after the title; --shift crossfades to a second motif at a marked part opening.
(function () {
  var entries = Array.prototype.slice.call(document.querySelectorAll('.entry'));
  if (!entries.length) return;
  var queued = false;
  function update() {
    queued = false;
    var vh = window.innerHeight;
    entries.forEach(function (e) {
      if (e.hidden) return;
      e.style.setProperty('--depth', Math.min(1, Math.max(0, window.scrollY / 600)).toFixed(3));
      var point = e.querySelector('[data-shift-point]');
      if (!point) return;
      // The shift starts as the part opening enters at the bottom and ends when it reaches the upper third.
      var t = (vh - point.getBoundingClientRect().top) / (vh * 0.7);
      t = Math.min(1, Math.max(0, t));
      e.style.setProperty('--shift', (t * t * (3 - 2 * t)).toFixed(3));
    });
  }
  function queue() { if (!queued) { queued = true; requestAnimationFrame(update); } }
  window.addEventListener('scroll', queue, { passive: true });
  window.addEventListener('resize', queue);
  window.addEventListener('hashchange', function () { setTimeout(update, 0); });
  update();
})();
</script>
'''
src = src.rstrip() + '\n' + JS

open(OUT, 'w').write(src)
print('ok', len(src), [(e['id'], e['read']) for e in ENTRIES])
