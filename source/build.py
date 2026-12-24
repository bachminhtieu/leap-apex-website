"""Builds the twelve pages, the styles and scripts, sitemap.xml and robots.txt in site/. Run: python3 source/build.py

Every text is written as T(English, Chinese, Vietnamese). The Vietnamese pages are written for
customers in Vietnam, so they are not always a translation of the English.
"""
import html,json,shutil
from pathlib import Path
from urllib.parse import quote
SRC=Path(__file__).resolve().parent;O=SRC.parent/'site'
svgs=open(SRC/'svgs.txt',encoding='utf-8').read().split('\n@@\n')
e=lambda s:html.escape(s,quote=True)
SITE='https://leap-apex.com/'
MAIL='jetty@leap-apex.com'
PHONE={'home':'0981 158 990','fit':'0935 535 696'} # call numbers: digital rights, interiors. WhatsApp and Zalo use the number in CHAT
LANGS=('en','vi','zh')
CODE={'en':'en','vi':'vi','zh':'zh-Hans'}
SLUG={'entry':'index','home':'rights','fit':'interiors','private':'private-collection'}
def m(sub):return f'mailto:{MAIL}?subject={quote(sub)}'
def number(kind):return PHONE['fit' if kind=='private' else kind]
def tel(kind):return 'tel:+84'+number(kind).replace(' ','')[1:]
def shown(l,kind):return number(kind) if l=='vi' else '+84 '+number(kind)[1:]
def tr(l):return lambda en,zh,vi:{'en':en,'zh':zh,'vi':vi}[l]
def path(l,kind):return ('' if l=='en' else l+'/')+SLUG[kind]+'.html'
def url(l,kind):return SITE+path(l,kind).removesuffix('.html').removesuffix('index')
def root(l):return '' if l=='en' else '../'
def ask(sub,text,cls='',pick=0,arrow='↗'):
    """A link that opens the enquiry form with this subject. pick preselects a line in the form's list."""
    return f'<a{f""" class="{cls}" """.rstrip() if cls else ""} href="{m(sub)}"{f""" data-pick="{pick}" """.rstrip() if pick else ""}>{text} {arrow}</a>'
# Figures come from site/stats.json, which the monthly update replaces. This script only reads it.
STATS=json.loads((O/'stats.json').read_text(encoding='utf-8'))
TITLES,MARKETS=STATS['titles'],STATS['markets']
# Each code in site/qr-*.svg holds the same link as its entry here
CHAT={'whatsapp':('WhatsApp','https://wa.me/84981158990'),'wechat':('WeChat','https://u.wechat.com/kNdC2KcULecSabegz2mopZc?s=4'),'zalo':('Zalo','https://zalo.me/0981158990')}
CHAT_ORDER={'en':('whatsapp','wechat','zalo'),'zh':('wechat','whatsapp','zalo'),'vi':('zalo','whatsapp','wechat')}

PRIVATE=lambda T:T('Private Collection','私享空间','Không gian độc bản')
def page(l,kind,title,desc,img,wh,nav,body,form,fields='',dialogs='',scripts=''):
    T=tr(l);r=root(l);F=form;name='private-collection' if kind=='private' else 'enquiry'
    link=lambda k,lang=l:r+path(lang,k)
    langs=''.join(f'<a href="{link(kind,x)}" lang="{CODE[x]}" hreflang="{CODE[x]}"{" aria-current="+chr(34)+"true"+chr(34) if x==l else ""}>{t}</a>' for x,t in (('en','EN'),('vi','VI'),('zh','中文')))
    fonts={'en':'family=Inter:wght@400;500;600','vi':'family=Gelasio:ital@0;1&family=Inter:wght@400;500;600'}.get(l)
    fonts='' if not fonts else f'''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
'''
    alternates='\n'.join(f'<link rel="alternate" hreflang="{c}" href="{url(x,kind)}">' for c,x in [(CODE[x],x) for x in LANGS]+[('x-default','en')])
    tabs='' if kind=='entry' else f'<div class="switch"><div class="wrap" role="navigation" aria-label="{T("Services","业务","Dịch vụ")}">'+''.join(f'<a href="{link(k)}"{" aria-current="+chr(34)+"page"+chr(34) if k==kind else ""}>{t}</a>' for k,t in (('home',T('Digital rights','数字版权','Bản quyền số')),('fit',T('Interiors','室内设计','Nội thất')),('private',PRIVATE(T))))+'</div></div>\n'
    links='\n      '.join(f'<a{" class="+chr(34)+c+chr(34) if c else ""} href="{h}">{t}</a>' for t,h,c in nav)
    dock='' if l!='vi' else f'''<div class="dock">{f'<a href="{tel("home")}">Gọi bản quyền</a><a href="{tel("fit")}">Gọi nội thất</a>' if kind=='entry' else f'<a href="{tel(kind)}">Gọi ngay</a><a href="{CHAT["zalo"][1]}">Zalo</a>'}<a href="#contact">Gửi yêu cầu</a></div>
'''
    out=f'''<!DOCTYPE html>
<html lang="{CODE[l]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url(l,kind)}">
{alternates}
<meta property="og:type" content="website">
<meta property="og:site_name" content="LEAP APEX">
<meta property="og:locale" content="{T('en_US','zh_CN','vi_VN')}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url(l,kind)}">
<meta property="og:image" content="{SITE}{img}">
<meta property="og:image:width" content="{wh[0]}">
<meta property="og:image:height" content="{wh[1]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="{r}favicon.svg">
{fonts}<link rel="stylesheet" href="{r}style.css">{f"""
<link rel="stylesheet" href="{r}collection.css">""" if kind=='private' else ''}
</head>
<body>

{tabs}<header>
  <div class="wrap">
    <a class="logo" href="{link('entry')}" aria-label="LEAP APEX"><img class="lockup" src="{r}logo.svg" alt="LEAP APEX" width="163" height="48"><small lang="zh-Hans">越极有限公司</small></a>
    <nav id="links" aria-label="{T('Sections','页面导航','Các phần trên trang')}">
      {links}
    </nav>
    <div class="langs" role="navigation" aria-label="{T('Language','语言','Ngôn ngữ')}">{langs}</div>
    <button type="button" class="menu" aria-expanded="false" aria-controls="links" aria-label="{T('Menu','菜单','Menu')}">☰</button>
  </div>
</header>

<main>
{body}
</main>

<footer>
  <div class="wrap">
    <p><img src="{r}logo.svg" alt="LEAP APEX" width="170" height="50"><b>LEAP APEX LIMITED · <span lang="zh-Hans">越极有限公司</span></b>{T('Incorporated in Hong Kong · Registration No.','香港注册公司 · 注册编号','Thành lập tại Hong Kong · Số đăng ký')} 77629835<br>© 2026 LEAP APEX LIMITED</p>
    <p><b>{T('Hong Kong','香港','Hong Kong')}</b>Room A, 12/F, ZJ 300, 300 Lockhart Road<br>Wan Chai, Hong Kong</p>
    <p><b>{T('Vietnam','越南','Việt Nam')}</b>{T('Thai Ha, Dong Da Ward, Hanoi<br>Saigon Ward, Ho Chi Minh City','Thai Ha, Dong Da Ward, Hanoi<br>Saigon Ward, Ho Chi Minh City','Thái Hà, phường Đống Đa, Hà Nội<br>Phường Sài Gòn, TP. Hồ Chí Minh')}</p>
  </div>
</footer>

{dock}<dialog class="sheet" aria-labelledby="subject" id="enquiry">
<form id="request" name="{name}" method="POST" data-netlify="true" netlify-honeypot="website" data-sending="{T('Sending…','正在发送…','Đang gửi…')}" data-sent="{T('Thank you. We have your request and will reply to the contact you gave.','谢谢！我们已收到您的需求，将通过您留下的联系方式回复。','Cảm ơn bạn. Chúng tôi đã nhận được yêu cầu và sẽ trả lời qua thông tin liên hệ bạn để lại.')}" data-failed="{T('The form could not be sent. Please use the email button below.','发送失败，请使用下方的邮件按钮。','Chưa gửi được. Bạn vui lòng dùng nút gửi email bên dưới.')}"><button type="button" class="close" aria-label="{T('Close','关闭','Đóng')}">×</button>
<p class="eyebrow">LEAP APEX · {T('Enquiry','咨询','Yêu cầu')}</p><h2 id="subject"></h2>
<input type="hidden" name="form-name" value="{name}"><input type="hidden" name="subject"><input type="hidden" name="language" value="{l}">
<p hidden><label>Website <input name="website" tabindex="-1" autocomplete="off"></label></p>
<div class="fields">
<label><span>{T('Your name','您的姓名','Họ tên')}</span><input name="name" autocomplete="name" maxlength="100" required></label>
<label><span>{T('Email or phone','邮箱或电话','Số điện thoại / Zalo hoặc email')}</span><input name="contact" maxlength="120" required></label>
{fields or f'<label><span>{F[0]}</span><input name="title" maxlength="120"></label>'}
<label><span>{F[1]}</span><input name="market" placeholder="{F[2]}" maxlength="100"></label>
</div>
<label{' hidden' if kind=='private' else ''}><span>{F[3]}</span><select name="medium">{''.join(f'<option>{o}</option>' for o in F[4])}</select></label>
<label><span>{T('Message','留言','Nội dung')}</span><textarea name="message" maxlength="1500" rows="3" placeholder="{F[5]}"></textarea></label>
<button type="submit">{T('Send request','发送需求','Gửi yêu cầu')}</button> <button class="secondary" type="button" id="bymail">{T('Send by email instead','改用邮件发送','Gửi bằng email')} ↗</button>
<small role="status" id="status">{T('We use these details only to answer your request.','您的信息仅用于回复本次咨询。','Thông tin này chỉ dùng để trả lời yêu cầu của bạn.')}</small></form></dialog>
{'<dialog id="photo"><button type="button" aria-label="'+T('Close image','关闭图片','Đóng ảnh')+'">×</button><p></p><div></div></dialog>' if kind=='fit' else ''}{dialogs}
{scripts}<script src="{r}site.js"></script>
</body>
</html>
'''
    f=O/path(l,kind);f.parent.mkdir(exist_ok=True);f.write_text(out,encoding='utf-8')

EDU={'en':[('MBA','University of Nice Sophia Antipolis, France'),('Master’s in Publishing and Media','Academy of Journalism and Communication, Vietnam'),('Doctoral researcher','Publishing Studies')],
     'zh':[('MBA','法国尼斯大学（Nice Sophia Antipolis）'),('出版传媒硕士','越南报刊与宣传学院'),('博士研究生','出版学')],
     'vi':[('MBA','Đại học Nice Sophia Antipolis, Pháp'),('Thạc sĩ Xuất bản và Truyền thông','Học viện Báo chí và Tuyên truyền'),('Nghiên cứu sinh','Ngành Xuất bản học')]}
def contact(l,kind,h,p,b,sub,role,edu=()):
    T=tr(l)
    button='' if kind=='entry' else f'<a href="{tel(kind)}">{T("Call","致电","Gọi")} {shown(l,kind)}</a>'
    names={'home':T('Digital rights','数字版权','Bản quyền số'),'fit':T('Interiors','室内设计','Nội thất')}
    calls=''.join(f'<a href="{tel(k)}"><span>{names[k]}</span> {shown(l,k)}</a>' for k in PHONE) if kind=='entry' else f'<a href="{tel(kind)}">Hotline {shown(l,kind)}</a>'
    codes=''.join(f'<li><a href="{CHAT[k][1]}"><img src="{root(l)}qr-{k}.svg" width="96" height="96" loading="lazy" alt="{CHAT[k][0]} QR">{"微信" if l=="zh" and k=="wechat" else CHAT[k][0]}</a></li>' for k in CHAT_ORDER[l])
    rows=edu and '<dl class="edu">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in edu)+'</dl>'
    return f'''<section class="band contact" id="contact"><div class="wrap">
  <div><h2>{h}</h2><p class="say">{p}</p><div class="acts">{ask(sub,b)}{button}</div></div>
  <div class="person direct"><h3>Jetty Nguyen <span lang="zh-Hans">· 小阮</span></h3><p>{role}</p>{rows or ""}<div class="reach">{calls}<a href="mailto:{MAIL}">{MAIL}</a></div><ul class="chat">{codes}</ul></div>
</div></section>'''
items=lambda rows:''.join(f'<article><h3>{a}</h3><p>{b}</p></article>' for a,b in rows)
COL=['#a3382b','#165757','#e6c2ce','#211f38','#eaca8c','#24598f']

def home(l):
    T=tr(l);r=root(l)
    cols=T([('Asian Mystery','Crimes, clues and endings you won’t see coming'),('Chinese Web Novel','Serials that keep readers up past midnight'),('Korean Healing Fiction','Quiet, warm stories for tired hearts'),('Asian Horror Audio','Ghost stories best heard in the dark'),('Asian Culture','History, poetry and ideas, beautifully told'),('Korean Learning','Language study and comics that make it stick')],
      [('亚洲悬疑','步步设局，结局出人意料'),('中国网络小说','一章接一章，追到停不下来'),('韩国治愈小说','写给疲惫心灵的温柔故事'),('亚洲惊悚有声','关了灯，更值得一听'),('亚洲文化','把历史、诗词与思想讲得动人'),('韩语学习','语言教材与学习漫画，越学越有趣')],
      [('Trinh thám châu Á','Án mạng, manh mối và cái kết khó đoán'),('Tiểu thuyết mạng Trung Quốc','Truyện dài kỳ khiến độc giả thức khuya'),('Truyện chữa lành Hàn Quốc','Những trang sách ấm áp cho ngày mỏi mệt'),('Kinh dị châu Á bản audio','Chuyện ma mị, càng tắt đèn càng hay'),('Văn hoá châu Á','Lịch sử, thơ ca và tư tưởng, kể thật cuốn hút'),('Học tiếng Hàn','Sách học tiếng và truyện tranh, học mà không chán')])
    tail=T(' — title list',' — 书单',' — danh mục')
    covers='\n'.join(f'''    <article><a class="sleeve" href="{m(n+tail)}"><div class="cv{' dark' if c in('#e6c2ce','#eaca8c') else ''}" style="--c:{c}">{s}<span>{n.replace("châu Á","châu&nbsp;Á")}</span></div><p>{d}</p><b class="ask">{T('Request shortlist','索取书单','Nhận danh mục')} ↗</b></a></article>''' for (n,d),c,s in zip(cols,COL,svgs))
    d=lambda k,v:f'<span data-stat="{k}">{v}</span>'
    # Who we serve: audience, need, action, line preselected in the form
    pub=(T('Publishers','出版社','Nhà xuất bản'),T('Fresh international titles for your digital list.','为数字书单添上值得期待的国际作品。','Làm mới danh mục điện tử bằng những tác phẩm quốc tế đáng đọc.'),T('Get the title list','获取作品目录','Nhận danh mục tác phẩm'),1)
    aud=(T('Audiobook platforms','有声书平台','Nền tảng sách nói'),T('Stories that hold listeners to the last minute.','让人一听就入戏的好故事。','Những câu chuyện càng nghe càng cuốn.'),T('Request the audiobook list','索取有声书目录','Yêu cầu danh mục audiobook'),2)
    web=(T('Reading platforms','阅读平台','Nền tảng đọc truyện'),T('IP and long serials that bring readers back every day.','让读者天天追更的 IP 与长篇连载。','IP và truyện dài kỳ khiến độc giả ngày nào cũng quay lại.'),T('Explore web novels','了解网络小说','Khám phá Web Novel'),3)
    own=(T('Vietnamese authors and IP owners','越南作者与 IP 持有方','Tác giả, đơn vị sở hữu IP Việt Nam'),T('Let the world read your story.','让世界读到您的故事。','Để thế giới đọc được câu chuyện của bạn.'),T('Submit your work','提交作品','Gửi tác phẩm'),5)
    par=(T('International partners','国际合作伙伴','Đối tác nước ngoài'),T('A local partner to open the door to Vietnam.','一位本地伙伴，助您打开越南市场。','Một đối tác bản địa giúp bạn mở cửa thị trường Việt Nam.'),T('Request a market report','索取市场报告','Yêu cầu báo cáo thị trường'),6)
    routes=[pub,aud,web,own,par] if l=='vi' else [par,pub,aud,web,own]
    why=T([('Rights checked before the pitch','We look into existing editions and availability first, so your time goes to titles with a real chance.'),
       ('Vietnam, read from the inside',f'We follow {d("markets",MARKETS)} source markets and know which local platform suits which story.'),
       ('We earn when your title earns','No rights buyout. We license platforms, collect the income and pay you a share of what we actually receive.'),
       ('Every term in black and white','Territory, formats, term and revenue share, all in the contract. No AI narration or training without your written consent.')],
      [('先查清版权，再谈合作','先核实已有版本与授权空间，让您的时间花在真正有机会的作品上。'),
       ('懂越南，更懂匹配',f'持续关注 {d("markets",MARKETS)} 个来源市场，为每个故事找到合适的越南平台。'),
       ('作品有收入，我们才有收入','我们不买断版权。我们授权平台、负责收款，再按实际收入与您分成。'),
       ('条款清楚，落笔为凭','地区、格式、期限与收入分成，逐项写进合同。未经书面同意，绝不用于 AI 朗读或训练。')],
      [('Rõ bản quyền rồi mới giới thiệu','Chúng tôi xác minh ấn bản đã có và khả năng cấp quyền từ đầu, để bạn dành thời gian cho những tác phẩm thật sự có cơ hội.'),
       ('Hiểu tác phẩm trước khi chọn',f'Chúng tôi theo dõi {d("markets",MARKETS)} thị trường nguồn và gửi bạn bản tóm tắt tiếng Việt để cân nhắc.'),
       ('Một đầu mối, gọn mọi thủ tục','LEAP APEX làm việc với bên giữ quyền nước ngoài rồi cấp quyền lại cho bạn. Bạn chỉ cần lo cho độc giả của mình.'),
       ('Giấy trắng mực đen','Lãnh thổ, định dạng, thời hạn và cách chia doanh thu đều nằm trong hợp đồng. Không dùng AI đọc hay huấn luyện khi chưa có văn bản đồng ý.')])
    doors=[(T('Into Vietnam','走进越南','Đưa thế giới về Việt Nam'),T('You keep the rights, we open the market. Under one exclusive digital distribution agreement, we license local platforms, collect the income and pay you a share of actual receipts. Print rights are not included.','版权仍归您，市场由我们开拓。签订一份独家数字发行协议，我们授权本地平台、负责收款，并按实际收入向您分成。不含纸书版权。','Tác phẩm quốc tế đến tay độc giả Việt qua một hợp đồng phân phối số độc quyền. Chúng tôi cấp quyền cho nền tảng trong nước, thu tiền và chia cho bên giữ quyền theo doanh thu thực nhận. Không gồm sách giấy.'),
        *[(T('Submit titles for Vietnam','提交作品至越南市场','Gửi tác phẩm vào Việt Nam'),4),(T('License titles for your platform','为您的平台申请授权','Đăng ký khai thác tác phẩm'),1)][::-1 if l=='vi' else 1]),
      (T('Out to the world','走向世界','Đưa chuyện Việt ra thế giới'),T('Vietnamese stories, global audiences. We open one territory at a time under the same exclusive digital distribution model, and share income from actual receipts.','越南故事，全球读者。我们沿用独家数字发行模式，逐个地区打开海外市场，并按实际收入分成。','Chuyện Việt, độc giả toàn cầu. Vẫn là phân phối số độc quyền, chúng tôi mở từng thị trường một và chia theo doanh thu thực nhận.'),
        (T('Submit your work','提交作品','Gửi tác phẩm'),5),None),
      (T('Market research','市场研究','Nghiên cứu thị trường'),T('See the market before you decide: reading and listening trends, the right platforms and a first view of your title.','先看清市场，再做决定：越南读者的阅读与收听趋势、合适的平台，以及作品的初步评估。','Nhìn rõ thị trường rồi hãy quyết định: xu hướng đọc và nghe, nền tảng phù hợp và đánh giá ban đầu cho tác phẩm.'),
        (T('Request a market report','索取市场报告','Yêu cầu báo cáo thị trường'),6),None)]
    steps=T(['Rights check','Agreement','Sublicensing','Collection','Revenue share'],['版权核查','签订协议','分授权','收款结算','收入分成'],['Kiểm tra quyền','Ký hợp đồng','Cấp quyền lại','Thu tiền, đối soát','Chia doanh thu'])
    guard=T([('Rights scope check','Know exactly which formats, languages and territories your contract covers.'),('Term management','No missed dates: a reminder before every expiry and renewal.'),('Release monitoring','See where your title is on sale, on which platform and in which format.'),('Revenue reconciliation','Every sales statement checked against the terms you agreed.'),('Infringement response','We gather the evidence and work with you and the platform to act on it.')],
      [('权利范围核查','看清合同究竟涵盖哪些格式、语言与地区。'),('期限管理','到期与续约之前提前提醒，不错过任何节点。'),('发行监测','作品在哪里销售、以何种格式上架，一目了然。'),('收益对账','每一份销售报表，都与约定条款逐项核对。'),('侵权处理','收集证据，与您和平台携手应对。')],
      [('Kiểm tra phạm vi quyền','Biết chính xác hợp đồng cho phép định dạng, ngôn ngữ và lãnh thổ nào.'),('Quản lý thời hạn','Không lỡ mốc nào: bạn được nhắc trước mỗi lần hết hạn hay gia hạn.'),('Theo dõi phát hành','Nắm rõ tác phẩm đang bán ở đâu, dưới định dạng nào.'),('Đối soát doanh thu','Từng báo cáo bán hàng đều được so với điều khoản đã ký.'),('Phối hợp xử lý vi phạm','Thu thập bằng chứng rồi cùng bạn và nền tảng xử lý đến nơi đến chốn.')])
    protect=T('Ask about rights protection','咨询版权保护','Tư vấn bảo vệ bản quyền')
    body=f'''<section class="hero band" id="top"><div class="wrap">
  <div class="copy">
    <p class="eyebrow">{T('Hong Kong &amp; Vietnam · Worldwide','香港与越南 · 面向全球','Phân phối nội dung số')}</p>
    <h1>{T('Asian stories.','亚洲故事，','Chuyện hay châu Á,')}<br><em>{T('New audiences.','遇见新读者。','tìm độc giả mới.')}</em></h1>
    <p class="lead">{T('A good story deserves to travel. Through exclusive digital distribution agreements with rights holders, we bring ebooks, audiobooks and web novels to platforms in Vietnam and beyond.','好故事，值得走得更远。我们与版权方签订独家数字发行协议，让电子书、有声书与网络小说走进越南及海外平台。','Câu chuyện hay xứng đáng được đi xa hơn. Qua hợp đồng phân phối số độc quyền với bên giữ quyền quốc tế, chúng tôi đưa sách điện tử, sách nói và tiểu thuyết mạng đến các nền tảng tại Việt Nam.')}</p>
    <div class="btns">{ask(T('Title list','作品目录','Danh mục tác phẩm'),T('Get the title list','获取作品目录','Nhận danh mục tác phẩm'),'btn g',1)}{ask(T('Submit your titles','提交作品','Gửi tác phẩm'),T('Offer your titles','提交作品','Gửi tác phẩm'),'btn o',4)}</div>
  </div>
  <div class="art"><img src="{r}book.jpg" width="1536" height="1024" alt="{T('A golden river winds between moonlit mountains rising from an open book','翻开的书中，金色河流蜿蜒于月下群山之间','Dòng sông vàng uốn lượn giữa núi non dưới trăng, hiện lên từ trang sách mở')}"></div>
</div></section>

<section class="band routes" id="who"><div class="wrap">
  <h2>{T('Where does your next story begin?','下一个好故事，从哪里开始？','Câu chuyện tiếp theo của bạn bắt đầu từ đâu?')}</h2>
  <div class="route">{''.join(f'<article><h3>{a}</h3><p>{b}</p>{ask(c,c,"",k)}</article>' for a,b,c,k in routes)}</div>
</div></section>

<div class="stats"><div class="wrap">
  <div><b data-stat="titles">{TITLES}</b><span>{T('titles on our watch list','部作品列入关注书单','tác phẩm trong danh sách theo dõi')}</span></div>
  <div><b data-stat="markets">{MARKETS}</b><span>{T('source markets tracked','个来源市场','thị trường nguồn')}</span></div>
  <div><b>6</b><span>{T('collections to explore','个精选合集','tuyển tập để lựa chọn')}</span></div>
  <div><b>{T('Worldwide','全球','Toàn cầu')}</b><span>{T('partners everywhere, in English, Chinese and Vietnamese','携手各地伙伴，中、英、越三语沟通','đồng hành cùng đối tác khắp nơi bằng tiếng Việt, Anh và Trung')}</span></div>
</div></div>

<section class="band shelfband" id="collections"><div class="wrap">
  <div class="head"><h2>{T('Six collections to get lost in','六个合集，总有一个让您入迷','Sáu tuyển tập, biết đâu có cuốn bạn đang tìm')}</h2><p class="lead">{T('Pick the one that speaks to you. We will send a shortlist with rights checked for your market.','选一个打动您的合集，我们会送上书单，并附上您所在市场的版权核查结果。','Chọn tuyển tập bạn thích, chúng tôi gửi danh mục kèm kết quả kiểm tra bản quyền tại Việt Nam.')}</p></div>
  <div class="cols">
{covers}
  </div>
</div></section>

<section class="band how" id="services"><div class="wrap">
  <h2>{T('Good stories travel both ways','好故事，双向而行','Chuyện hay đi cả hai chiều')}</h2>
  <div class="trio">{''.join(f'<article><h3>{h}</h3><p>{p}</p>{ask(a[0],a[0],"btn g",a[1])}'+(ask(b[0],b[0],'more',b[1]) if b else '')+'</article>' for h,p,a,b in doors)}</div>
  <ol class="steps slim" aria-label="{T('How digital distribution works','数字发行流程','Quy trình phân phối số')}">{''.join(f'<li><h3>{a}</h3></li>' for a in steps)}</ol>
</div></section>

<section class="band" id="protection"><div class="wrap qa">
  <div><h2>{T('Digital rights protection, from release to renewal','数字版权保护，从上线到续约','Bảo vệ bản quyền số, từ phát hành đến gia hạn')}</h2><p class="lead">{T('You look after the stories, we look after the rights. For rights holders and licensees alike.','您专注好故事，版权交给我们守护。版权方与被授权方均可选用。','Bạn chăm chút câu chuyện, chúng tôi trông giữ bản quyền. Dành cho cả bên giữ quyền và bên được cấp quyền.')}</p><div class="btns">{ask(protect,protect,'btn n',7)}</div></div>
  <div class="rowlist">{items(guard)}</div>
</div></section>

<section class="band shelfband" id="why"><div class="wrap">
  <h2>{T('Why work with us','为什么与我们合作','Vì sao chọn LEAP APEX')}</h2>
  <div class="why">{items(why)}</div>
</div></section>

{contact(l,'home',T('Tell us the story you are looking for.','说说您在寻找的故事。','Kể chúng tôi nghe câu chuyện bạn đang tìm.'),T('A title, a territory, a format: a few lines are enough to start. We reply in English, Chinese or Vietnamese.','一部作品、一个地区、一种格式，几句话就能开始。我们以中文、英文或越南文回复。','Thể loại, định dạng, thời gian dự kiến: vài dòng là đủ để bắt đầu.'),T('Send a request','提交需求','Gửi yêu cầu'),T('Digital rights enquiry','数字版权咨询','Yêu cầu bản quyền số'),T('Director, Rights &amp; Partnerships','版权与合作总监','Giám đốc Bản quyền &amp; Hợp tác'),EDU[l])}'''
    nav=[(T('Collections','合集','Tuyển tập'),'#collections',''),(T('Services','服务','Dịch vụ'),'#services',''),(T('Protection','版权保护','Bảo vệ bản quyền'),'#protection',''),(T('Why us','合作优势','Vì sao chọn chúng tôi'),'#why',''),(T('Get in touch','联系我们','Liên hệ'),'#contact','cta')]
    form=(T('Title, author or collection','作品、作者或合集','Tác phẩm, tác giả hoặc thể loại'),T('Territory and language','目标地区与语言','Lãnh thổ và ngôn ngữ'),T('e.g. Vietnam · Vietnamese','例如：越南 · 越南文','Ví dụ: Việt Nam · tiếng Việt'),T('I would like to','我想','Nhu cầu'),
      T(['To be discussed','License ebooks for my platform','License audiobooks for my platform','License web novels for my platform','Distribute my titles in Vietnam','Distribute Vietnamese work abroad','Get a market report','Protect digital rights'],['待商议','为平台申请电子书授权','为平台申请有声书授权','为平台申请网络小说授权','在越南发行我的作品','在海外发行越南作品','获取市场报告','保护数字版权'],['Cần trao đổi thêm','Khai thác sách điện tử','Khai thác sách nói','Khai thác tiểu thuyết mạng','Phân phối tác phẩm của tôi tại Việt Nam','Phân phối tác phẩm Việt Nam ra quốc tế','Nhận báo cáo thị trường','Bảo vệ bản quyền số']),T('Tell us about your list, audience or timeline.','请介绍您的书目、受众或时间安排。','Danh mục, nhóm độc giả hoặc thời gian dự kiến.'))
    page(l,'home',T('LEAP APEX | Exclusive Digital Book Distribution in Vietnam','LEAP APEX 越极 | 越南独家数字发行与市场研究','Phân phối số sách điện tử, sách nói, tiểu thuyết mạng | LEAP APEX'),T('LEAP APEX LIMITED signs exclusive digital distribution agreements for ebooks, audiobooks and web novels, licenses platforms in Vietnam and shares the actual receipts with rights holders.','越极有限公司与版权方签订电子书、有声书与网络小说的独家数字发行协议，授权越南平台，并按实际收入分成。','Phân phối số độc quyền sách điện tử, sách nói, tiểu thuyết mạng quốc tế tại Việt Nam, và đưa tác phẩm Việt Nam ra nước ngoài.'),'book.jpg',(1536,1024),nav,body,form)

ICON={ # simple line icons, 48x48
'office':'<path d="M10 42V6h18v36M28 18h10v24M6 42h36M16 13h6M16 21h6M16 29h6M33 25h.1M33 33h.1"/>',
'food':'<path d="M8 18h26v12a10 10 0 0 1-10 10h-6A10 10 0 0 1 8 30zM34 21h3a5 5 0 0 1 0 11h-3M15 5v7M22 5v7M29 5v7"/>',
'hotel':'<path d="M5 40V12M5 32h38v8M43 32v-5a6 6 0 0 0-6-6H20v11M13 26a4 4 0 1 0 0-8 4 4 0 0 0 0 8z"/>',
'shop':'<path d="M8 20v22h32V20M5 20l4-13h30l4 13a5 5 0 0 1-9 2 6 6 0 0 1-10 0 6 6 0 0 1-10 0 5 5 0 0 1-9-2zM19 42V30h10v12"/>',
'learn':'<path d="M24 12c-5-4-11-5-18-5v30c7 0 13 1 18 5 5-4 11-5 18-5V7c-7 0-13 1-18 5zM24 12v30"/>',
'house':'<path d="M6 23L24 7l18 16M11 19v22h26V19M20 41V28h8v13"/>'}
def fit(l):
    T=tr(l);r=root(l)
    kinds=[('office',T('Offices','办公室','Văn phòng'),T('Your brand in the room, and layouts teams work well in','彰显品牌气质，布局高效','Đậm nhận diện thương hiệu, công năng hiệu quả')),
     ('food',T('Restaurants &amp; cafés','餐厅与咖啡馆','Nhà hàng, café'),T('An atmosphere guests return for, and smooth service flow','令人回味的氛围，顺畅的服务动线','Không khí khiến khách quay lại, luồng phục vụ mạch lạc')),
     ('hotel',T('Hotels &amp; homestays','酒店与民宿','Khách sạn, homestay'),T('One guest experience from lobby to room, serviced apartments included','从大堂到客房的完整体验，含服务式公寓','Trải nghiệm liền mạch từ sảnh đến phòng, gồm căn hộ dịch vụ')),
     ('shop',T('Showrooms &amp; shops','展厅与零售店','Showroom, cửa hàng'),T('Display and lighting that make the product the hero','以陈列与灯光突出产品','Trưng bày và chiếu sáng tôn lên sản phẩm')),
     ('learn',T('Education &amp; libraries','教育空间与图书馆','Giáo dục, thư viện'),T('Light, acoustics and flexible layouts for focus','采光、声学与灵活布局，助人专注','Ánh sáng, âm học và bố trí linh hoạt để tập trung')),
     ('house',T('Premium homes','高端住宅','Nhà ở cao cấp'),T('Apartments and houses tailored to family life','依家庭生活方式量身设计','Căn hộ, nhà riêng may đo theo nếp sống gia đình'))]
    everywhere=T('Vietnam and worldwide','越南及全球','Việt Nam và quốc tế');local=T('Vietnam','越南','Tại Việt Nam')
    packs=[(T('Survey &amp; renovation advice','勘测与改造咨询','Khảo sát &amp; tư vấn cải tạo'),T('We measure the space, assess its condition and show you which changes matter most.','现场测量、评估现状，明确哪些改动最值得投入。','Đo đạc, đánh giá hiện trạng và chỉ ra hạng mục nào đáng đầu tư trước.'),everywhere),
     (T('Interior design','室内设计','Thiết kế nội thất'),T('Concept, space planning, 3D views, material palette, lighting and drawings, coordinated with building services.','概念方案、平面布局、三维效果图、材料与灯光设计，以及与水电空调协调的图纸。','Phương án ý tưởng, mặt bằng công năng, phối cảnh 3D, vật liệu, chiếu sáng và hồ sơ bản vẽ, đồng bộ với hệ M&amp;E.'),everywhere),
     (T('Full renovation','整体改造施工','Thi công cải tạo trọn gói'),T('Turnkey fit-out, true to the approved design, with electrical, plumbing and air conditioning.','整体施工，忠实还原确认的设计，含水电与空调。','Thi công trọn gói, bám sát thiết kế đã duyệt, gồm cả điện, nước và điều hoà.'),local),
     (T('Bespoke furniture &amp; China sourcing','定制家具与中国采购','Nội thất đặt riêng &amp; nguồn hàng Trung Quốc'),T('One-off pieces made to your design, with materials and furniture sourced in China.','按设计单件定制，并在中国甄选材料与家具。','Đóng riêng theo thiết kế của bạn, tuyển chọn vật liệu và nội thất từ Trung Quốc.'),everywhere)]
    covers=T(['Partitions &amp; ceilings','Wall &amp; floor finishes','Built-in furniture','Lighting','Counters &amp; reception desks','Hardware &amp; finishing','Electrical &amp; plumbing','Air conditioning'],['隔断与天花','墙地面饰面','定制柜体','灯光','吧台与前台','五金与收口','水电','空调'],['Vách ngăn, trần','Hoàn thiện sàn, tường, ốp lát','Nội thất liền tường','Chiếu sáng','Quầy bar, quầy lễ tân','Phụ kiện kim khí, hoàn thiện','Điện, nước','Điều hoà'])
    pf=[('home.jpg',728,509,*T(('Living room concept','A sunlit living room','Built-in shelving, pale stone and full-height curtains frame an easy place to gather.','Residential fit-out enquiry'),('客厅概念','阳光客厅','嵌入式书架、浅色石材与落地窗帘，围合出从容相聚之所。','住宅装修咨询'),('Ý tưởng phòng khách','Phòng khách đón nắng','Kệ sách liền tường, bàn đá sáng màu và rèm kịch trần, gọn gàng mà vẫn ấm.','Tư vấn nội thất nhà ở')),['#4b2f20','#d9cdb9','#cbb594','#8a6a3c'],T(['Dark timber','Linen','Pale stone','Bronze'],['深色木材','亚麻','浅色石材','古铜'],['Gỗ sẫm','Vải lanh','Đá sáng','Đồng'])),
     ('office.jpg',802,509,*T(('Reception concept','A sculpted reception desk','A curved stone counter makes the first impression, and timber slats lead guests in.','Workplace fit-out enquiry'),('前台概念','雕塑感前台','弧形石材前台留下第一印象，木格栅引导宾客入内。','办公空间装修咨询'),('Ý tưởng sảnh lễ tân','Quầy lễ tân tạo khối','Quầy đá uốn cong tạo ấn tượng đầu tiên, lam gỗ dẫn lối vào phòng họp.','Tư vấn nội thất văn phòng')),['#6b4128','#c9b596','#b9c4c4','#8b8378'],T(['Timber slats','Carved stone','Glass','Polished floor'],['木格栅','雕刻石材','玻璃','抛光地面'],['Lam gỗ','Đá tạo khối','Kính','Sàn bóng'])),
     ('cafe.jpg',765,510,*T(('Café concept','A courtyard café','Green tile, amber light and a garden view: a corner guests will want to photograph.','Hospitality fit-out enquiry'),('咖啡馆概念','庭院咖啡馆','绿色瓷砖、琥珀灯光与庭院景致，让客人忍不住拍照的一角。','餐饮空间装修咨询'),('Ý tưởng quán café','Café sân trong','Gạch xanh, đèn hổ phách và khoảng sân trong, góc nào khách cũng muốn chụp.','Tư vấn nội thất nhà hàng, café')),['#1f4a38','#c67c2c','#4a2c1b','#c9a271'],T(['Green tile','Amber glass','Dark timber','Cane'],['绿色瓷砖','琥珀玻璃','深色木材','藤编'],['Gạch xanh','Kính hổ phách','Gỗ sẫm','Mây đan'])),
     ('detail.jpg',765,510,*T(('Joinery concept','Oak, brass and stone','Luxury in the detail: a recessed brass pull, flush with the drawer and in line with the stone.','Joinery fit-out enquiry'),('木作概念','橡木、黄铜与石材','质感藏于细节：嵌入式黄铜拉手与抽屉齐平，与石材收口对齐。','木作定制咨询'),('Ý tưởng đồ mộc','Gỗ sồi, đồng và đá','Sang ở chi tiết: tay nắm đồng âm phẳng mặt ngăn kéo, thẳng hàng với mép đá.','Tư vấn đồ mộc')),['#8a5a33','#c39a4a','#e3dfd8','#5a3820'],T(['Oak','Brass','Marble','Oiled edge'],['橡木','黄铜','大理石','上油木边'],['Gỗ sồi','Đồng thau','Đá cẩm thạch','Gỗ lau dầu'])),
     ('homestay.jpg',1500,1000,*T(('Homestay concept','A courtyard homestay suite','Wake to the garden: a low timber bed, concealed light and a planted courtyard.','Homestay fit-out enquiry'),('民宿概念','庭院民宿套房','在庭院中醒来：低矮木床、隐藏灯带，推门即是绿意。','民宿装修咨询'),('Ý tưởng homestay','Phòng homestay sân vườn','Thức dậy giữa vườn: giường gỗ thấp, đèn hắt giấu nguồn và khoảng sân xanh.','Tư vấn nội thất homestay')),['#4a2a1a','#d8cbb8','#cdb48f','#31452f'],T(['Dark timber','Linen','Warm stone','Green tile'],['深色木材','亚麻','暖色石材','绿色瓷砖'],['Gỗ sẫm','Vải lanh','Đá tông ấm','Gạch xanh']))]
    gal='\n'.join(f'''    <article><button class="tile" type="button" aria-label="{T('Enlarge','放大','Phóng to')} {t}"><img src="{r}{i}" width="{w}" height="{h}" loading="lazy" alt="{t}"><span aria-hidden="true">＋</span></button>
      <div class="sw">{''.join(f'<span><i style="background:{c}"></i>{n}</span>' for c,n in zip(cs,ns))}</div>
      <div class="tagline">{k}</div><h3>{t}</h3><p>{d}</p>
      {ask(sub,T('Design a space like this','打造类似空间','Thiết kế không gian tương tự'))}</article>''' for i,w,h,k,t,d,sub,cs,ns in pf)
    bes=T([('Design it your way','Settle proportion, size, form and joinery details with our designer.'),('Choose from real samples','Compare timber grain, stone, leather, fabric and metal by hand.'),('Visit the workshops','Join us in Foshan, near Guangzhou, and see the craft up close.'),('Made and shipped for you','A private order made from the approved drawings, with shipping arranged.')],
     [('按您的想法设计','与设计师一起推敲比例、尺寸、造型与节点细节。'),('看样选材','亲手比较木纹、石材、皮革、布料与金属样板。'),('参观工厂','与我们同行，前往广州附近的佛山，近距离了解制作工艺。'),('专属制作与运输','按确认图纸单独下单生产，并安排运输。')],
     [('Thiết kế theo ý bạn','Cùng nhà thiết kế chốt tỷ lệ, kích thước, kiểu dáng và chi tiết liên kết.'),('Chọn trên mẫu vật liệu thật','So sánh vân gỗ, mặt đá, da, vải và kim loại ngay trên tay.'),('Đến tận xưởng ở Phật Sơn','Cùng chúng tôi sang Phật Sơn, gần Quảng Châu, xem tận mắt kỹ thuật chế tác.'),('Đặt sản xuất và vận chuyển','Sản xuất riêng theo bản vẽ đã duyệt, kết nối vận chuyển về Việt Nam.')])
    refs=[('ref-lounge.jpg',1400,934,'wide',T('Hotel lounge, Hangzhou','杭州酒店休息厅','Sảnh khách sạn, Hàng Châu')),
     ('ref-library.jpg',800,1200,'',T('Library table, Hangzhou','杭州酒店书吧','Bàn đọc sách, Hàng Châu')),
     ('ref-corner.jpg',800,1200,'',T('Lounge corner, Hangzhou','杭州酒店休闲角','Góc thư giãn, Hàng Châu')),
     ('ref-window.jpg',800,1200,'',T('Window seats, Hangzhou','杭州酒店窗边座位','Chỗ ngồi bên cửa sổ, Hàng Châu')),
     ('ref-cafe.jpg',800,1200,'',T('Plant-filled café, Nanjing','南京绿植咖啡馆','Café nhiều cây xanh, Nam Kinh'))]
    steps=T([('Site survey','Site notes, access and measurements.'),('Design','Concept, 3D views, materials and drawings.'),('Scope &amp; estimate','A clear budget and schedule for each work item.'),('Fit-out','Every change confirmed before work.'),('Handover','A walkthrough and a list of open items.')],
     [('现场勘测','记录尺寸、进场条件与现状。'),('设计','概念方案、效果图、选材与图纸。'),('范围与估价','逐项明确预算与工期。'),('施工','每项变更先确认后施工。'),('交付','共同验收，列明待完善事项。')],
     [('Khảo sát','Đo đạc, ghi nhận hiện trạng và điều kiện thi công.'),('Thiết kế','Ý tưởng, phối cảnh 3D, vật liệu và hồ sơ bản vẽ.'),('Dự toán','Ngân sách và tiến độ rõ theo từng hạng mục.'),('Thi công','Mọi thay đổi đều được bạn xác nhận trước khi làm.'),('Nghiệm thu','Cùng kiểm tra và lập danh sách việc cần hoàn thiện.')])
    faq=T([('Do you handle the whole renovation?','In Vietnam, yes. We design first, then carry out the full renovation. Elsewhere, we provide the design, bespoke furniture and construction advice. Electrical, plumbing and air conditioning are planned in the design, so they are not added late.'),('Can part of the space stay open during the work?','Tell us before the survey. We review which areas must keep operating and plan the schedule around them.'),('What if I change my mind during the work?','We confirm each change with you before going ahead.'),('Do you also advise on development and construction?','Yes. A separate team advises investors, landowners, lenders and manufacturers in Vietnam and abroad, from feasibility study to delivery. Its core members previously held management roles at Country Garden (HKEX: 2007). Projects they worked on there were developed by Country Garden. They are not LEAP APEX contracts or an endorsement.')],
     [('可以承接整体改造吗？','在越南可以：我们先设计，再完成整体改造。在其他地区，我们提供设计、定制家具与建设咨询。水电与空调在设计阶段一并规划，避免后期追加。'),('施工期间能否保持部分区域运营？','请在勘测前告知。我们会确认需保持运营的区域，并据此安排工期。'),('施工中想改方案怎么办？','每项变更都会先与您确认，再施工。'),('是否提供开发与建设咨询？','提供。另设专门团队，为越南及海外的投资者、土地方、贷款机构与制造企业提供从可行性研究到交付的咨询。核心成员曾在碧桂园（HKEX: 2007）担任管理职务；其当时参与的项目由碧桂园开发，并非 LEAP APEX 的合同项目，也不代表碧桂园的认可。')],
     [('LEAP APEX có làm trọn gói không?','Có, với công trình tại Việt Nam. Chúng tôi thiết kế trước rồi mới thi công toàn bộ. Điện, nước và điều hoà được tính ngay từ bản vẽ thiết kế để không phải bổ sung về sau.'),('Có thể vừa thi công vừa kinh doanh không?','Bạn hãy báo trước khi khảo sát. Chúng tôi xem khu vực nào cần tiếp tục hoạt động rồi sắp xếp tiến độ theo đó.'),('Đang thi công mà muốn đổi phương án thì sao?','Mọi thay đổi đều được bạn xác nhận trước khi làm tiếp.'),('Có tư vấn phát triển dự án và xây dựng không?','Có. Một nhóm riêng tư vấn cho nhà đầu tư, chủ đất, bên cho vay và nhà sản xuất tại Việt Nam và nước ngoài, từ nghiên cứu khả thi đến bàn giao. Các thành viên chủ chốt từng giữ vị trí quản lý tại Country Garden (HKEX: 2007). Những dự án họ tham gia khi đó do Country Garden phát triển, không phải hợp đồng của LEAP APEX và không phải sự bảo chứng của Country Garden.')])
    survey=T('Site survey request','预约现场勘测','Đăng ký khảo sát')
    body=f'''<section class="band space" id="top"><div class="wrap">
  <div><p class="eyebrow">{T('Hong Kong &amp; Vietnam · Worldwide','香港与越南 · 面向全球','LEAP APEX Interiors')}</p><h1>{T('Interior design','室内设计','Thiết kế, thi công')}<br><em>{T('&amp; fit-out.','与装修施工','cải tạo nội thất.')}</em></h1>
    <p class="lead">{T('Spaces that carry your brand, welcome your guests and feel like home. High-end interior design worldwide, with turnkey fit-out in Vietnam.','让空间承载品牌、款待宾客、安顿生活。面向全球提供高端室内设计，在越南实现设计施工一体化。','Không gian nói thay thương hiệu, giữ chân khách và đúng nếp sống của bạn. Thiết kế và thi công trọn gói cho văn phòng, nhà hàng, khách sạn và nhà ở cao cấp.')}</p>
    <div class="btns">{ask(survey,T('Book a site survey','预约勘测','Đăng ký khảo sát'),'btn',1)}<a class="btn o" href="#packages">{T('See the services','查看服务','Xem gói dịch vụ')} ↓</a></div></div>
  <figure><img src="{r}home.jpg" width="728" height="509" alt="{T('Sunlit apartment with custom timber shelving','阳光公寓与定制木质书架','Căn hộ nhiều nắng với kệ gỗ đóng riêng')}"><figcaption>{T('Living room concept','客厅概念','Ý tưởng phòng khách')}</figcaption></figure>
</div></section>

<section class="band" id="spaces"><div class="wrap">
  <h2>{T('Designed for the way you use it','为使用方式而设计','Mỗi không gian, một ngôn ngữ thiết kế')}</h2>
  <div class="scope six">{''.join(f'<article><svg viewBox="0 0 48 48" aria-hidden="true">{ICON[k]}</svg><h3>{a}</h3><p>{b}</p></article>' for k,a,b in kinds)}</div>
</div></section>

<section class="band shelfband" id="packages"><div class="wrap">
  <h2>{T('From first idea to finished space','从构想到落地','Từ ý tưởng đến không gian hoàn thiện')}</h2>
  <p class="lead">{T('Choose one service, or hand us the whole project.','可单选一项，也可整案委托。','Chọn từng gói, hoặc giao trọn công trình cho một đầu mối.')}</p>
  <div class="packs">{''.join(f'<article><i>0{n}</i><h3>{a}</h3><p>{b}</p><dl><dt>{T("Where","地区","Phạm vi")}</dt><dd>{w}</dd></dl>{ask(html.unescape(a),T("Request a quote","索取报价","Yêu cầu báo giá"),"",n)}</article>' for n,(a,b,w) in enumerate(packs,1))}</div>
  <div class="covers"><h3>{T('A full renovation can cover','整体改造可包含','Hạng mục thi công')}</h3><ul>{''.join(f'<li>{x}</li>' for x in covers)}</ul></div>
</div></section>

<section class="band bespoke" id="bespoke"><div class="wrap">
  <figure><img src="{r}bespoke.jpg" width="1500" height="1000" loading="lazy" alt="{T('Furniture sketches with timber, stone, leather and fabric samples','家具草图与木材、石材、皮革、布料样品','Bản phác đồ nội thất cùng mẫu gỗ, đá, da và vải')}"><figcaption>{T('Bespoke furniture concept','定制家具概念','Ý tưởng nội thất đặt riêng')}</figcaption></figure>
  <div><h2>{T('Bespoke furniture with your signature','带有您个人印记的定制家具','Nội thất đặt riêng, mang dấu ấn của bạn')}</h2>
    <p class="lead">{T('Shape the idea, feel the materials, then watch it take form in the workshop.','勾勒构想，触摸材料，再到工厂见证它成形。','Phác ý tưởng, chạm vào vật liệu, rồi đến tận xưởng xem món đồ thành hình.')}</p>
    <ol class="bes">{''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a,b in bes)}</ol>
    <p class="fine">{T('We quote travel, lead time and delivery for each order.','行程、制作周期与运输按每份订单单独报价。','Chuyến đi, thời gian sản xuất và vận chuyển được báo giá theo từng đơn.')}</p>
    <div class="btns">{ask(T('Bespoke furniture','定制家具','Nội thất đặt riêng'),T('Start your design','开始设计','Bắt đầu thiết kế'),'btn g',4)}{ask(T('Foshan workshop visit','佛山工厂参观','Tham quan xưởng Phật Sơn'),T('Plan a workshop visit','预约参观工厂','Hẹn tham quan xưởng'),'btn o',5)}</div></div>
</div></section>

<section class="band portfolio shelfband" id="portfolio"><div class="wrap">
  <h2>{T('Design concepts and material palettes','设计概念与材料搭配','Ý tưởng thiết kế và bảng vật liệu')}</h2>
  <div class="gallery">
{gal}
  </div>
</div></section>

{private_band(l)}

<section class="band refs" id="references"><div class="wrap">
  <h2>{T('Warm timber, soft light, quiet luxury','温润木色，柔和光线，低调奢华','Gỗ ấm, ánh sáng dịu, sang trọng kín đáo')}</h2>
  <p class="lead">{T('The mood we design towards, in reference interiors from China.','我们追求的空间氛围，图为中国实景参考。','Tinh thần không gian chúng tôi theo đuổi, qua ảnh tham khảo tại Trung Quốc.')}</p>
  <div class="refgrid">{''.join(f'<figure class="{c}"><img src="{r}{i}" width="{w}" height="{h}" loading="lazy" alt="{t}"><figcaption>{t}</figcaption></figure>' for i,w,h,c,t in refs)}</div>
  <p class="fine">{T('Photos: Cheng Shi Song / Pexels','摄影：Cheng Shi Song / Pexels','Ảnh: Cheng Shi Song / Pexels')}</p>
</div></section>

<section class="band how" id="delivery"><div class="wrap">
  <h2>{T('From survey to handover','从勘测到交付','Từ khảo sát đến nghiệm thu')}</h2>
  <ol class="steps interior">{''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a,b in steps)}</ol>
</div></section>

<section class="band" id="questions"><div class="wrap qa">
  <h2>{T('Common questions','常见问题','Câu hỏi thường gặp')}</h2><div class="faq">{''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a,b in faq)}</div>
</div></section>

{contact(l,'fit',T('Let us shape your space.','一起打造您的空间。','Bắt đầu không gian của bạn.'),T('Send the location, floor area and the feeling you want. We reply in English, Chinese or Vietnamese.','请告知地点、面积与您向往的氛围。我们以中文、英文或越南文回复。','Gửi địa điểm, diện tích và cảm giác bạn muốn có khi bước vào. Bạn có thể gửi ảnh hiện trạng qua Zalo.'),T('Request a quote','索取报价','Yêu cầu báo giá'),survey,T('Project enquiries','项目咨询','Tư vấn công trình'))}'''
    nav=[(T('Spaces','空间类型','Công trình'),'#spaces',''),(T('Services','服务','Gói dịch vụ'),'#packages',''),(T('Bespoke','定制家具','Đặt riêng'),'#bespoke',''),(T('Concepts','概念方案','Ý tưởng'),'#portfolio',''),(T('Process','流程','Quy trình'),'#delivery',''),(T('Get in touch','联系我们','Liên hệ'),'#contact','cta')]
    form=(T('Type of space and location','空间类型与地点','Loại công trình và địa điểm'),T('Approximate floor area','大致面积','Diện tích'),T('e.g. 150 m²','例如：150 m²','Ví dụ: 150 m²'),T('Service','服务','Gói dịch vụ'),
      T(['To be discussed','Survey and renovation advice','Interior design','Full renovation','Bespoke furniture and China sourcing','Foshan workshop visit','Construction advice'],['待商议','勘测与改造咨询','室内设计','整体改造施工','定制家具与中国采购','佛山工厂参观','建设咨询'],['Cần tư vấn thêm','Khảo sát và tư vấn cải tạo','Thiết kế nội thất','Thi công cải tạo trọn gói','Nội thất đặt riêng và nguồn hàng Trung Quốc','Tham quan xưởng Phật Sơn','Tư vấn xây dựng']),T('Describe the space, budget and target date.','请描述空间、预算与目标日期。','Hiện trạng, ngân sách dự kiến và thời gian mong muốn.'))
    page(l,'fit',T('Interior Design Worldwide, Renovation in Vietnam | LEAP APEX','全球室内设计，越南改造施工 | LEAP APEX 越极','Thiết kế & thi công cải tạo nội thất trọn gói | LEAP APEX'),T('Interior design, bespoke furniture and construction advice worldwide, with full renovation and fit-out in Vietnam.','面向全球提供室内设计、定制家具与建设咨询，在越南承接整体改造与装修施工。','Khảo sát, thiết kế và thi công cải tạo nội thất trọn gói cho văn phòng, nhà hàng, café, khách sạn, showroom và nhà ở. Nội thất đặt riêng tại Phật Sơn.'),'home.jpg',(728,509),nav,body,form)

def private_band(l):
    """The way into the Private Collection from the shared home page and the interiors page."""
    T=tr(l);r=root(l);to=r+path(l,'private')
    rooms=[('library',T('The Private Library','私人书房','Thư phòng')),('vault',T("The Collector's Vault",'珍藏室','Phòng sưu tầm')),('sunday',T('The Sunday House','周日之家','Ngôi nhà ngày Chủ nhật'))]
    return f'''<section class="band pcband" id="private"><div class="wrap">
  <div><p class="eyebrow">{T('Private Collection','私享空间','Không gian độc bản')}</p><h2>{T('What if a room could tell your story?','如果房间会讲述您的故事？','Nếu căn phòng kể được câu chuyện của bạn?')}</h2>
    <p class="lead">{T('Twelve rooms and one signature piece, each made personal to you.','十二个房间，一件孤品家具，皆可为您专属定制。','Mười hai căn phòng và một món nội thất độc bản, tất cả đều có thể làm riêng cho bạn.')}</p>
    <div class="btns"><a class="btn g" href="{to}">{T('Explore the collection','探索私享空间','Khám phá không gian độc bản')} →</a></div></div>
  <div class="pcrow">{''.join(f'<a href="{to}#{i}"><img src="{r}rooms/{i}.jpg" width="1200" height="800" loading="lazy" alt=""><span>{n}</span></a>' for i,n in rooms)}</div>
</div></section>'''

def private(l):
    """Rooms, choices and the saved collection are drawn by collection.js. Its text for vi and zh is in collection-<language>.js."""
    T=tr(l);r=root(l);talk=T('Talk to a designer','咨询设计师','Trò chuyện với nhà thiết kế');close=T('Close','关闭','Đóng')
    concept=T('Concept','概念','Ý tưởng')
    see=T([('Cases for your bags','Every bag size, and room to grow'),('Beautiful light','Light that will not fade leather'),('A watch cabinet','How you wear them, and security'),('A dressing room','Your height, reach and daily routine')],
      [('包袋展示柜','每个展格的尺寸，并预留增加空间'),('动人的灯光','不会使皮革褪色的光源'),('腕表柜','佩戴习惯与安防方案'),('衣帽间','身高尺度、动线与日常习惯')],
      [('Tủ kính trưng bày túi','Kích thước từng khoang, chừa chỗ cho những chiếc sau này'),('Ánh sáng đẹp','Nguồn sáng không làm phai màu da'),('Tủ đồng hồ','Thói quen đeo và phương án an ninh'),('Phòng thay đồ','Chiều cao, tầm với và công năng sử dụng mỗi ngày')])
    trio=[(T('Gifts','礼物','Quà tặng'),T('A room as a gift','以房间为礼','Tặng một căn phòng'),T('What would you give someone who already has everything?','送什么给一个什么都不缺的人？','Tặng gì cho người đã có tất cả?'),T('Bespoke gift','定制礼物','Quà tặng đặt riêng'),T('Plan a gift','筹备礼物','Chuẩn bị món quà'),3),
      (T('Signature pieces','孤品家具','Nội thất độc bản'),T('Start with one piece','从一件家具开始','Bắt đầu từ một món nội thất'),T('Designed once, for you, with its own number.','只为您设计一次，附专属编号。','Chỉ thiết kế một lần, cho bạn, có số hiệu riêng.'),T('Signature piece','孤品家具','Món nội thất độc bản'),T('Design a piece','设计一件家具','Thiết kế một món nội thất'),2),
      (T('Bring it home','带回家','Mang về nhà'),T('A place you loved','难忘的地方','Một nơi bạn từng yêu'),T('Some places stay with you. What if you could bring that feeling home?','有些地方让人念念不忘。何不把那份感觉带回家？','Có những nơi ở lại mãi trong lòng. Nếu mang được cảm giác ấy về nhà thì sao?'),T('Bring it home','带回家','Mang về nhà'),T('Tell us about the place','说说那个地方','Kể cho chúng tôi về nơi ấy'),1)]
    steps=T([('Your identity','Discover your world','Your story, your people, the occasion.'),('Our imagination','Create the concept','Your story becomes a concept and a brief.'),('Your design','Design every detail','3D views, drawings, materials in your hand.'),('Brought to life','Select the makers','The right workshops. Visit them in Foshan.'),('Brought to life','Bring it to life','We oversee the making, down to the last detail.')],
      [('您的故事','走进您的世界','您的故事、您的家人、您的重要时刻。'),('我们的想象','概念方案','将故事转化为概念方案与设计任务书。'),('您的设计','深化设计','三维效果图、施工图，以及可亲手触摸的材料样板。'),('付诸实现','甄选工厂','按材料与工艺选择工厂，可前往佛山参观。'),('付诸实现','生产与落地','我们全程监造，从结构到收口细节逐一把关。')],
      [('Câu chuyện của bạn','Tìm hiểu thế giới của bạn','Câu chuyện, người thân và dịp đặc biệt.'),('Trí tưởng tượng của chúng tôi','Lên phương án ý tưởng','Câu chuyện thành phương án ý tưởng và nhiệm vụ thiết kế.'),('Thiết kế của bạn','Triển khai chi tiết','Phối cảnh 3D, bản vẽ kỹ thuật và mẫu vật liệu để bạn xem, chạm tận tay.'),('Thành hình','Chọn xưởng chế tác','Chọn xưởng theo vật liệu và kỹ thuật gia công. Bạn có thể đến thăm tại Phật Sơn.'),('Thành hình','Sản xuất và hoàn thiện','Chúng tôi giám sát gia công, từ kết cấu đến chi tiết hoàn thiện cuối cùng.')])
    body=f'''<section class="band pc-hero" id="top"><div class="wrap">
  <div><p class="eyebrow">{T('The Art of Personal Living','私享生活的艺术','Nghệ thuật sống riêng')}</p>
    <h1>{T('What if a room<br><em>could tell your story?</em>','如果房间<br><em>会讲述您的故事？</em>','Nếu căn phòng<br><em>kể được câu chuyện của bạn?</em>')}</h1>
    <p class="lead">{T('Your passions. Your memories. Your little indulgences. We turn them into spaces and pieces that could only belong to you.','您的热爱，您的回忆，您的小小嗜好。我们将其化为只属于您的空间与家具。','Đam mê, ký ức và những sở thích nho nhỏ. Chúng tôi biến tất cả thành không gian và nội thất chỉ có thể là của bạn.')}</p>
    <div class="btns"><a class="btn g" href="#wish">{T('Explore the collection','探索空间','Khám phá các không gian')} ↓</a>{ask(talk,talk,'btn o')}</div></div>
  <figure><img src="{r}rooms/hero.jpg" width="1536" height="1024" alt="{T('A private club room with dark green walls, a brass bar and leather sofas','深绿墙面的私人会所，配黄铜吧台与皮沙发','Câu lạc bộ riêng với tường xanh thẫm, quầy bar đồng và sofa da')}"><figcaption>{T('The Private Club','私人会所','Câu lạc bộ riêng')} · {concept}</figcaption></figure>
</div></section>

<section class="band" id="wish"><div class="wrap">
  <h2>{T('What would you love to have more of?','您希望生活中多一些什么？','Bạn muốn có thêm điều gì?')}</h2>
  <p class="lead">{T('Pick one or more. We will put together a collection for you.','选择一项或多项，我们为您推荐相配的空间。','Chọn một hoặc nhiều mục, chúng tôi gợi ý những không gian hợp với bạn.')}</p>
  <div class="wishes" id="wishes" role="group" aria-label="{T('What you would love to have more of','您希望多一些什么','Điều bạn muốn có thêm')}"></div>
  <div class="foryou" id="foryou" hidden aria-live="polite">
    <h2>{T('Your private collection','为您推荐的空间','Những không gian dành cho bạn')}</h2>
    <p class="lead"><em>{T('Inspired by the moments you want more of.','灵感来自您向往的时刻。','Lấy cảm hứng từ những khoảnh khắc bạn mong có thêm.')}</em></p>
    <div class="gal" id="picks"></div>
    <p><a href="#gallery" class="more">{T('Explore all thirteen collections','浏览全部空间','Xem tất cả không gian')} ↓</a></p>
  </div>
</div></section>

<section class="band" id="gallery" style="padding-top:0"><div class="wrap">
  <h2>{T('A room you never knew you wanted. <em class="until">Until now.</em>','从未想过的房间，<em class="until">直到此刻。</em>','Căn phòng bạn chưa từng nghĩ mình muốn. <em class="until">Cho đến lúc này.</em>')}</h2>
  <p class="lead">{T('Thirteen collections, each with its own mood. Fall for one, and we create your version.','十二个房间，一件孤品家具，各有情调。看中哪一个，我们便为您打造专属版本。','Mười hai căn phòng, một món nội thất, mỗi nơi một sắc thái. Bạn phải lòng nơi nào, chúng tôi làm phiên bản của riêng bạn.')}</p>
  <div class="gal" id="gal"></div>
  <p class="note">{T('All room images are design concepts, not completed projects.','所有房间图片均为概念方案，并非已竣工项目。','Hình ảnh các căn phòng là phương án ý tưởng, không phải công trình đã thi công.')}</p>
</div></section>

<section class="band shelfband" id="thinking"><div class="wrap"><div class="think">
  <div><p class="motive">{T('The thinking behind the design','设计背后的思考','Suy nghĩ đằng sau thiết kế')}</p>
    <h2>{T('We study how you live before we draw a line.','落笔之前，先了解您的生活。','Tìm hiểu cách bạn sống rồi mới đặt bút vẽ.')}</h2>
    <p class="lead">{T('What you love, and what could work better. Then we write the brief your space deserves.','您喜爱什么，哪里还能更好。然后，为您的空间拟定设计任务书。','Điều bạn yêu thích, điều còn có thể tốt hơn. Từ đó chúng tôi lập nhiệm vụ thiết kế xứng với không gian của bạn.')}</p></div>
  <div class="tbl"><p class="cap">{T("Example: The Collector's Vault",'示例：珍藏室','Ví dụ: Phòng sưu tầm')}</p>
    <table><thead><tr><th>{T('What you see','您看到的','Điều bạn thấy')}</th><th>{T('What we study and design','我们研究与设计的','Điều chúng tôi nghiên cứu và thiết kế')}</th></tr></thead><tbody>{''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in see)}</tbody></table></div>
</div></div></section>

<section class="band" id="gifts"><div class="wrap"><div class="pc-trio">
  {''.join(f'<article><p class="motive">{a}</p><h3>{h}</h3><blockquote>{q}</blockquote>{ask(s,b,"",k)}</article>' for a,h,q,s,b,k in trio)}
</div></div></section>

<section class="band bespoke" id="journey"><div class="wrap">
  <figure><img src="{r}bespoke.jpg" width="1500" height="1000" loading="lazy" alt="{T('Furniture sketches with timber, stone, leather and fabric samples','家具草图与木材、石材、皮革、布料样品','Bản phác đồ nội thất cùng mẫu gỗ, đá, da và vải')}"><figcaption>{T('Bespoke furniture concept','定制家具概念','Ý tưởng nội thất đặt riêng')}</figcaption></figure>
  <div><h2>{T('Inspired by you. Created by us. Uniquely yours.','源于您，成于我们，只属于您。','Cảm hứng từ bạn. Chúng tôi tạo nên. Chỉ riêng bạn có.')}</h2>
    <ol class="bes">{''.join(f'<li><span class="pill">{a}</span><h3>{h}</h3><p>{p}</p></li>' for a,h,p in steps)}</ol>
    <div class="btns">{ask(T('Foshan workshop visit','佛山工厂参观','Tham quan xưởng Phật Sơn'),T('Plan a workshop visit','预约参观工厂','Hẹn tham quan xưởng'),'btn g',4)}</div></div>
</div></section>

{contact(l,'private',T('Which room did you fall for?','哪个房间让您心动？','Bạn phải lòng căn phòng nào?'),T('Tell us the room, where you live and what you love. We reply in English, Chinese or Vietnamese.','请告诉我们您喜欢的房间、所在城市与您的喜好。我们以中文、英文或越南文回复。','Cho chúng tôi biết căn phòng bạn thích, nơi bạn sống và điều bạn yêu.'),talk,talk,T('Private consultations','私人咨询','Tư vấn riêng'))}'''
    dialogs=f'''
<dialog class="mine-d" id="mine" aria-labelledby="mineh"><div class="mine-wrap">
<div class="mine-img"><img id="mineimg" alt=""></div>
<form id="mineform" class="mine-f"><button type="button" class="close" aria-label="{close}">×</button>
<p class="eyebrow" id="minestep"></p><h2 id="mineh"></h2><p class="mine-sub"><em>{T("Let's make it unmistakably yours.",'让它带上您的印记。','Cùng biến nơi này thành của riêng bạn.')}</em></p>
<fieldset class="step" data-s="1"><legend id="whoq"></legend><div class="opts" data-q="for"></div></fieldset>
<fieldset class="step" data-s="2"><div id="scopebox"><p class="sublegend">{T('How much would you like us to create?','希望我们打造到什么程度？','Bạn muốn chúng tôi thực hiện đến đâu?')}</p><div class="opts" data-q="scope"></div></div>
<div id="piecebox" hidden><p class="sublegend">{T('Which piece?','哪一件？','Món nội thất nào?')}</p><div class="opts" data-q="piece"></div></div>
<p class="sublegend" id="changeq">{T('What would make it yours?','哪些细节让它专属于您？','Chi tiết nào sẽ làm nên dấu ấn riêng?')}</p><div class="opts" data-q="change" data-multi="1"></div></fieldset>
<fieldset class="step" data-s="3"><legend>{T('Choose your atmosphere','选择您喜欢的氛围','Chọn phong cách bạn thích')}</legend><div class="opts" data-q="style"></div></fieldset>
<div class="step" data-s="4"><div class="dcard" id="dcard"></div>
<details class="spec"><summary>{T('Your choices','您的选择','Những gì bạn đã chọn')}</summary><ul class="summary" id="summary"></ul></details>
<p class="cta-row"><button type="button" id="savemine" class="ghost"></button></p></div>
<div class="navrow"><button type="button" id="back" class="ghost">{T('Back','上一步','Quay lại')}</button><button type="button" id="next">{T('Next','下一步','Tiếp theo')}</button><button type="submit" id="finish">{T('Bring this idea to life','让构想成真','Biến ý tưởng thành thật')} →</button></div>
<a id="minego" hidden href="{m(T('Make it mine','为我定制','Làm riêng cho tôi'))}" data-pick="1">→</a>
</form></div></dialog>
<dialog class="lb" id="lb" aria-label="{concept}"><button type="button" class="close" aria-label="{close}">×</button><img id="lbimg" alt=""><p id="lbcap"></p><button type="button" class="lbn" id="lbprev" aria-label="{T('Previous image','上一张','Ảnh trước')}">‹</button><button type="button" class="lbn" id="lbnext" aria-label="{T('Next image','下一张','Ảnh sau')}">›</button></dialog>
<button type="button" class="mybar" id="mybar" hidden>♡ {T('My collection','我的收藏','Không gian tôi thích')} <b id="mycount">0</b></button>
<dialog class="sheet" id="my" aria-labelledby="myh"><button type="button" class="close" aria-label="{close}">×</button>
<p class="eyebrow">{PRIVATE(T)}</p><h2 id="myh">{T('Your collection','您的收藏','Không gian bạn yêu thích')}</h2><div id="mylist" class="mylist"></div>
<p class="mine-sub" id="mytag"></p>
<p class="cta-row"><button type="button" id="myshare" class="ghost">{T('Share with someone','分享给他人','Chia sẻ')}</button><button type="button" id="myask">{T('Request a private consultation','预约私人咨询','Đặt lịch tư vấn riêng')}</button></p><small id="mystatus" role="status"></small>
</dialog>'''
    fields=''.join(f'<input type="hidden" name="{n}">' for n in 'title lead_ref collection_id design_style scope utm_source utm_campaign utm_content ad_market first_source first_campaign first_content'.split())
    scripts=(f'<script src="{r}collection-{l}.js"></script>\n' if l!='en' else '')+f'<script src="{r}collection.js"></script>\n'
    nav=[(T('The rooms','房间','Các căn phòng'),'#wish',''),(T('Our thinking','设计思考','Cách nghĩ'),'#thinking',''),(T('Gifts','礼物','Quà tặng'),'#gifts',''),(T('Design journey','设计历程','Hành trình'),'#journey',''),(T('Talk to a designer','咨询设计师','Gặp nhà thiết kế'),'#contact','cta')]
    # The order of the hidden service list is MEDIUM in collection.js
    form=('',T('Where is the project? City or province','项目所在城市或省份','Công trình ở đâu? Tỉnh hoặc thành phố'),T('e.g. Singapore','例如：上海','Ví dụ: Thủ Đức, TP. Hồ Chí Minh'),T('Service','服务','Dịch vụ'),
      T(['Talk to a designer','Private space','Signature piece','Bespoke gift','Foshan workshop visit'],['咨询设计师','私人空间','孤品家具','定制礼物','佛山工厂参观'],['Trò chuyện với nhà thiết kế','Không gian riêng','Món nội thất độc bản','Quà tặng đặt riêng','Tham quan xưởng Phật Sơn']),T('Tell us about the room, the piece or the place you have in mind, and your date.','说说您心中的房间、家具或地方，以及期望的时间。','Kể về căn phòng, món đồ hoặc nơi bạn đang nghĩ tới, và thời gian mong muốn.'))
    page(l,'private',T('Private Collection | LEAP APEX','私享空间：专属定制的房间与家具 | LEAP APEX 越极','Không gian độc bản: phòng và nội thất thiết kế riêng | LEAP APEX'),T('LEAP APEX Private Collection: rooms created around who you are, fully designed, then brought to life with trusted makers.','LEAP APEX 私享空间：以您为灵感的房间与家具，从设计到制作，由可信赖的工坊完成。','Không gian độc bản của LEAP APEX: những căn phòng, món đồ và quà tặng thiết kế theo câu chuyện của bạn, do các xưởng uy tín chế tác.'),'rooms/hero.jpg',(1536,1024),nav,body,form,fields,dialogs,scripts)

def entry(l):
    T=tr(l);r=root(l)
    rights=T('Digital Rights &amp; Content Licensing','数字版权与内容授权','Bản quyền số');inter=T('Interior Design &amp; Fit-out','室内设计与装修','Thiết kế &amp; thi công nội thất')
    halves=[('home','book.jpg',(1536,1024),rights,T('Exclusive digital distribution that carries ebooks, audiobooks and web novels to new readers, in Vietnam and worldwide.','独家数字发行，让电子书、有声书与网络小说遇见越南及全球的新读者。','Phân phối số độc quyền, đưa sách điện tử, sách nói và tiểu thuyết mạng quốc tế đến các nhà xuất bản và nền tảng tại Việt Nam.'),T(['Into Vietnam','Out to the world','Market research'],['走进越南','走向世界','市场研究'],['Bản quyền vào Việt Nam','Bản quyền ra thế giới','Nghiên cứu thị trường']),T('Explore digital rights','了解数字版权','Xem bản quyền số')),
      ('fit','home.jpg',(728,509),inter,T('High-end interiors, bespoke furniture and construction advice worldwide. Turnkey fit-out in Vietnam.','高端室内设计、定制家具与建设咨询面向全球，越南提供设计施工一体化服务。','Không gian cao cấp được thiết kế và thi công trọn gói, cùng nội thất đặt riêng và vật liệu tuyển chọn từ đối tác trong nước và quốc tế.'),T(['Offices','F&amp;B','Hotels','Retail','Homes'],['办公','餐饮','酒店','零售','住宅'],['Văn phòng','F&amp;B','Khách sạn','Cửa hàng','Nhà ở']),T('Explore interiors','了解室内设计','Xem nội thất'))]
    cards=''.join(f'''
    <a class="half" href="{r}{path(l,k)}"><img src="{r}{i}" width="{w}" height="{h}" alt=""><div><h2>{t}</h2><p>{d}</p><ul>{''.join(f'<li>{x}</li>' for x in tags)}</ul><b class="btn g">{b} →</b></div></a>''' for k,i,(w,h),t,d,tags,b in halves)
    body=f'''<section class="band entry" id="top"><div class="wrap">
  <p class="eyebrow">{T('Hong Kong · Hanoi · Ho Chi Minh City','香港 · 河内 · 胡志明市','Hong Kong · Hà Nội · TP. Hồ Chí Minh')}</p>
  <h1>{T('Stories <em>and spaces.</em>','故事<em>与空间。</em>','Câu chuyện <em>và không gian.</em>')}</h1>
  <p class="lead">{T('Connecting global creativity with local expertise in Vietnam.','连接全球创意与越南本地执行力。','Kết nối nguồn lực sáng tạo quốc tế với nhu cầu thị trường Việt Nam thông qua bản quyền nội dung số, thiết kế và thi công nội thất.')}</p>
  <div class="halves">{cards}
  </div>
</div></section>

{private_band(l)}

{contact(l,'entry',T('How can we help?','我们能为您做什么？','Bạn cần hỗ trợ gì?'),T('Tell us about your title or your space. We reply in English, Chinese or Vietnamese.','说说您的作品或空间。我们以中文、英文或越南文回复。','Kể cho chúng tôi về tác phẩm hoặc không gian của bạn.'),T('Send a request','提交需求','Gửi yêu cầu'),T('General enquiry','综合咨询','Yêu cầu tư vấn'),T('Digital rights · Interiors','数字版权 · 室内设计','Bản quyền số · Nội thất'))}'''
    nav=[(T('Digital rights','数字版权','Bản quyền số'),r+path(l,'home'),''),(T('Interiors','室内设计','Nội thất'),r+path(l,'fit'),''),(PRIVATE(T),r+path(l,'private'),''),(T('Get in touch','联系我们','Liên hệ'),'#contact','cta')]
    form=(T('Title or project','作品或项目','Tác phẩm hoặc công trình'),T('Market or location','市场或地点','Thị trường hoặc địa điểm'),T('e.g. Vietnam','例如：越南','Ví dụ: Hà Nội'),T('Service','业务','Dịch vụ'),
      T(['To be discussed','Digital rights','Market research','Interior design and fit-out','Bespoke furniture','Construction advice'],['待商议','数字版权','市场研究','室内设计与装修','定制家具','建设咨询'],['Cần tư vấn thêm','Bản quyền số','Nghiên cứu thị trường','Thiết kế và thi công nội thất','Nội thất đặt riêng','Tư vấn xây dựng']),T('Tell us what you need and when.','请说明您的需求与时间。','Bạn cần gì và khi nào cần.'))
    page(l,'entry',T('LEAP APEX | Digital Rights & Interior Design Worldwide','LEAP APEX 越极 | 数字版权与室内设计，面向全球','LEAP APEX | Bản quyền số, thiết kế & thi công nội thất'),T('LEAP APEX LIMITED connects global creativity with local expertise in Vietnam: digital rights licensing, interior design and fit-out.','越极有限公司连接全球创意与越南本地执行力，提供数字版权授权、室内设计与装修施工。','Kết nối nguồn lực sáng tạo quốc tế với thị trường Việt Nam: bản quyền nội dung số, thiết kế và thi công nội thất.'),'book.jpg',(1536,1024),nav,body,form)

for l in LANGS:entry(l);home(l);fit(l);private(l)
css=(SRC/'base.css').read_text(encoding='utf-8').strip()+'\n'+(SRC/'add.css').read_text(encoding='utf-8')
(O/'style.css').write_text(css,encoding='utf-8')
for f in ('site.js','collection.css','collection.js','collection-vi.js','collection-zh.js'):shutil.copy(SRC/f,O)
(O/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n')
(O/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{url(l,k)}</loc></url>\n' for k in SLUG for l in LANGS)+'</urlset>\n')
