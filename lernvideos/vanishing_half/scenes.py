# Flache SVG-Illustrationen (1920x1080) – eine Szene pro Folie
LIGHT, DARK, FAIR, MID, BROWN = '#e2b48a', '#3f2518', '#f4d6bd', '#a06a45', '#6e4630'

def svg(body, bg='#2a1f18'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" width="100%" height="100%"><rect width="1920" height="1080" fill="{bg}"/>{body}</svg>'

def person(x, y, s=1, skin=LIGHT, hair='#1c120c', dress='#c0583c', style='bun', mood='calm', hat=False, suit=False):
    k = s
    b = f'<g transform="translate({x},{y}) scale({k})">'
    # Körper
    if suit:
        b += f'<path d="M-95 330 Q-90 150 0 140 Q90 150 95 330 Z" fill="{dress}"/><path d="M-20 145 L0 220 L20 145 Z" fill="#eee"/>'
    else:
        b += f'<path d="M-110 330 Q-80 150 0 140 Q80 150 110 330 Z" fill="{dress}"/>'
    b += f'<rect x="-22" y="95" width="44" height="60" rx="18" fill="{skin}"/>'
    # Haare hinten
    if style == 'long': b += f'<path d="M-78 0 Q-90 150 -60 170 L60 170 Q90 150 78 0 Z" fill="{hair}"/>'
    if style == 'afro': b += f'<circle cx="0" cy="-10" r="98" fill="{hair}"/>'
    if style == 'bun': b += f'<circle cx="0" cy="-88" r="34" fill="{hair}"/>'
    b += f'<ellipse cx="0" cy="10" rx="70" ry="82" fill="{skin}"/>'
    # Haare vorn
    if style in ('bun', 'long'): b += f'<path d="M-72 0 Q-70 -78 0 -78 Q70 -78 72 0 Q40 -40 0 -45 Q-40 -40 -72 0 Z" fill="{hair}"/>'
    if style == 'short': b += f'<path d="M-72 -5 Q-72 -80 0 -80 Q72 -80 72 -5 Q60 -45 0 -50 Q-60 -45 -72 -5 Z" fill="{hair}"/>'
    if style == 'afro': b += f'<path d="M-70 -10 Q0 -60 70 -10 Q60 -70 0 -75 Q-60 -70 -70 -10Z" fill="{hair}"/>'
    # Gesicht
    ey = {'calm': 4, 'happy': 4, 'sad': 4, 'shock': 2}[mood]
    b += f'<ellipse cx="-25" cy="{ey}" rx="8" ry="{12 if mood=="shock" else 9}" fill="#1a0f0a"/><ellipse cx="25" cy="{ey}" rx="8" ry="{12 if mood=="shock" else 9}" fill="#1a0f0a"/>'
    mouth = {'calm': 'M-18 48 Q0 56 18 48', 'happy': 'M-24 42 Q0 68 24 42', 'sad': 'M-18 56 Q0 44 18 56', 'shock': None}[mood]
    if mouth: b += f'<path d="{mouth}" stroke="#5a2a1a" stroke-width="6" fill="none" stroke-linecap="round"/>'
    else: b += '<ellipse cx="0" cy="52" rx="12" ry="16" fill="#5a2a1a"/>'
    if mood == 'sad': b += '<path d="M-40 -22 L-12 -14 M40 -22 L12 -14" stroke="#1a0f0a" stroke-width="5"/>'
    if hat: b += '<ellipse cx="0" cy="-58" rx="115" ry="22" fill="#3a2a1c"/><path d="M-62 -60 Q-60 -135 0 -135 Q60 -135 62 -60Z" fill="#4a3624"/>'
    return b + '</g>'

def cap(t, sub=''):
    s = f'<rect x="0" y="880" width="1920" height="200" fill="#000" opacity=".55"/><text x="960" y="985" font-family="Inter Display,Inter" font-weight="800" font-size="84" fill="#f3ece2" text-anchor="middle">{t}</text>'
    if sub: s += f'<text x="960" y="1050" font-family="Inter" font-size="40" fill="#d9a441" text-anchor="middle">{sub}</text>'
    return s

def house(x, y, s=1, wall='#d8c3a0', roof='#7a3b2a', win='#2b2b3a'):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-120" y="-150" width="240" height="150" fill="{wall}"/>'
            f'<path d="M-145 -150 L0 -260 L145 -150Z" fill="{roof}"/><rect x="-25" y="-80" width="50" height="80" fill="#5a3b26"/>'
            f'<rect x="-95" y="-125" width="50" height="45" fill="{win}"/><rect x="45" y="-125" width="50" height="45" fill="{win}"/></g>')

def tree(x, y, s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-12" y="-120" width="24" height="120" fill="#4a3020"/><circle cx="0" cy="-160" r="80" fill="#3d5a34"/><circle cx="-50" cy="-120" r="55" fill="#476a3c"/><circle cx="50" cy="-120" r="55" fill="#35502e"/></g>'

def palm(x, y, s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-8 0 Q-20 -200 10 -380 L26 -380 Q0 -200 12 0Z" fill="#6b4a2e"/>' + ''.join(f'<path d="M18 -380 Q{18+dx} {-420+dy} {18+dx*2} {-370+dy*2}" stroke="#3f7a3a" stroke-width="26" fill="none" stroke-linecap="round"/>' for dx, dy in [(-90, -10), (90, -10), (-60, 30), (60, 30), (0, -50)]) + '</g>'

def text(x, y, t, size=60, fill='#f3ece2', w=800, anchor='middle', fam='Inter'):
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{w}" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{t}</text>'

def sky(c1, c2):
    return f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#g)"/>'

def sign(x, y, t, c='#2f5d3a'):
    w = len(t) * 34 + 60
    return f'<rect x="{x-6}" y="{y}" width="12" height="200" fill="#555"/><rect x="{x-w/2}" y="{y-70}" width="{w}" height="80" rx="8" fill="{c}" stroke="#fff" stroke-width="5"/>' + text(x, y - 13, t, 48, '#fff')

def card(x, y, w, h, title, sub='', c='#3b2a1e', tc='#d9a441'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{c}"/>' + text(x + w/2, y + h/2 + (0 if sub else 20), title, 50, tc) + (text(x + w/2, y + h/2 + 60, sub, 34, '#f3ece2', 500) if sub else '')

def ground(c='#5c6b3a', y=760):
    return f'<rect y="{y}" width="1920" height="{1080-y}" fill="{c}"/>'

SC = {}
SC[0] = svg(sky('#3b2a1e', '#14110f') + person(760, 330, 1.3, LIGHT, dress='#c0583c', style='long', mood='happy') + person(1160, 330, 1.3, LIGHT, dress='#3d6f8a', style='bun', mood='calm')
            + text(960, 160, 'Für Piet &amp; Emmanuella', 70, '#d9a441') + cap('The Vanishing Half', 'Lernvideo für die Klausur'))
SC[1] = svg(sky('#e9dcc5', '#cbb79a') + f'<rect x="960" y="0" width="960" height="1080" fill="#f6f1ea"/>' + person(620, 330, 1.4, LIGHT, dress='#c0583c', style='long', mood='happy') + person(1300, 330, 1.4, LIGHT, dress='#a9c6d8', style='bun', mood='calm')
            + text(620, 120, 'DESIREE', 64, '#7a2e1c') + text(1300, 120, 'STELLA', 64, '#2a4a62') + cap('Gleiches Gesicht – zwei Leben'))
tl = [(1954, 'Flucht'), (1968, 'Teil 1 + 3'), (1978, 'Teil 2'), (1982, 'Teil 4'), (1986, 'Teil 6'), (1988, 'Teil 5')]
SC[2] = svg('<rect x="160" y="500" width="1600" height="10" fill="#d9a441"/>' + ''.join(
    f'<circle cx="{220+i*296}" cy="505" r="34" fill="#d9a441"/>' + text(220 + i*296, 420, y, 58) + text(220 + i*296, 610, t, 38, '#7fc8c0', 600) for i, (y, t) in enumerate(tl))
    + text(960, 230, 'Nicht chronologisch!', 80, '#f3ece2') + cap('Aufbau: 6 Teile', 'Zeitsprünge &amp; wechselnde Perspektiven'), '#1d1713')
SC[3] = svg(sky('#f2c27a', '#e7955b') + '<circle cx="1500" cy="300" r="110" fill="#fff3c4"/>' + ground('#5c6b3a', 720) + '<rect y="820" width="1920" height="70" fill="#4d7a86"/>'
            + house(500, 740, 1, '#f1e4c8') + house(1000, 740, 0.8, '#e9d4b0') + house(1380, 740, 0.9, '#f5ead6') + tree(220, 740) + tree(1750, 740, 1.1) + sign(760, 640, 'MALLARD') + cap('Mallard, Louisiana', 'Je heller die Haut, desto besser – colorism'))
SC[4] = svg(sky('#1c2440', '#0d1020') + '<circle cx="1500" cy="220" r="80" fill="#f4f0dc"/>' + ground('#22301e', 780) + house(900, 800, 1.6, '#8c7d68', '#4a2a20', '#f2d27a')
            + person(810, 560, 0.32, LIGHT, style='long', mood='sad') + person(990, 560, 0.32, LIGHT, style='bun', mood='sad') + cap('Kindheit in Mallard', 'Der Vater wird von weißen Männern ermordet'))
SC[5] = svg(sky('#f6d7a6', '#efb07a') + ground('#8a7a52', 700) + '<path d="M860 700 L1060 700 L1500 1080 L420 1080Z" fill="#b9a27a"/>' + sign(1450, 560, 'NEW ORLEANS', '#2f4f7d')
            + person(800, 470, 0.9, LIGHT, dress='#c0583c', style='long', mood='happy') + person(1060, 470, 0.9, LIGHT, dress='#3d6f8a', style='bun', mood='shock')
            + '<rect x="660" y="700" width="90" height="70" rx="8" fill="#6a3e22"/><rect x="1140" y="700" width="90" height="70" rx="8" fill="#6a3e22"/>' + cap('1954: Die Flucht', 'Mit 16 nach New Orleans'))
SC[6] = svg(sky('#d9d2c4', '#b9b0a0') + '<rect x="300" y="640" width="1320" height="40" fill="#6b4a2e"/><rect x="760" y="520" width="400" height="130" rx="16" fill="#333"/><rect x="800" y="420" width="320" height="120" fill="#fff"/>'
            + person(500, 300, 0.95, LIGHT, dress='#a9c6d8', style='bun') + person(1450, 300, 0.95, FAIR, '#8a5a2b', '#3a3f4a', 'short', suit=True)
            + text(500, 180, 'STELLA', 50, '#2a4a62') + text(1450, 180, 'BLAKE', 50, '#333') + cap('Stella passes as white', 'Job nur für Weiße – sie verschwindet'))
SC[7] = svg(sky('#9fb6c9', '#d6c7a8') + ground('#6c7a44', 760) + '<path d="M150 760 L150 560 L450 560 L450 760Z M200 560 Q300 380 400 560Z" fill="#e8e4da"/>' + text(300, 830, 'Washington', 40, '#fff', 600)
            + '<path d="M500 820 C900 760 1100 860 1800 800" stroke="#d9a441" stroke-width="10" stroke-dasharray="30 20" fill="none"/>' + sign(1650, 620, 'MALLARD')
            + person(1050, 400, 0.95, LIGHT, dress='#c0583c', style='long', mood='sad') + person(1250, 560, 0.55, DARK, dress='#e2c25a', style='afro') + cap('1968: Desiree kommt zurück', 'mit Tochter Jude'))
SC[8] = svg(sky('#f2c27a', '#e7a56b') + ground('#6c7a44', 760) + person(960, 480, 0.8, DARK, dress='#e2c25a', style='afro', mood='sad')
            + ''.join(person(x, 520, 0.6, LIGHT, '#5a3a22', c, 'short', 'shock') for x, c in [(380, '#7a8f5a'), (600, '#9a5a5a'), (1340, '#5a6a9a'), (1560, '#8a7a5a')]) + cap('Jude in Mallard', 'Gemobbt wegen ihrer dunklen Haut'))
SC[9] = svg(sky('#e3a86b', '#7a4a3a') + ground('#6b5a3a', 780) + '<g transform="translate(1250,780)"><rect x="-260" y="-150" width="520" height="110" rx="30" fill="#2f4f5f"/><path d="M-170 -150 L-120 -240 L120 -240 L170 -150Z" fill="#2f4f5f"/><path d="M-110 -150 L-80 -220 L90 -220 L120 -150Z" fill="#9fc3d0"/><circle cx="-160" cy="-30" r="50" fill="#222"/><circle cx="160" cy="-30" r="50" fill="#222"/></g>'
            + person(640, 440, 1.0, MID, dress='#6b5040', style='short', hat=True) + cap('Early Jones', 'Bounty hunter – findet Desiree, verrät sie nicht'))
SC[10] = svg(sky('#8fc3e8', '#cfe6f3') + '<rect y="640" width="1920" height="440" fill="#c4553d"/>' + ''.join(f'<rect y="{700+i*90}" width="1920" height="6" fill="#fff"/>' for i in range(4))
             + '<rect x="200" y="420" width="520" height="160" fill="#2f5d8a"/>' + text(460, 530, 'UCLA', 90, '#f2c94c') + person(1200, 360, 0.95, DARK, dress='#2f5d8a', style='afro', mood='happy') + cap('1978: Jude in Los Angeles', 'UCLA, Sportstipendium'))
SC[11] = svg(sky('#2a1838', '#120a1a') + '<path d="M300 0 L520 1080 L80 1080Z M1620 0 L1840 1080 L1400 1080Z" fill="#f2e3a0" opacity=".14"/>'
             + person(700, 400, 1.0, BROWN, dress='#3a4a5a', style='short', mood='happy') + person(1250, 400, 1.0, MID, '#e04a9a', '#9a3ad0', 'long', 'happy')
             + text(700, 250, 'REESE', 56, '#7fc8c0') + text(1250, 250, 'BARRY / BIANCA', 56, '#e04a9a') + cap('Reese &amp; Barry', 'Identität selbst wählen'))
SC[12] = svg(sky('#2b2140', '#5a3a50') + '<g fill="#f2d27a">' + ''.join(f'<circle cx="{x}" cy="{80+(x%5)*14}" r="9"/>' for x in range(100, 1900, 120)) + '</g>'
             + person(560, 420, 0.95, DARK, dress='#222', style='afro', mood='shock') + '<ellipse cx="560" cy="700" rx="160" ry="22" fill="#ccc"/>'
             + person(1300, 380, 1.0, LIGHT, '#3a2a1a', '#e8e0d0', 'bun') + '<circle cx="1300" cy="520" r="8" fill="#fff"/><path d="M1240 500 Q1300 560 1360 500" stroke="#fff" stroke-width="10" fill="none" stroke-dasharray="2 14" stroke-linecap="round"/>'
             + cap('Party in Beverly Hills', 'Jude sieht eine Frau wie ihre Mutter: Stella'))
SC[13] = svg(sky('#9ad0f0', '#e8f4fa') + ground('#7fa65a', 780) + house(960, 790, 2.0, '#fbf7ef', '#6f7a8a', '#9fc3d0') + palm(350, 790) + palm(1600, 790, 1.1) + cap('Brentwood, Los Angeles', 'Stella Sanders – weiß, reich, einsam'))
SC[14] = svg(sky('#9ad0f0', '#e8f4fa') + ground('#7fa65a', 780) + house(520, 790, 1.4, '#fbf7ef', '#6f7a8a') + house(1400, 790, 1.4, '#f0e6d8', '#8a5a4a')
             + person(1400, 560, 0.5, BROWN, dress='#d9a441', style='bun', mood='calm') + person(520, 560, 0.5, LIGHT, dress='#a9c6d8', style='bun', mood='sad') + cap('Die Walkers ziehen ein', 'Loretta wird Stellas einzige Freundin'))
SC[15] = svg('<rect x="260" y="140" width="1400" height="640" fill="#24443a" stroke="#6b4a2e" stroke-width="30"/>' + text(960, 330, 'x̄ = Σx / n', 110, '#f3ece2', 500, fam='DejaVu Serif') + text(960, 520, 'P(A∩B)', 100, '#f3ece2', 500, fam='DejaVu Serif')
             + person(1650, 560, 0.7, LIGHT, dress='#a9c6d8', style='bun', mood='happy') + cap('Stella studiert', 'Mathematik – später Dozentin'), '#3a2e24')
SC[16] = svg('<rect width="1920" height="1080" fill="#3a0d12"/><path d="M0 0 Q200 500 120 1080 L0 1080Z M1920 0 Q1720 500 1800 1080 L1920 1080Z" fill="#8a1c24"/><rect y="0" width="1920" height="120" fill="#a8262f"/>'
             + '<ellipse cx="960" cy="300" rx="400" ry="600" fill="#fff6c4" opacity=".12"/><rect y="820" width="1920" height="260" fill="#5a3a22"/>'
             + person(960, 400, 1.0, FAIR, '#f0cf6a', '#e05a7a', 'long', 'happy') + cap('1982: The Stage Door', 'Kennedy auf der Bühne'))
SC[17] = svg('<g transform="rotate(-5 960 460)"><rect x="560" y="120" width="800" height="700" fill="#f4efe4"/><rect x="600" y="160" width="720" height="540" fill="#c7b48f"/>'
             + person(820, 330, 0.75, LIGHT, dress='#c0583c', style='long', mood='happy') + person(1100, 330, 0.75, LIGHT, dress='#3d6f8a', style='bun', mood='happy') + '</g>'
             + cap('Das Foto der Zwillinge', '„Deine Mutter ist Schwarz.“'), '#2d241d')
SC[18] = svg(sky('#3a3a4a', '#1a1a24') + person(650, 400, 1.0, LIGHT, dress='#a9c6d8', style='bun', mood='calm') + person(1270, 400, 1.0, FAIR, '#f0cf6a', '#e05a7a', 'long', 'sad')
             + '<g transform="translate(960,330)"><rect x="-90" y="-70" width="180" height="140" fill="#f4efe4"/><rect x="-75" y="-55" width="150" height="100" fill="#c7b48f"/></g>' + cap('Stella lügt weiter', 'Kennedy bekommt nie die Wahrheit'))
SC[19] = svg('<rect x="420" y="140" width="1080" height="660" rx="40" fill="#1a1a1a"/><rect x="470" y="190" width="980" height="560" fill="#7fc8e8"/><rect x="470" y="600" width="980" height="150" fill="#e8d6a0"/>'
             + person(960, 330, 0.75, FAIR, '#f0cf6a', '#e05a7a', 'long', 'happy') + text(960, 270, 'PACIFIC COVE', 70, '#fff') + '<rect x="900" y="800" width="120" height="80" fill="#333"/>' + cap('1988: Kennedy wird Soap-Star', 'Sie spielt Rollen – wie ihre Mutter'), '#2d241d')
SC[20] = svg('<rect x="300" y="100" width="1320" height="740" fill="#e9dcb8"/><path d="M300 500 Q700 420 900 560 T1620 520" stroke="#6aa0c0" stroke-width="16" fill="none"/>'
             + text(960, 330, 'MALLARD', 90, '#7a3b2a') + '<path d="M700 260 L1220 360 M700 360 L1220 260" stroke="#c0283c" stroke-width="18"/>' + text(1200, 700, 'Palmetto', 60, '#333', 600)
             + cap('1986: Mallard ist verschwunden', 'Stella kehrt zurück'), '#2d241d')
SC[21] = svg(sky('#3b2a1e', '#14110f') + '<circle cx="960" cy="460" r="200" fill="none" stroke="#e6c35c" stroke-width="44"/><path d="M900 270 L960 200 L1020 270 L960 300Z" fill="#cfe8f5"/>' + cap('Der Ehering', 'Für Adeles Pflege – dann verschwindet Stella wieder'))
SC[22] = svg(sky('#b8b8c0', '#8a8a96') + ground('#5a6a40', 760) + '<path d="M860 760 L860 520 Q960 420 1060 520 L1060 760Z" fill="#9a9a9a"/><rect x="945" y="560" width="30" height="120" fill="#666"/><rect x="910" y="595" width="100" height="30" fill="#666"/>'
             + ''.join(f'<circle cx="{x}" cy="760" r="18" fill="{c}"/>' for x, c in [(880, '#e05a7a'), (920, '#fff'), (1000, '#f2c94c'), (1040, '#fff')]) + tree(400, 760) + tree(1550, 760) + cap('Adele stirbt', 'Kennedy sagt es Stella nicht'))
SC[23] = svg(sky('#f6c58a', '#e8925a') + '<circle cx="960" cy="420" r="140" fill="#fff0c0"/><rect y="560" width="1920" height="520" fill="#4d8a96"/>' + ''.join(f'<path d="M{x} {620+i*60} q40 -20 80 0" stroke="#bfe3ea" stroke-width="6" fill="none"/>' for i in range(6) for x in range(80 + (i % 2) * 60, 1900, 260))
             + '<g transform="translate(760,600)"><circle r="50" fill="' + DARK + '"/><circle r="56" cy="-10" fill="#1c120c" opacity=".9"/></g><g transform="translate(1160,600)"><circle r="50" fill="' + BROWN + '"/></g>' + cap('Das Ende im Fluss', 'Jude &amp; Reese – frei und sie selbst'))
SC[24] = SC[1].replace('Gleiches Gesicht – zwei Leben', 'Desiree vs. Stella')
SC[25] = svg(sky('#e9dcc5', '#cbb79a') + f'<rect x="960" y="0" width="960" height="1080" fill="#f6f1ea"/>' + person(620, 330, 1.4, DARK, dress='#2f5d8a', style='afro', mood='calm') + person(1300, 330, 1.4, FAIR, '#f0cf6a', '#e05a7a', 'long', 'happy')
             + text(620, 120, 'JUDE', 64, '#2a4a62') + text(1300, 120, 'KENNEDY', 64, '#a8262f') + cap('Jude vs. Kennedy', 'Cousinen – Gegenstücke'))
def fam():
    s = ''
    boxes = {'Adele': (960, 110), 'Leon †': (1330, 110), 'Desiree': (560, 380), 'Stella': (1360, 380), 'Sam': (180, 380), 'Early': (960, 560), 'Blake': (1740, 380), 'Jude': (560, 760), 'Reese': (180, 760), 'Kennedy': (1360, 760)}
    lines = [('Adele', 'Desiree'), ('Adele', 'Stella'), ('Desiree', 'Jude'), ('Stella', 'Kennedy')]
    for a, b in lines:
        (x1, y1), (x2, y2) = boxes[a], boxes[b]; s += f'<path d="M{x1} {y1+40} L{x1} {(y1+y2)/2} L{x2} {(y1+y2)/2} L{x2} {y2-40}" stroke="#d9a441" stroke-width="6" fill="none"/>'
    for a, b, d in [('Adele', 'Leon †', ''), ('Desiree', 'Sam', '6 10'), ('Stella', 'Blake', ''), ('Jude', 'Reese', ''), ('Desiree', 'Early', '')]:
        (x1, y1), (x2, y2) = boxes[a], boxes[b]; s += f'<path d="M{x1} {y1} L{x2} {y2}" stroke="#7fc8c0" stroke-width="6" stroke-dasharray="{d}"/>'
    for n, (x, y) in boxes.items():
        s += f'<rect x="{x-150}" y="{y-45}" width="300" height="90" rx="20" fill="#3b2a1e" stroke="#d9a441" stroke-width="3"/>' + text(x, y + 18, n, 48)
    return s
SC[26] = svg(fam() + cap('Wer gehört zu wem?', 'gelb = Eltern/Kind · türkis = Partner'), '#1d1713')
SC[27] = svg(''.join(card(140 + (i % 3) * 570, 110 + (i // 3) * 360, 500, 300, t, s) for i, (t, s) in enumerate([('IDENTITY', 'Wer bin ich?'), ('RACE &amp; PASSING', 'soziale Konstruktion'), ('COLORISM', 'Hierarchie nach Hautton'), ('FAMILY &amp; HOME', 'Herkunft'), ('GENDER', 'Reese'), ('MEMORY', 'Adeles Alzheimer')])) + cap('Die großen Themen'), '#1d1713')
SC[28] = svg('<rect x="950" y="200" width="20" height="560" fill="#d9a441"/><rect x="760" y="760" width="400" height="30" fill="#d9a441"/><path d="M500 330 L1420 230" stroke="#d9a441" stroke-width="16"/>'
             + '<path d="M500 330 L400 560 L600 560Z M1420 230 L1320 460 L1520 460Z" fill="none" stroke="#d9a441" stroke-width="6"/>' + card(330, 560, 340, 140, 'GEWINN', '', '#2f5d3a', '#fff') + card(1250, 460, 340, 140, 'PREIS', '', '#7a2e1c', '#fff') + cap('Passing: Gewinn oder Verlust?'), '#1d1713')
SC[29] = svg(''.join(card(100 + i * 352, 260, 320, 420, t, s) for i, (t, s) in enumerate([('MALLARD', 'helle Haut'), ('MAPS', 'Herkunft'), ('TWINS', 'Doppelgänger'), ('RING', 'Opfer'), ('RIVER', 'Freiheit')])) + cap('Wichtige Symbole'), '#1d1713')
SC[30] = svg('<g transform="rotate(-3 960 480)"><rect x="560" y="80" width="800" height="780" fill="#fbfaf5"/>' + ''.join(f'<rect x="640" y="{240+i*80}" width="{640-(i%3)*120}" height="14" fill="#c9c4b8"/>' for i in range(7))
             + text(960, 190, 'KLAUSUR – Englisch', 54, '#333') + '<path d="M1180 700 l40 40 l90 -110" stroke="#2f8a4a" stroke-width="20" fill="none"/></g>' + cap('Typische Klausurfragen'), '#2d241d')
SC[31] = svg(sky('#3b2a1e', '#14110f') + '<clipPath id="h"><rect x="0" y="0" width="960" height="1080"/></clipPath>' + person(960, 300, 1.6, LIGHT, dress='#a9c6d8', style='bun') + f'<rect x="960" y="0" width="960" height="880" fill="#14110f" opacity=".75"/>'
             + cap('The Vanishing Half', 'die verschwindende Hälfte · Viel Erfolg! Piet &amp; Emmanuella'))
