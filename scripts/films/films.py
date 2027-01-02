"""Every project film: what it is cut from, where the camera goes and what it says."""
from kit import *
F = {}
def film(name, end, cs, en, dark=(8, 13, 26)):
    def add(draw): F[name] = dict(end=end, draw=draw, txt=dict(cs=cs, en=en), dark=dark); return draw
    return add
def plain(name, end, cs, en, dark, **k): film(name, end, cs, en, dark)(app(**k))

b = boxes('sub'); plain('subscription-tracker', 12.6, [(.3,2.7,'Stačí screenshot platby'),(3.5,6.2,'Formulář předvyplní AI'),(8.7,12.2,'A hned vidím, co mi odchází')], [(.3,2.7,'A payment screenshot is enough'),(3.5,6.2,'AI fills in the form'),(8.7,12.2,'And I see where the money goes')], (8, 9, 12),
  src='sub', w=1280, bg=0x0B0D12, h=915, scr=[(0,'list'),(2.35,'imp_h'),(2.85,'dlg'),(6.1,'dlg_h'),(6.6,'list2'),(8.0,'over')],
  cam=[(0,0,420,240,2.1),(.5,2.2,930,190,2.75),(2.85,2.85,290,190,2.7),(3.3,5.7,290,470,2.7),(6.6,6.6,420,210,2.1),(8,8,400,160,2.5),(8.9,11.6,520,420,1.75)],
  cur=[(0,0,620,360),(1.2,2.3,*mid(b['imp'],.6,.6)),(2.85,2.85,330,120),(4.9,6,*mid(b['save'],.5,.6)),(6.9,7.8,*mid(b['ov'],.5,.6)),(8.6,9.8,820,300)], clicks=[2.75,6.5,7.9])

b = boxes('reels')
@film('github-reels', 12.8, [(.3,3.2,'Trending z GitHubu, seřazený podle šance zaujmout'),(4.6,7.4,'Model z něj napíše scénáře'),(9.0,12.4,'Stačí to natočit')], [(.3,3.2,'GitHub Trending, ranked by what could catch on'),(4.6,7.4,'A model turns it into scripts'),(9.0,12.4,'All that is left is filming')])
def reels(c, t, lang, b=b):
    c.clear(0xFF0D1117); y = b['c2'][1]
    with View(c, [(0,0,215,170,3.5),(.9,2.6,215,330,3.5),(2.9,3.7,215,130,3.5),(4.3,4.3,215,150,3.5),(5.0,7.0,215,y-60,3.5),(7.0,8.0,215,y+110,3.5),(8.4,12.0,215,y+420,3.5)], t) as v:
        put(c, img('shots/reels/' + ('repos' if t < 4.3 else 'reels') + '.png'), 0, 0, 430); touch(c, *mid(b['tab']), t, [4.15], 17)

for L in ('cs', 'en'): boxes('nx-' + L)
@film('nexus-grind', 13, [(.3,2.8,'Den na jedné obrazovce'),(3.7,5.1,'Odškrtnu návyk'),(8.9,12.6,'A za splněné věci mi roste sakura')], [(.3,2.8,'The whole day on one screen'),(3.7,5.1,'Tick off a habit'),(8.9,12.6,'And a sakura grows with every one')], (18, 8, 14))
def nexus(c, t, lang):
    b = boxes('nx-' + lang); app('nx-*', 1360, [(0,'home'),(3.5,'hab'),(5.35,'hab1'),(7.3,'hab2'),(8.4,'pet')],
      [(0,0,760,300,1.62),(.4,2.4,700,330,1.75),(2.4,3.3,500,300,1.75),(3.5,3.5,500,300,1.75),(3.9,4.9,600,460,2.0),(6.8,7.9,470,400,1.75),(8.4,8.4,440,300,2.0),(8.8,11.6,425,290,2.9)],
      [(0,0,720,430),(2.3,3.3,*mid(b['n2'],.5,.55)),(3.9,5,*mid(b['chk'],.5,.6)),(7,8.1,*mid(b['n5'],.5,.55)),(8.8,10,640,470)], [3.4,5.25,8.3], 0x140A12, 765)(c, t, lang)

@film('nexus-grind-mobile', 12, [(.3,3.0,'Návyky v kapse'),(4.3,6.8,'Jedno klepnutí a série drží'),(8.3,11.6,'A strom roste se mnou')], [(.3,3.0,'Habits in my pocket'),(4.3,6.8,'One tap keeps the streak'),(8.3,11.6,'And the tree grows with me')], (18, 8, 14))
def mobile(c, t, lang):
    c.clear(0xFF0B0609); s = 'h0' if t < 3.75 else 'h1' if t < 7.35 else 't'
    with View(c, [(0,0,201,150,2.5),(.5,1.9,201,300,2.9),(2.2,3.2,190,570,3.4),(4.1,5.2,201,190,2.9),(5.9,7.0,201,740,2.9),(7.35,7.35,201,160,2.9),(7.9,10.4,201,190,3.5)], t, top=False) as v:
        box(c, -9, -9, 420, 892, 64, 0xFF2B2A2F); box(c, -6, -6, 414, 886, 61, 0xFF000000)
        put(c, img(f'nm/{s}-{lang}.png'), 0, 0, 402, r=55)
        if s == 't': put(c, seq('tree-' + lang, (t - 7.35) % 3.9, 'jpg'), 0, 0, 402, src=(0, 400, 1206, 500)) if False else None
        if s == 't': f = seq('tree-' + lang, (t - 7.35) if t < 11.2 else 3.85, 'jpg'); put(c, f, 0, 400 / 3, 402, src=(0, 400, 1206, 420))
        touch(c, 146, 641, t, [3.65], 17); touch(c, 29, 812, t, [7.2], 17)

b = boxes('lol'); plain('lol-stats', 13.6, [(.3,2.6,'Moje ranked hry přes Riot API'),(4.6,7.4,'Tierlist podle toho, jak mi kdo jde'),(10.5,13.2,'A detail každého zápasu')], [(.3,2.6,'My ranked games, straight from the Riot API'),(4.6,7.4,'A tier list of how I really play'),(10.5,13.2,'And every match in detail')], (6, 9, 15),
  src='lol', w=1280, bg=0x0A0E14, scr=[(0,'start'),(2.3,'loading'),(3.3,'tier'),(6.55,'mid'),(8.6,'hist'),(10.1,'match')],
  cam=[(0,0,640,330,2.1),(.5,1.9,700,370,2.6),(2.3,2.3,460,170,2.1),(3.3,3.3,500,200,2.3),(3.7,5.4,330,450,3.1),(5.5,6.4,390,320,2.9),(6.7,7.4,360,400,2.9),(7.5,8.4,470,330,2.5),(8.9,9.7,540,420,2.3),(10.1,10.1,640,200,1.9),(10.5,13,640,290,2.15)],
  cur=[(0,0,560,520),(.9,2.1,*mid(b['load'],.55,.6)),(3.3,3.3,640,420),(5.5,6.4,*mid(b['mid'],.5,.6)),(7.5,8.4,*mid(b['ht'],.5,.6)),(8.9,9.8,640,372),(10.6,11.8,860,560)], clicks=[2.2,6.5,8.55,10.0])

@film('monster-watch', 11.4, [(.3,2.4,'Která plechovka je zrovna v akci?'),(3.4,6.6,'Všechny příchutě na jedné obrazovce'),(7.4,11,'Ceny z aktuálních letáků')], [(.3,2.4,'Which can is on sale right now?'),(3.4,6.6,'Every flavour on one screen'),(7.4,11,'Prices from this week\'s flyers')], (0, 0, 0))
def monster(c, t, lang):
    c.clear(0xFF000000)
    with View(c, [(0,0,500,440,1.7),(.2,2.5,500,455,2.1),(2.9,4.6,500,330,2.9),(5.0,7.2,500,560,2.9),(7.8,10.8,500,735,3.3)], t) as v: put(c, seq('mw', t + .35 if t < 2.7 else t + 2.5), 0, 0, 1000)

SQL = [(.4,'type','psql -h 127.0.0.1 -p 5439 -d sklep',1.3,'~ % '),(2.1,'out','psql (18.6, server 14.0 (sklep))\nType "help" for help.\n'),(2.2,'type','',.1),(3.0,'type','select count(*) from orders;',.9),(4.1,'out',' count(*) \n----------\n   100000\n(1 row)\n\nTime: 22.601 ms'),(4.2,'type','',.1),
  (5.0,'type','select * from orders where id = 73412;',1.1),(6.3,'out','  id   | item  |  city   | price \n-------+-------+---------+-------\n 73412 | Mléko | Ostrava | 179.0\n(1 row)\n\nTime: 0.083 ms'),(6.4,'type','',.1),
  (8.4,'type','select city, count(*), round(avg(price), 1) as avg_price from orders group by city order by count(*) desc;',1.4),(10,'out','  city   | count(*) | avg_price \n---------+----------+-----------\n Plzeň   |    16888 |     210.8\n Praha   |    16751 |     209.0\n Olomouc |    16727 |     208.8\n Brno    |    16588 |     209.1\n Ostrava |    16577 |     210.4\n Zlín    |    16469 |     211.2\n(6 rows)\n\nTime: 33.084 ms'),(10.1,'type','',.1)]
def drop(s): return [e for i, e in enumerate(s) if not (e[1] == 'type' and e[2] == '' and i + 1 < len(s))]   # the empty prompt gives way to what is typed into it
def shown(s, t): s = [e for e in s if t >= e[0]]; return drop(s)
@film('rust-sql-engine', 13.6, [(.4,3.0,'Obyčejný psql, ale databáze je moje'),(5.2,8.0,'Jeden řádek ze sta tisíc za 0,08 ms'),(10.3,13.2,'Od nuly v Rustu, bez jediné knihovny')], [(.4,3.0,'Plain psql, but the database is mine'),(5.2,8.0,'One row out of 100,000 in 0.08 ms'),(10.3,13.2,'From scratch in Rust, zero dependencies')], (10, 12, 18))
def sql(c, t, lang):
    with View(c, [(0,0,470,190,2.3),(1.6,2.9,480,230,2.2),(4.4,5.4,470,330,2.2),(6.2,7.2,450,410,2.5),(8.2,9.2,640,500,1.75),(10,12.6,600,560,1.85)], t):
        desk(c, a=0xFF3B2A22, b=0xFF1E2430); terminal(c, t, shown(SQL, t), 'psql', prompt='sklep=> ')

LOG = data('tiny-lm-train.txt').read().split('\n'); HEAD, ROWS = LOG[:5], LOG[5:]
OUT = data('tiny-lm-sample.txt').read().strip('\n')
LM = [(.3,'type','python train.py --tag base-strat',1.1,'(.venv) tiny-lm % '),(1.6,'out','\n'.join(HEAD))] + [(2.0 + i * .24, 'out', r) for i, r in enumerate(ROWS)] + [(5.6,'type','',.1),(6.2,'type','python sample.py --tag base-strat --prompt "struct "',1.3),(7.9,'out',OUT),(8.0,'type','',.1)]
@film('tiny-lm', 12.8, [(.3,2.6,'Jazykový model od nuly'),(2.9,5.9,'Hodina tréninku na mém vlastním kódu'),(8.6,12.4,'A pak zkouší psát jako já')], [(.3,2.6,'A language model from scratch'),(2.9,5.9,'An hour of training on my own code'),(8.6,12.4,'Then it tries to write like me')], (10, 12, 18))
def lm(c, t, lang):
    with View(c, [(0,0,470,190,2.3),(1.7,4.8,480,400,2.1),(5.6,6.6,520,520,2.1),(7.7,8.7,575,540,1.9),(8.7,12.6,560,570,1.95)], t):
        desk(c, a=0xFF1F3A3A, b=0xFF2B2640); terminal(c, t, shown(LM, t), 'tiny-lm', prompt='(.venv) tiny-lm % ')

GIT = [(0,'type','git log --oneline -12',.01),(0,'out',data('wisp-log.txt').read().strip()),(0,'type','',.1)]
@film('wisp', 12.4, [(.3,2.4,'Moji agenti bydlí v notchi'),(2.9,4.9,'Vidím živě, co dělají'),(5.4,7.6,'A bez mého kliknutí nic nespustí'),(9.0,11.8,'Když mají hotovo, slaví')], [(.3,2.4,'My agents live in the notch'),(2.9,4.9,'I watch them work, live'),(5.4,7.6,'Nothing runs until I click'),(9.0,11.8,'And when they finish, they celebrate')], (14, 14, 28))
def wisp(c, t, lang):
    with View(c, [(0,0,640,120,3.2),(1.4,2.4,520,160,2.3),(4.4,5.3,660,180,2.0),(7.0,8.2,450,160,2.9),(8.2,11.2,430,160,3.1),(11.4,12.2,620,120,2.6)], t, 1280):
        desk(c, menu='Terminal|Shell|Edit|View|Window|Help'); terminal(c, t, GIT, 'wisp', 760, 420, 260, 260, 'wisp % ')
        put(c, seq('wisp', t), 190, 0, 900); cursor(c, *follow([(0,0,760,330),(.6,1.45,650,16),(2.2,3.2,820,300),(5.1,6.35,190+782,152),(7,8,830,330)], t), 2.3, t, [6.5])

BUD = [(0,'type','ls',.01),(0,'out','AGENTS.md    README.md    index.html    package.json    src    src-tauri'),(0,'type','git status',.01),(0,'out','On branch main\nnothing to commit, working tree clean'),(0,'type','',.1)]
@film('wisp-buddy', 13.2, [(.5,2.9,'Bydlí mi na ploše'),(3.1,4.9,'A veze se na oknech'),(5.6,8.3,'Povídáme si přes Gemini'),(9.9,12.8,'Připomínky si pamatuje za mě')], [(.5,2.9,'He lives on my desktop'),(3.1,4.9,'And rides on my windows'),(5.6,8.3,'We chat through Gemini'),(9.9,12.8,'He keeps my reminders for me')], (14, 14, 28))
def buddy(c, t, lang):
    wx, wy = follow([(0,0,560,400),(3.3,4.5,400,455)], t); by = wy - 140 * .92; bx = wx + 250 - 55 * min(1, max(0, (t - 1.7) / 1.3))
    if t < .72: by -= 1300 * (.72 ** 2 - t ** 2)
    if 11.6 < t < 12.1: by -= 150 * (t - 11.6) * (12.1 - t) * 4 * 1.2
    with View(c, [(0,0,760,300,1.9),(.3,1.5,800,350,2.3),(3.2,4.5,640,400,2.1),(4.6,5.6,580,320,2.35),(8.4,9.6,590,325,2.5),(9.6,13,590,335,2.6)], t, 1280):
        desk(c, a=0xFF24505A, b=0xFF3A3560); terminal(c, t, BUD, 'wisp-buddy', 620, 380, wx, wy, 'wisp-buddy % '); put(c, seq('buddy', t), bx, by, 140)
        if t > 4.6: put(c, seq('chat-' + lang, t), bx + 70 - 150, by + 140 * .12 - 340, 300)
        cursor(c, *(lambda p: (p[0] + (wx - 560 if t > 3.2 else 0) * (t < 4.9), p[1] + (wy - 400 if t > 3.2 else 0) * (t < 4.9)))(follow([(0,0,960,600),(2.3,3.2,900,414),(4.9,4.9,740,469),(4.95,6,930,560)], t)), 2.3, t, [3.3])

b = boxes('wl'); K = [(0,'p0')] + [(1.5 + i * .17, f'p{i+1}') for i in range(6)] + [(3.3,'ph'),(3.75,'on'),(6.3,'away'),(8.0,'on2')] + [(9.15 + i * .2, f't{i}') for i in range(9)] + [(11,'td')]
plain('wisp-link', 13.2, [(.3,3.1,'Spáruju je jedním kódem'),(4.8,7.9,'Myš přejede rovnou na druhý počítač'),(9.5,12.8,'A soubory pošlu napřímo')], [(.3,3.1,'One code pairs them'),(4.8,7.9,'The mouse crosses to the other computer'),(9.5,12.8,'And files go straight across')], (12, 20, 18),
  src='wl', w=620, bg=0x101A18, h=None, scr=K, cam=[(0,0,310,190,2.9),(.5,1.8,310,240,3.2),(3.75,3.75,310,175,2.9),(4.3,5.6,310,172,3.15),(8.2,8.9,310,300,3.15),(9.2,10.2,310,390,3.15),(10.2,13,310,410,3.2)],
  cur=[(0,0,250,330),(.5,1.2,190,310),(2.6,3.3,*mid(b['pair'],.5,.6)),(4.2,4.9,430,250),(5.4,6.3,690,205),(7.3,8.0,690,205),(8,8.9,*mid(b['files'],.55,.6)),(9.6,10.6,420,560)], clicks=[3.65,9.05])

b = boxes('ws'); plain('wisp-studio', 13.4, [(.3,2.7,'Videa čekají na moje slovo'),(4.2,7.0,'Název a popisek navrhne Claude'),(10,13,'A tady vidím, co fungovalo')], [(.3,2.7,'Videos wait for my word'),(4.2,7.0,'Claude suggests the title and caption'),(10,13,'And here I see what worked')], (10, 11, 15),
  src='ws', w=1440, bg=0x0E0F13, h=810, scr=[(0,'list'),(2.3,'list_h'),(2.9,'open'),(7.2,'ok_h'),(7.75,'next'),(9.3,'over')],
  cam=[(0,0,620,330,1.7),(.4,2.0,480,300,2.2),(2.9,2.9,1180,260,2.2),(3.5,5.2,1190,690,2.7),(6.0,7.0,1180,500,2.7),(7.75,7.75,900,420,1.75),(9.3,9.3,830,240,1.62),(9.9,12.8,808,290,1.68)],
  cur=[(0,0,700,560),(1.1,2.2,*mid(b['c0'],.5,.5)),(3.4,4.4,1330,690),(6.0,7.1,*mid(b['ok'],.5,.6)),(8.1,9.1,*mid(b['ov'],.5,.6)),(9.9,11,900,560)], clicks=[2.8,7.65,9.2])

@film('kick-clips', 12.4, [(.3,3.2,'V chatu někdo napíše !clip'),(4.3,6.6,'Za pár minut je z toho video s titulky'),(8.8,12,'Ven půjde, až ho schválím')], [(.3,3.2,'Someone types !clip in the chat'),(4.3,6.6,'Minutes later it is a captioned short'),(8.8,12,'It goes out once I approve it')], (0, 0, 0))
def kick(c, t, lang):
    c.clear(0xFF000000); b = boxes('ws')
    if t < 6.9:
        p = ease((t - 3.5) / .8); w = W + (608 - W) * p; h = w * 9 / 16; x, y = (W - w) / 2, (H - h) / 2; z = 1 + .05 * min(1, t / 3.5) * (1 - p)
        if p > 0: f = seq('clip', 4.0 + t - 3.5, 'jpg'); put(c, f, (W - 607.5) / 2, 0, 607.5, o=ease((p - .55) / .45))
        if p < 1: c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2); put(c, seq('raw', t, 'jpg'), x, y, w, o=1 - ease((p - .8) / .2)); c.restore()
    else:
        app('ws', 1440, [(0,'list'),(9.3,'list_h'),(9.9,'open'),(11.2,'ok_h')], [(0,0,560,320,1.9),(7.2,9.0,470,310,2.3),(9.9,9.9,1190,300,2.0),(10.1,11.2,1190,360,2.5)], [(0,0,760,560),(7.9,9.2,*mid(b['c0'],.5,.5)),(10.0,11.1,*mid(b['ok'],.5,.6))], [9.8,11.6], 0x0E0F13, 810)(c, t, lang)

b = boxes('tg'); M1, M2 = b['m1'][1], b['m2'][1]
@film('automation', 12.6, [(.4,3.0,'Agenti pracují v noci, ráno mi napíšou'),(4.5,7.0,'Jedno klepnutí a nabídka je na boardu'),(8.9,12.2,'Bez mého svolení se nic nezmění')], [(.4,3.0,'Agents work at night and write to me by morning'),(4.5,7.0,'One tap puts a job on my board'),(8.9,12.2,'Nothing changes until I say so')], (10, 18, 27))
def tg(c, t, lang, b=b):
    c.clear(0xFF0E1621); k = 3.1; p1, p2 = ease((t - 1.3) / .35), ease((t - 7.0) / .35)
    with View(c, [(0,0,262,85,k),(1.3,2.2,262,M1+95,k),(3.0,4.0,262,M1+150,3.5),(6.9,7.8,262,M2+80,k),(8.2,9.4,262,M2+125,3.4)], t, top=False) as v:
        im = img('shots/tg/' + ('b' if t > 4.35 else 'a') + '.png'); cut = (M1 - 6) * 4; put(c, im, 0, 0, 620, src=(0, 0, 2480, cut))
        e = (M2 - 6) * 4; n = img('shots/tg/' + ('d' if t > 10.1 else 'c') + '.png')
        if p1 > 0: put(c, im, 0, M1 - 6 + 26 * (1 - p1), 620, src=(0, cut, 2480, min(im.height(), e) - cut), o=p1)
        if p2 > 0: put(c, n, 0, M2 - 6 + 26 * (1 - p2), 620, src=(0, e, 2480, n.height() - e), o=p2)
        touch(c, *mid(b['add'],.55), t, [4.25], 17); touch(c, *mid(b['mv'],.55), t, [10.0], 17)
