"""Builds the six pages, style.css and site.js in site/. Run: python3 source/build.py"""
import html,json,shutil
from pathlib import Path
from urllib.parse import quote
SRC=Path(__file__).resolve().parent;O=SRC.parent/'site'
svgs=open(SRC/'svgs.txt',encoding='utf-8').read().split('\n@@\n')
e=lambda s:html.escape(s,quote=True)
MAIL='jetty@leap-apex.com'
def m(sub):return f'mailto:{MAIL}?subject={quote(sub)}'
# Figures come from site/stats.json, which the monthly update replaces. This script only reads it.
STATS=json.loads((O/'stats.json').read_text(encoding='utf-8'))
TITLES,MARKETS=STATS['titles'],STATS['markets']
def page(lang,kind,title,desc,img,wh,nav,body,form):
    zh=lang=='zh'
    f={'en':{'entry':'index.html','home':'rights.html','fit':'interiors.html'},'zh':{'entry':'zh.html','home':'rights-zh.html','fit':'interiors-zh.html'}}
    url=lambda l:'https://leap-apex.com/'+('' if f[l][kind]=='index.html' else f[l][kind])
    other='en' if zh else 'zh'
    sw=f'<a class="lang" href="{f[other][kind]}" lang="{"en" if zh else "zh-Hans"}" hreflang="{"en" if zh else "zh-Hans"}">{"English" if zh else "中文"}</a>'
    fonts='' if zh else '''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
'''
    F=form
    T=(lambda a,b:b if zh else a)
    tabs='' if kind=='entry' else f'<div class="switch"><div class="wrap" role="navigation" aria-label="{T("Services","业务")}">'+''.join(f'<a href="{f[lang][k]}"{" aria-current="+chr(34)+"page"+chr(34) if k==kind else ""}>{t}</a>' for k,t in (('home',T('Digital rights','数字版权')),('fit',T('Interiors','室内设计'))))+'</div></div>\n'
    links='\n      '.join(f'<a{" class="+chr(34)+c+chr(34) if c else ""} href="{h}">{t}</a>' for t,h,c in nav)
    return f'''<!DOCTYPE html>
<html lang="{'zh-Hans' if zh else 'en'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url(lang)}">
<link rel="alternate" hreflang="en" href="{url('en')}">
<link rel="alternate" hreflang="zh-Hans" href="{url('zh')}">
<link rel="alternate" hreflang="x-default" href="{url('en')}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="LEAP APEX">
<meta property="og:locale" content="{'zh_CN' if zh else 'en_US'}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url(lang)}">
<meta property="og:image" content="https://leap-apex.com/{img}">
<meta property="og:image:width" content="{wh[0]}">
<meta property="og:image:height" content="{wh[1]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
{fonts}<link rel="stylesheet" href="style.css">
</head>
<body>

{tabs}<header>
  <div class="wrap">
    <a class="logo" href="{f[lang]['entry']}" aria-label="LEAP APEX"><img class="lockup" src="logo.svg" alt="LEAP APEX" width="163" height="48"><small lang="zh-Hans">越极有限公司</small></a>
    <nav id="links" aria-label="{T('Sections','页面导航')}">
      {links}
    </nav>
    {sw}
    <button type="button" class="menu" aria-expanded="false" aria-controls="links">{T('Menu','菜单')} ☰</button>
  </div>
</header>

<main>
{body}
</main>

<footer>
  <div class="wrap">
    <p><img src="logo.svg" alt="LEAP APEX" width="170" height="50"><b>LEAP APEX LIMITED · <span lang="zh-Hans">越极有限公司</span></b>{T('Incorporated in Hong Kong · Registration No.','香港注册公司 · 注册编号')} 77629835<br>© 2026 LEAP APEX LIMITED</p>
    <p><b>{T('Hong Kong','香港')}</b>Room A, 12/F, ZJ 300, 300 Lockhart Road<br>Wan Chai, Hong Kong</p>
    <p><b>{T('Vietnam','越南')}</b>Thai Ha, Dong Da Ward, Hanoi<br>Saigon Ward, Ho Chi Minh City</p>
  </div>
</footer>

<dialog class="sheet" aria-labelledby="subject" id="enquiry">
<form id="request"><button type="button" class="close" aria-label="{T('Close','关闭')}">×</button>
<p class="eyebrow">LEAP APEX · {T('Enquiry','咨询')}</p><h2 id="subject"></h2>
<label><span>{F[0]}</span><input name="title" maxlength="120"></label>
<label><span>{F[1]}</span><input name="market" placeholder="{F[2]}" maxlength="100"></label>
<label><span>{F[3]}</span><select name="medium">{''.join(f'<option>{o}</option>' for o in F[4])}</select></label>
<label><span>{T('Message','留言')}</span><textarea name="message" maxlength="600" rows="3" placeholder="{F[5]}"></textarea></label>
<button type="submit">{T('Open email app','打开邮件应用')} ↗</button> <button class="secondary" type="button" id="copy">{T('Copy draft','复制草稿')}</button>
<small role="status" id="status">{T(f'Review and send it in your email app, or copy the draft and send it to {MAIL}.',f'请在邮件应用中确认并发送，也可复制草稿发送至 {MAIL}。')}</small>
<textarea id="fallback" readonly aria-label="{T('Email draft','邮件草稿')}"></textarea></form></dialog>
{'<dialog id="photo"><button type="button" aria-label="'+T('Close image','关闭图片')+'">×</button><p></p><div></div></dialog>' if kind=='fit' else ''}
<script src="site.js"></script>
</body>
</html>
'''
# Each code in site/qr-*.svg holds the same link as its entry here
CHAT=[('WhatsApp','whatsapp','https://wa.me/84981158990'),('WeChat','wechat','https://u.wechat.com/kNdC2KcULecSabegz2mopZc?s=4')]
EDU={'en':[('MBA','University of Nice Sophia Antipolis, France'),('Master’s in Publishing and Media','Academy of Journalism and Communication, Vietnam'),('Doctoral researcher','Publishing Studies')],
     'zh':[('MBA','法国尼斯大学（Nice Sophia Antipolis）'),('出版传媒硕士','越南报刊与宣传学院'),('博士研究生','出版学')]}
def person(l,role,edu=()):
    codes=''.join(f'<li><a href="{u}"><img src="qr-{f}.svg" width="96" height="96" loading="lazy" alt="{n} QR">{'微信' if l=='zh' and f=='wechat' else n}</a></li>' for n,f,u in (CHAT[::-1] if l=='zh' else CHAT))
    rows=edu and '<dl class="edu">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in edu)+'</dl>'
    return f'<div class="person direct"><h3>Jetty Nguyen <span lang="zh-Hans">· 小阮</span></h3><p>{role}</p>{rows or ""}<a href="mailto:{MAIL}">{MAIL}</a><ul class="chat">{codes}</ul></div>'
def contact(l,h,p,b,sub,role,edu=()):return f'''<section class="band contact" id="contact"><div class="wrap">
  <div><h2>{h}</h2><p class="say">{p}</p><div class="acts"><a href="{m(sub)}">{b} ↗</a></div></div>
  {person(l,role,edu)}
</div></section>'''
COL=['#a3382b','#165757','#e6c2ce','#211f38','#eaca8c','#24598f']

def home(l):
    T=lambda a,b:b if l=='zh' else a
    cols=T([('Asian Mystery','Crime fiction from China, Japan and Korea'),('Chinese Web Novel','Serial fiction from leading platforms'),('Korean Healing Fiction','Warm, gentle bestsellers'),('Asian Horror Audio','Supernatural stories suited to audio'),('Asian Culture','History, poetry and ideas'),('Korean Learning','Language study and learning comics')],
      [('亚洲悬疑','中日韩推理与犯罪小说'),('中国网络小说','头部平台的连载作品'),('韩国治愈小说','温暖细腻的畅销之作'),('亚洲惊悚有声','适合有声改编的灵异故事'),('亚洲文化','历史、诗词与思想'),('韩语学习','语言教材与学习漫画')])
    tail=T(' — title list',' — 书单')
    covers='\n'.join(f'''    <article><a class="sleeve" href="{m(n+tail)}"><div class="cv{' dark' if c in('#e6c2ce','#eaca8c') else ''}" style="--c:{c}">{s}<span>{n}</span></div><p>{d}</p><b class="ask">{T('Request shortlist','索取书单')} ↗</b></a></article>''' for (n,d),c,s in zip(cols,COL,svgs))
    d=lambda k,v:f'<span data-stat="{k}">{v}</span>'
    why=T([('Rights checked first','We confirm existing editions and availability before we offer a title.'),
       ('Vietnam from the inside',f'We track {d("markets",MARKETS)} source markets and match titles to buyers in Vietnam.'),
       ('Paid when you are','As your non-exclusive agent, we charge nothing upfront and earn a fee only when a deal closes.'),
       ('Clear terms in writing','Advance, royalty, territory and term. No AI narration or training without your written consent.')],
      [('先核查，再推介','推介前，先确认已有版本与可授权情况。'),
       ('深耕越南市场',f'跟踪 {d("markets",MARKETS)} 个来源市场，为作品匹配越南买家。'),
       ('成交后才收费','担任非独家代理时，无前期费用，成交后才收取佣金。'),
       ('条款清晰，书面为准','预付金、版税、地区与期限逐项列明。未经书面同意，不得用于 AI 朗读或训练。')])
    doors=[('holders',T('Rights holders','版权方'),T('Choose how we work for you: non-exclusive agent, regional representative or master licensee.','合作方式由您选择：非独家代理、区域代表或总授权。'),T('Submit your titles','提交作品'),T('Digital rights protection','数字版权保护'),T('Ask about rights protection','咨询版权保护')),
      ('buyers',T('Rights buyers','版权买方'),T('Tell us the genre and format. Read a summary of each title, then get an offer.','告诉我们题材与格式，先看作品简介，再取得报价。'),T('Request rights','申请授权'),T('Request a summary','索取作品简介'),T('Request a summary','索取作品简介')),
      ('research',T('Market research','市场研究'),T('Vietnam market reports, title and list validation, and buyer mapping.','越南市场报告、书目评估与买家匹配。'),T('Request market research','申请市场研究'),'','')]
    steps=T(['Enquiry','Rights check','Offer','Production','Release'],['咨询','版权核查','报价','制作','上线'])
    body=f'''<section class="hero band" id="top"><div class="wrap">
  <div class="copy">
    <p class="eyebrow">{T('Hong Kong &amp; Vietnam · Worldwide','香港与越南 · 面向全球')}</p>
    <h1>{T('Asian stories.','亚洲故事，')}<br><em>{T('New audiences.','遇见新读者。')}</em></h1>
    <p class="lead">{T('We license ebooks, audiobooks and web novels for publishers and platforms in Vietnam and beyond.','我们为越南及海外的出版社与平台，引进和授权电子书、有声书与网络小说。')}</p>
    <div class="btns"><a class="btn g" href="#collections">{T('Explore collections','浏览合集')} ↓</a><a class="btn o" href="{m(T('Submit your titles','提交作品'))}">{T('Offer your titles','提交作品')} ↗</a></div>
  </div>
  <div class="art"><img src="book.jpg" width="1536" height="1024" alt="{T('A golden river winds between moonlit mountains rising from an open book','翻开的书中，金色河流蜿蜒于月下群山之间')}"></div>
</div></section>
<div class="stats"><div class="wrap">
  <div><b data-stat="titles">{TITLES}</b><span>{T('titles on our watch list','部作品列入关注书单')}</span></div>
  <div><b data-stat="markets">{MARKETS}</b><span>{T('source markets tracked','个来源市场')}</span></div>
  <div><b>6</b><span>{T('collections to explore','个精选合集')}</span></div>
  <div><b>{T('Worldwide','全球')}</b><span>{T('we work with partners around the world, in English, Chinese and Vietnamese','与世界各地伙伴合作，中、英、越三语沟通')}</span></div>
</div></div>

<section class="band shelfband" id="collections"><div class="wrap">
  <div class="head"><h2>{T('Explore the collections','精选合集')}</h2><p class="lead">{T('Pick one and we will send a shortlist with rights checked for your market.','选择一个合集，我们将按您的市场核查版权，并发送书单。')}</p></div>
  <div class="cols">
{covers}
  </div>
</div></section>

<section class="band" id="why"><div class="wrap">
  <h2>{T('Why work with us','为什么与我们合作')}</h2>
  <div class="why">{''.join(f'<article><h3>{a}</h3><p>{b}</p></article>' for a,b in why)}</div>
</div></section>

<section class="band how" id="services"><div class="wrap">
  <h2>{T('How we can help','我们能为您做什么')}</h2>
  <div class="trio">{''.join(f'<article id="{i}"><h3>{h}</h3><p>{p}</p><a class="btn g" href="{m(a)}">{a} ↗</a>'+(f'<a class="more" href="{m(b)}">{c} ↗</a>' if b else '')+'</article>' for i,h,p,a,b,c in doors)}</div>
  <ol class="steps slim" aria-label="{T('From enquiry to release','从咨询到上线')}">{''.join(f'<li><h3>{a}</h3></li>' for a in steps)}</ol>
</div></section>

{contact(l,T('What are you looking for?','您在寻找什么？'),T('Tell us the title, territory, language and format. We reply in English, Chinese or Vietnamese.','请告知作品、地区、语言与格式。我们以中文、英文或越南文回复。'),T('Start an enquiry','发起咨询'),T('Digital rights enquiry','数字版权咨询'),T('Director, Rights &amp; Partnerships','版权与合作总监'),EDU[l])}'''
    nav=T([('Collections','#collections',''),('Why us','#why',''),('Services','#services',''),('Get in touch','#contact','cta')],[('合集','#collections',''),('合作优势','#why',''),('服务','#services',''),('联系我们','#contact','cta')])
    form=T(('Title, author or collection','Target territory and language','e.g. Vietnam · Vietnamese','Format',['To be discussed','Ebook','Audiobook','Web novel','Multiple formats'],'Tell us about your list, audience or timeline.'),('作品、作者或合集','目标地区与语言','例如：越南 · 越南文','格式',['待商议','电子书','有声书','网络小说','多种格式'],'请介绍您的书目、受众或时间安排。'))
    return page(l,'home',T('LEAP APEX | Asian Digital Rights & Vietnam Market Research','LEAP APEX 越极 | 亚洲数字版权与越南市场研究'),T('LEAP APEX LIMITED licenses ebook, audiobook and web novel rights across Asian and English-language markets, with Vietnam as its focus.','越极有限公司从事亚洲及英语市场的电子书、有声书与网络小说版权授权，以越南为核心市场。'),'book.jpg',(1536,1024),nav,body,form)

ICON={ # simple line icons, 48x48
'plan':'<path d="M7 7h34v34H7zM7 22h14M27 22h14M24 7v9M24 28v13M30 34l8-8"/>',
'mep':'<path d="M27 5L13 26h10l-3 17 15-22H24z"/>',
'part':'<path d="M6 8h36M6 8v32M42 8v32M18 8v32M30 8v32M6 40h36"/>',
'wall':'<path d="M6 10h36v28H6zM6 19h36M6 29h36M18 10v9M30 10v9M12 19v10M24 19v10M36 19v10M18 29v9M30 29v9"/>',
'join':'<path d="M8 8h32v32H8zM8 19h32M8 30h32M21 14h6M21 25h6M21 35h6"/>',
'light':'<path d="M24 4v14M12 30a12 12 0 0 1 24 0zM19 36h10M24 41v3M9 38l-3 3M39 38l3 3"/>',
'count':'<path d="M4 16h40v6H4zM8 22v20h32V22M8 32h32M16 16V9h8v7"/>',
'hard':'<path d="M10 10h28v28H10zM17 24h14M17 21v6M31 21v6M15 15h.1M33 15h.1M15 33h.1M33 33h.1"/>'}
def fit(l):
    T=lambda a,b:b if l=='zh' else a
    scope=[('plan',*T(('Interior design','Layout, materials, lighting and drawings, before work starts'),('室内设计','施工前完成布局、材料、灯光与图纸'))),
     ('part',*T(('Partitions &amp; ceilings','Timber slats, glass partitions and ceiling coordination'),('隔断与天花','木格栅、玻璃隔断与天花协调'))),
     ('wall',*T(('Wall &amp; floor finishes','Tiling, stone and wall finishes'),('墙地面饰面','瓷砖、石材与墙面饰面'))),
     ('join',*T(('Built-in furniture','Shelving, wardrobes, cabinets and storage'),('定制家具','书架、衣柜、橱柜与收纳'))),
     ('light',*T(('Lighting','Pendants, concealed light and fixture placement'),('灯光','吊灯、隐藏灯带与灯位布置'))),
     ('count',*T(('Counters &amp; reception desks','Bar counters, café service areas and front desks'),('吧台与前台','吧台、咖啡操作区与接待台'))),
     ('hard',*T(('Hardware &amp; final finishing','Handles, edges, alignment and touch-ups'),('五金与收尾','拉手、收边、对缝与修补'))),
     ('mep',*T(('Electrical, plumbing &amp; air conditioning','Planned in the design and built as part of a full renovation'),('水电与空调','在设计阶段统一规划，随整体改造一并施工')))]
    pf=[('home.jpg',728,509,*T(('Living room concept','A warm living room','Integrated shelving, a pale stone table and full-height curtains.','Residential fit-out enquiry'),('客厅概念','温暖的客厅','嵌入式书架、浅色石材茶几与落地窗帘。','住宅装修咨询')),['#4b2f20','#d9cdb9','#cbb594','#8a6a3c'],T(['Dark timber','Linen','Pale stone','Bronze'],['深色木材','亚麻','浅色石材','古铜'])),
     ('office.jpg',802,509,*T(('Reception concept','A sculpted reception desk','A curved stone counter, with timber slats leading to the meeting rooms.','Workplace fit-out enquiry'),('前台概念','雕塑感前台','弧形石材前台，木格栅引向会议室。','办公空间装修咨询')),['#6b4128','#c9b596','#b9c4c4','#8b8378'],T(['Timber slats','Carved stone','Glass','Polished floor'],['木格栅','雕刻石材','玻璃','抛光地面'])),
     ('cafe.jpg',765,510,*T(('Café concept','A courtyard café','A green-tiled counter under low pendants, with quiet tables by the courtyard.','Hospitality fit-out enquiry'),('咖啡馆概念','庭院咖啡馆','绿色瓷砖吧台配低垂吊灯，庭院旁设安静座位。','餐饮空间装修咨询')),['#1f4a38','#c67c2c','#4a2c1b','#c9a271'],T(['Green tile','Amber glass','Dark timber','Cane'],['绿色瓷砖','琥珀玻璃','深色木材','藤编'])),
     ('detail.jpg',765,510,*T(('Joinery concept','Oak, brass and stone','A recessed brass pull, flush with the drawer and aligned to the stone edge.','Joinery fit-out enquiry'),('木作概念','橡木、黄铜与石材','嵌入式黄铜拉手与抽屉齐平，并与石材边缘对齐。','木作定制咨询')),['#8a5a33','#c39a4a','#e3dfd8','#5a3820'],T(['Oak','Brass','Marble','Oiled edge'],['橡木','黄铜','大理石','上油木边'])),
     ('homestay.jpg',1500,1000,*T(('Homestay concept','A courtyard homestay suite','A low timber bed with concealed light, opening to a planted courtyard.','Homestay fit-out enquiry'),('民宿概念','庭院民宿套房','低矮木床配隐藏灯带，推门即见绿植庭院。','民宿装修咨询')),['#4a2a1a','#d8cbb8','#cdb48f','#31452f'],T(['Dark timber','Linen','Warm stone','Green tile'],['深色木材','亚麻','暖色石材','绿色瓷砖']))]
    gal='\n'.join(f'''    <article><button class="tile" type="button" aria-label="{T('Enlarge','放大')} {t}"><img src="{i}" width="{w}" height="{h}" loading="lazy" alt="{t}"><span aria-hidden="true">＋</span></button>
      <div class="sw">{''.join(f'<span><i style="background:{c}"></i>{n}</span>' for c,n in zip(cs,ns))}</div>
      <div class="tagline">{k}</div><h3>{t}</h3><p>{d}</p>
      <a href="{m(sub)}">{T('Discuss a similar space','咨询类似空间')} ↗</a></article>''' for i,w,h,k,t,d,sub,cs,ns in pf)
    bes=T([('Design it your way','Sketch your own piece with our designer: size, shape and details.'),('Choose materials by hand','Compare timber, stone, leather, fabric and metal in person.'),('Visit the workshops','Join us in Foshan, near Guangzhou, to see how furniture is made.'),('Exclusive to you','Place a private order, made from your own design.')],
     [('按您的想法设计','与设计师一起绘制专属家具，确定尺寸、造型与细节。'),('亲手挑选材料','现场比较木材、石材、皮革、布料与金属。'),('参观工厂','与我们同行，前往广州附近的佛山，了解家具制作过程。'),('专属定制','依您的设计下单，单独制作。')])
    refs=[('ref-lounge.jpg',1400,934,'wide',T('Hotel lounge, Hangzhou','杭州酒店休息厅')),
     ('ref-library.jpg',800,1200,'',T('Library table, Hangzhou','杭州酒店书吧')),
     ('ref-corner.jpg',800,1200,'',T('Lounge corner, Hangzhou','杭州酒店休闲角')),
     ('ref-window.jpg',800,1200,'',T('Window seats, Hangzhou','杭州酒店窗边座位')),
     ('ref-cafe.jpg',800,1200,'',T('Plant-filled café, Nanjing','南京绿植咖啡馆'))]
    steps=T([('Site survey','Site notes, access and measurements.'),('Design','Drawings, materials, lighting and services.'),('Scope &amp; estimate','Work items, budget and schedule.'),('Fit-out','Every change confirmed before work.'),('Handover','A walkthrough and a list of open items.')],
     [('现场勘测','记录尺寸、进场条件与现状。'),('设计','图纸、选材、灯光与水电空调。'),('范围与估价','施工项目、预算与工期。'),('施工','每项变更先确认后施工。'),('交付','共同验收，列明待完善事项。')])
    faq=T([('Do you handle the whole renovation?','In Vietnam, yes. We design first, then carry out the full renovation. Elsewhere, we provide the design, bespoke furniture and construction advice. Electrical, plumbing and air conditioning are planned in the design, so they are not added late.'),('Can part of the space stay open during the work?','Tell us before the survey. We review which areas must keep operating and plan the schedule around them.'),('What if I change my mind during the work?','We confirm each change with you before going ahead.'),('Which languages do you work in?','English, Chinese and Vietnamese.'),('Do you also advise on development and construction?','Yes. A separate team advises investors, landowners, lenders and manufacturers in Vietnam and abroad, from feasibility study to delivery. Its core members previously held management roles at Country Garden (HKEX: 2007). Projects they worked on there were developed by Country Garden. They are not LEAP APEX contracts or an endorsement.')],
     [('可以承接整体改造吗？','在越南可以：我们先设计，再完成整体改造。在其他地区，我们提供设计、定制家具与建设咨询。水电与空调在设计阶段一并规划，避免后期追加。'),('施工期间能否保持部分区域运营？','请在勘测前告知。我们会确认需保持运营的区域，并据此安排工期。'),('施工中想改方案怎么办？','每项变更都会先与您确认，再施工。'),('可以用哪些语言沟通？','中文、英文与越南文。'),('是否提供开发与建设咨询？','提供。另设专门团队，为越南及海外的投资者、土地方、贷款机构与制造企业提供从可行性研究到交付的咨询。核心成员曾在碧桂园（HKEX: 2007）担任管理职务；其当时参与的项目由碧桂园开发，并非 LEAP APEX 的合同项目，也不代表碧桂园的认可。')])
    where=T([('In Vietnam','Design, full renovation, bespoke furniture and construction advice.'),('Worldwide','Design, bespoke furniture and construction advice.')],
     [('在越南','设计、整体改造、定制家具与建设咨询。'),('面向全球','设计、定制家具与建设咨询。')])
    body=f'''<section class="band space" id="top"><div class="wrap">
  <div><p class="eyebrow">{T('Hong Kong &amp; Vietnam · Worldwide','香港与越南 · 面向全球')}</p><h1>{T('Interior design','室内设计')}<br><em>{T('&amp; renovation.','与改造施工')}</em></h1>
    <p class="lead">{T('We design homes, offices, cafés and homestays worldwide. In Vietnam, we also build them, from site survey to final walkthrough.','面向全球，设计住宅、办公室、咖啡馆与民宿。在越南，我们还负责施工，从现场勘测到最终验收。')}</p>
    <div class="btns"><a class="btn" href="{m(T('Interior renovation brief','室内装修需求'))}">{T('Discuss a project','洽谈项目')} ↗</a><a class="btn o" href="#portfolio">{T('View concepts','查看概念方案')} ↓</a></div></div>
  <figure><img src="home.jpg" width="728" height="509" alt="{T('Sunlit apartment with custom timber shelving','阳光公寓与定制木质书架')}"><figcaption>{T('Living room concept','客厅概念')}</figcaption></figure>
</div></section>

<section class="band" id="scope"><div class="wrap">
  <h2>{T('What we design and build','设计与施工范围')}</h2>
  <p class="lead">{T('One package, planned from the first drawing.','从第一张图纸开始，整体规划，全案落地。')}</p>
  <div class="scope">{''.join(f'<article><svg viewBox="0 0 48 48" aria-hidden="true">{ICON[k]}</svg><h3>{a}</h3><p>{b}</p></article>' for k,a,b in scope)}</div>
  <div class="where">{''.join(f'<article><h3>{a}</h3><p>{b}</p></article>' for a,b in where)}</div>
</div></section>

<section class="band bespoke" id="bespoke"><div class="wrap">
  <figure><img src="bespoke.jpg" width="1500" height="1000" loading="lazy" alt="{T('Furniture sketches with timber, stone, leather and fabric samples','家具草图与木材、石材、皮革、布料样品')}"><figcaption>{T('Bespoke furniture concept','定制家具概念')}</figcaption></figure>
  <div><h2>{T('Bespoke furniture, designed by you','您亲自设计的定制家具')}</h2>
    <p class="lead">{T('Draw it, choose the materials, then see where it is made.','亲手绘制，亲自选材，再到工厂看它如何诞生。')}</p>
    <ol class="bes">{''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a,b in bes)}</ol>
    <p class="fine">{T('We quote travel, lead time and delivery for each order.','行程、制作周期与运输按每份订单单独报价。')}</p>
    <div class="btns"><a class="btn g" href="{m(T('Bespoke furniture','定制家具'))}">{T('Start your design','开始设计')} ↗</a><a class="btn o" href="{m(T('Foshan workshop visit','佛山工厂参观'))}">{T('Plan a workshop visit','预约参观工厂')} ↗</a></div></div>
</div></section>

<section class="band portfolio shelfband" id="portfolio"><div class="wrap">
  <h2>{T('Concepts and materials','概念与材料')}</h2>
  <div class="gallery">
{gal}
  </div>
</div></section>

<section class="band refs" id="references"><div class="wrap">
  <h2>{T('The mood we work towards','我们追求的空间氛围')}</h2>
  <p class="lead">{T('Reference interiors in China with the same warm timber and soft light.','中国实景参考：同样温润的木色与柔和光线。')}</p>
  <div class="refgrid">{''.join(f'<figure class="{c}"><img src="{i}" width="{w}" height="{h}" loading="lazy" alt="{t}"><figcaption>{t}</figcaption></figure>' for i,w,h,c,t in refs)}</div>
  <p class="fine">{T('Photos: Cheng Shi Song / Pexels','摄影：Cheng Shi Song / Pexels')}</p>
</div></section>

<section class="band how" id="delivery"><div class="wrap">
  <h2>{T('From survey to handover','从勘测到交付')}</h2>
  <ol class="steps interior">{''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a,b in steps)}</ol>
</div></section>

<section class="band" id="questions"><div class="wrap qa">
  <h2>{T('Common questions','常见问题')}</h2><div class="faq">{''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a,b in faq)}</div>
</div></section>

{contact(l,T('Tell us about your space.','说说您的空间。'),T('Send the location, size and a few photos for a first estimate. We reply in English, Chinese or Vietnamese.','发送地点、面积与几张照片，即可获取初步估价。我们以中文、英文或越南文回复。'),T('Start an enquiry','发起咨询'),T('Interior design and fit-out','室内设计与装修'),T('Project enquiries','项目咨询'))}'''
    nav=T([('What we do','#scope',''),('Bespoke','#bespoke',''),('Concepts','#portfolio',''),('Process','#delivery',''),('Questions','#questions',''),('Contact','#contact','cta')],[('施工范围','#scope',''),('定制家具','#bespoke',''),('概念方案','#portfolio',''),('流程','#delivery',''),('常见问题','#questions',''),('联系我们','#contact','cta')])
    form=T(('Project type and location','Approximate floor area','e.g. 150 m²','Scope',['To be discussed','Design and full renovation','Interior design only','Bespoke furniture','Construction advice','Foshan workshop visit','Other'],'Describe the space, budget and target date.'),('项目类型与地点','大致面积','例如：150 m²','范围',['待商议','设计与整体改造','仅室内设计','定制家具','建设咨询','佛山工厂参观','其他'],'请描述空间、预算与目标日期。'))
    return page(l,'fit',T('Interior Design Worldwide, Renovation in Vietnam | LEAP APEX','全球室内设计，越南改造施工 | LEAP APEX 越极'),T('Interior design, bespoke furniture and construction advice worldwide, with full renovation and fit-out in Vietnam.','面向全球提供室内设计、定制家具与建设咨询，在越南承接整体改造与装修施工。'),'home.jpg',(728,509),nav,body,form)

def entry(l):
    T=lambda a,b:b if l=='zh' else a
    halves=[(T('rights.html','rights-zh.html'),'book.jpg',(1536,1024),T('Digital rights','数字版权'),T('We license Asian ebooks, audiobooks and web novels to publishers and platforms in Vietnam and worldwide.','为越南及全球的出版社与平台授权亚洲电子书、有声书与网络小说。'),T(['Rights holders','Rights buyers','Market research'],['版权方','版权买方','市场研究']),T('Explore digital rights','了解数字版权')),
      (T('interiors.html','interiors-zh.html'),'home.jpg',(728,509),T('Interiors','室内设计'),T('Design, bespoke furniture and construction advice worldwide. Full renovation in Vietnam.','设计、定制家具与建设咨询面向全球，整体改造立足越南。'),T(['Homes','Offices','Cafés','Homestays'],['住宅','办公室','咖啡馆','民宿']),T('Explore interiors','了解室内设计'))]
    cards=''.join(f'''
    <a class="half" href="{u}"><img src="{i}" width="{w}" height="{h}" alt=""><div><h2>{t}</h2><p>{d}</p><ul>{''.join(f'<li>{x}</li>' for x in tags)}</ul><b class="btn g">{b} →</b></div></a>''' for u,i,(w,h),t,d,tags,b in halves)
    body=f'''<section class="band entry" id="top"><div class="wrap">
  <h1>{T('Stories <em>and spaces.</em>','故事<em>与空间。</em>')}</h1>
  <p class="lead">{T('Digital rights and interior design, in Vietnam and worldwide.','数字版权与室内设计，立足越南，面向全球。')}</p>
  <div class="halves">{cards}
  </div>
</div></section>

{contact(l,T('How can we help?','我们能为您做什么？'),T('Tell us about your title or your space. We reply in English, Chinese or Vietnamese.','说说您的作品或空间。我们以中文、英文或越南文回复。'),T('Start an enquiry','发起咨询'),T('General enquiry','综合咨询'),T('Digital rights · Interiors','数字版权 · 室内设计'))}'''
    nav=T([('Digital rights','rights.html',''),('Interiors','interiors.html',''),('Contact','#contact','cta')],[('数字版权','rights-zh.html',''),('室内设计','interiors-zh.html',''),('联系我们','#contact','cta')])
    form=T(('Title or project','Market or location','e.g. Vietnam','Service',['To be discussed','Digital rights','Market research','Interior design and renovation','Bespoke furniture','Construction advice'],'Tell us what you need and when.'),('作品或项目','市场或地点','例如：越南','业务',['待商议','数字版权','市场研究','室内设计与改造','定制家具','建设咨询'],'请说明您的需求与时间。'))
    return page(l,'entry',T('LEAP APEX | Digital Rights & Interior Design Worldwide','LEAP APEX 越极 | 数字版权与室内设计，面向全球'),T('LEAP APEX LIMITED offers digital rights licensing and interior design for clients worldwide, with full renovation in Vietnam.','越极有限公司提供数字版权授权，以及面向全球客户的室内设计，并在越南承接整体改造施工。'),'book.jpg',(1536,1024),nav,body,form)

for l,n,h,f in(('en','index','rights','interiors'),('zh','zh','rights-zh','interiors-zh')):
    (O/(n+'.html')).write_text(entry(l),encoding='utf-8')
    (O/(h+'.html')).write_text(home(l),encoding='utf-8')
    (O/(f+'.html')).write_text(fit(l),encoding='utf-8')
css=(SRC/'base.css').read_text(encoding='utf-8').strip()+'\n'+(SRC/'add.css').read_text(encoding='utf-8')
(O/'style.css').write_text(css,encoding='utf-8')
shutil.copy(SRC/'site.js',O)
