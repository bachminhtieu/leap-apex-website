"""Builds the twelve pages, the styles and scripts, sitemap.xml and robots.txt in site/. Run: python3 source/build.py

Every text is written as T(English, Chinese, Vietnamese). The Vietnamese pages are written for
customers in Vietnam, so they are not always a translation of the English.
"""
import html,json,shutil
from pathlib import Path
from urllib.parse import quote
SRC=Path(__file__).resolve().parent;O=SRC.parent/'site'
e=lambda s:html.escape(s,quote=True)
SITE='https://leap-apex.com/'
MAIL='jetty@leap-apex.com'
PHONE={'home':'0981 158 990','fit':'0935 535 696'} # call numbers: digital rights, interiors. WhatsApp and Zalo use the number in CHAT
LANGS=('en','vi','zh')
CODE={'en':'en','vi':'vi','zh':'zh-Hans'}
SLUG={'entry':'index','home':'rights','fit':'interiors','private':'private-collection'}
def para(t,cls='fine'):return f'<p class="{cls}">{t}</p>' if t else ''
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

PRIVATE=lambda T:T('Private Collection','私享臻藏','Thế giới riêng')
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
    calls=''.join(f'<a href="{tel(k)}"><span>{names[k]}</span> {shown(l,k)}</a>' for k in PHONE) if kind=='entry' else f'<a href="{tel(kind)}">{T("Hotline","Hotline","Điện thoại")} {shown(l,kind)}</a>'
    codes=''.join(f'<li><a href="{CHAT[k][1]}"><img src="{root(l)}qr-{k}.svg" width="96" height="96" loading="lazy" alt="{CHAT[k][0]} QR">{"微信" if l=="zh" and k=="wechat" else CHAT[k][0]}</a></li>' for k in CHAT_ORDER[l])
    rows=edu and '<dl class="edu">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in edu)+'</dl>'
    return f'''<section class="band contact" id="contact"><div class="wrap">
  <div><h2>{h}</h2><p class="say">{p}</p><div class="acts">{ask(sub,b)}{button}</div></div>
  <div class="person direct"><h3>Jetty Nguyen <span lang="zh-Hans">· 小阮</span></h3><p>{role}</p>{rows or ""}<div class="reach">{calls}<a href="mailto:{MAIL}">{MAIL}</a></div><ul class="chat">{codes}</ul></div>
</div></section>'''
items=lambda rows:''.join(f'<article><h3>{a}</h3><p>{b}</p></article>' for a,b in rows)
# Art in site/covers, the same in every language, and the line each collection selects in the form
COVER=[('01-asian-mystery',4),('02-chinese-web-fiction',3),('03-korean-healing-fiction',4),('04-asian-horror-audio',2),('05-east-asian-culture',4),('06-korean-language',4)]

def home(l):
    T=tr(l);r=root(l)
    cols=T([('Asian Mystery','The smallest detail can change everything.'),('Chinese Web Fiction','One more chapter, and suddenly it’s dawn.'),('Korean Healing Fiction','A quiet place to land after a long day.'),('Asian Horror Audiobooks','Some stories are best heard in the dark.'),('East Asian Culture','Centuries of history, poetry and thought, one page at a time.'),('Korean Language &amp; Learning','A new language opens a window onto everyday life in Korea.')],
      [('亚洲悬疑','真相，往往藏在最不起眼的地方。'),('中国网络小说','一念入书，转眼已是天明。'),('韩国治愈小说','总有一段文字，温柔地接住你的疲惫。'),('亚洲惊悚有声','夜越深，故事越近。'),('东亚文化','翻开一页，走过千年。'),('韩语与学习资源','多懂一种语言，多遇见一个世界。')],
      [('Trinh thám châu Á','Khi sự thật nằm ở nơi ít ai ngờ tới nhất.'),('Tiểu thuyết mạng Trung Quốc','Những thế giới rộng lớn hơn cả một đêm dài.'),('Văn học chữa lành Hàn Quốc','Những trang sách dịu dàng dành cho những ngày nhiều ngổn ngang.'),('Sách nói kinh dị châu Á','Có những câu chuyện, chỉ cần nghe thôi đã đủ rùng mình.'),('Văn hoá Đông Á','Lần theo những lớp trầm tích của lịch sử, thi ca và tư tưởng.'),('Tiếng Hàn và học liệu','Đến gần một ngôn ngữ, hiểu thêm một nền văn hoá.')])
    tail=T(' — title list',' — 书单',' — danh mục')
    covers='\n'.join(f'''    <article><a class="sleeve" href="{m(html.unescape(n)+tail)}" data-pick="{pick}"><div class="cv"><img src="{r}covers/{c}.webp" width="640" height="960" loading="lazy" alt=""><span><small>Nº 0{no}</small>{n.replace("châu Á","châu&nbsp;Á").replace("Đông Á","Đông&nbsp;Á")}</span></div><p>{d}</p><b class="ask">{T('Request a shortlist','索取书单','Nhận danh mục')} ↗</b></a></article>''' for no,((n,d),(c,pick)) in enumerate(zip(cols,COVER),1))
    d=lambda k,v:f'<span data-stat="{k}">{v}</span>'
    # Who we serve: audience, need, action, line preselected in the form
    pub=(T('Publishers','出版社','Nhà xuất bản'),T('Discover international titles for your digital list.','为您的下一份数字书单，甄选值得一读的国际作品。','Những tựa sách quốc tế được tuyển chọn cho danh mục xuất bản số tiếp theo của bạn.'),T('Request a title list','获取作品目录','Nhận danh mục tác phẩm'),1)
    aud=(T('Audiobook platforms','有声书平台','Nền tảng sách nói'),T('Find stories that hold listeners to the very last line.','让人舍不得按下暂停的好故事。','Những câu chuyện khiến người nghe muốn ở lại đến tận lời cuối cùng.'),T('Request an audiobook list','索取有声书目录','Nhận danh mục sách nói'),2)
    web=(T('Reading platforms','阅读平台','Nền tảng đọc truyện'),T('Discover serials worth coming back to, chapter after chapter.','让读者日日惦念、夜夜追更的世界。','Những thế giới hư cấu mà độc giả mong được trở lại mỗi ngày.'),T('Explore web fiction','了解网络小说','Khám phá tiểu thuyết mạng'),3)
    own=(T('Vietnamese authors and rights holders','越南作者与 IP 持有方','Tác giả và chủ sở hữu bản quyền Việt Nam'),T('Find new readers for your work abroad.','让用越南文写下的故事，被世界读到。','Để những câu chuyện viết bằng tiếng Việt được đón đọc ở nhiều nơi trên thế giới.'),T('Submit a title for international distribution','提交作品','Gửi tác phẩm'),6)
    par=(T('International rights holders','国际合作伙伴','Đối tác quốc tế'),T('Find out where your titles could fit in Vietnam.','懂越南读者，陪您走好进入市场的第一步。','Am hiểu độc giả Việt Nam, đồng hành cùng bạn từ những bước đầu tiên trên thị trường.'),T('Submit a title for Vietnam','提交作品至越南市场','Gửi tác phẩm vào Việt Nam'),5)
    routes=[pub,aud,web,own,par] if l=='vi' else [par,pub,aud,web,own]
    why=T([('Rights checked before we pitch','We review existing editions and confirm permission before offering a title.'),
       ('Local knowledge','We assess how each title fits the reading habits and distribution channels of its target market.'),
       ('A shared interest in each release','Our share depends on the payments we receive from distribution partners.'),
       ('Clear terms. Protected creativity.','Territory, language, format, licence term and revenue sharing are agreed in writing. We do not use licensed works for AI narration or model training without prior written consent from the rights holder.')],
      [('先查清版权，再谈合作','先核实已有版本与授权空间，让您的时间花在真正有机会的作品上。'),
       ('懂越南，更懂匹配',f'持续关注 {d("markets",MARKETS)} 个来源市场，为每个故事找到合适的越南平台。'),
       ('作品有收入，我们才有收入','我们不买断版权。我们授权平台、负责收款，再按实际收入与您分成。'),
       ('条款清楚，落笔为凭','地区、语言、格式、授权期限与收入分成，逐项写进合同。未经版权方事先书面同意，授权作品绝不用于 AI 朗读或模型训练。')],
      [('Rõ bản quyền rồi mới giới thiệu','Chúng tôi xác minh ấn bản đã có và khả năng cấp quyền từ đầu, để bạn dành thời gian cho những tác phẩm thật sự có cơ hội.'),
       ('Hiểu tác phẩm trước khi chọn',f'Chúng tôi theo dõi {d("markets",MARKETS)} thị trường nguồn và gửi bạn bản tóm tắt tiếng Việt để cân nhắc.'),
       ('Một đầu mối, gọn mọi thủ tục','LEAP APEX làm việc với bên giữ quyền nước ngoài rồi cấp quyền lại cho bạn. Bạn chỉ cần lo cho độc giả của mình.'),
       ('Giấy trắng mực đen','Lãnh thổ, ngôn ngữ, định dạng, thời hạn và cách chia doanh thu đều nằm trong hợp đồng. Không dùng tác phẩm để AI đọc hay huấn luyện mô hình khi chủ sở hữu quyền chưa đồng ý bằng văn bản.')])
    doors=[(T('Bringing international titles to Vietnam','走进越南','Từ thế giới đến Việt Nam'),T('You retain copyright. Under an exclusive digital distribution agreement, we sublicense agreed formats to local partners, collect payments and share the money we receive on the terms we agree with you. Print rights stay with you.','为越南读者寻找合适的国际作品，与版权方签订独家数字发行协议，再授权本地出版与平台伙伴。版权仍归原主，我们负责收款，并按实际收入分成。不含纸书版权。','Chúng tôi tìm kiếm những tác phẩm quốc tế phù hợp với độc giả Việt, ký thoả thuận phân phối số độc quyền và cấp phép khai thác cho các đối tác xuất bản, phát hành trong nước. Bên giữ quyền nhận phần chia theo doanh thu thực nhận. Không gồm sách giấy.'),
        *[(T('Submit a title for Vietnam','提交作品至越南市场','Gửi tác phẩm vào Việt Nam'),5),(T('Ask about licensing a title','为您的平台申请授权','Đăng ký khai thác tác phẩm'),4)][::-1 if l=='vi' else 1]),
      (T('Taking Vietnamese writing abroad','走向世界','Từ Việt Nam ra thế giới'),T('We identify promising markets and approach local publishers and platforms. Together, we agree on the territories, languages, formats and term for each exclusive licence.','每一部越南作品，都可能在另一种语言里遇见知音。我们与作者及版权方一起寻找市场、选择伙伴，开拓海外数字发行。','Mỗi tác phẩm Việt đều có cơ hội tìm thấy độc giả ở một ngôn ngữ khác. Chúng tôi cùng tác giả và chủ sở hữu bản quyền tìm kiếm thị trường, lựa chọn đối tác và phát triển cơ hội phát hành số ở nước ngoài.'),
        (T('Submit a Vietnamese title','提交越南作品','Gửi tác phẩm Việt'),6),None),
      (T('Market insight','市场研究','Nghiên cứu thị trường'),T('We look at how people read and listen, which editions are already available and where a new edition could find an audience.','选作品之前，先懂读者。做投资之前，先懂市场。','Hiểu độc giả trước khi lựa chọn tác phẩm. Hiểu thị trường trước khi quyết định đầu tư.'),
        (T('Discuss a title','聊聊一部作品','Trao đổi về một tác phẩm'),0),None)]
    steps=T(['Check rights','Agree terms','Sublicense to partners','Collect and reconcile payments','Share proceeds'],['版权核查','签订协议','分授权','收款结算','收入分成'],['Kiểm tra quyền','Ký hợp đồng','Cấp quyền lại','Thu tiền, đối soát','Chia doanh thu'])
    guard=T([('Scope of rights','Check the formats, languages and territories covered by each agreement.'),('Key dates','Track expiry dates and renewal windows.'),('Release tracking','Follow editions across platforms and formats.'),('Revenue checks','Compare sales statements with the agreed terms.'),('Suspected infringement','Document the issue and coordinate a response with the rights holder and platform.')],
      [('权利范围核查','看清合同究竟涵盖哪些格式、语言与地区。'),('期限管理','到期与续约之前提前提醒，不错过任何节点。'),('发行监测','作品在哪里销售、以何种格式上架，一目了然。'),('收益对账','每一份销售报表，都与约定条款逐项核对。'),('侵权处理','收集证据，与您和平台携手应对。')],
      [('Kiểm tra phạm vi quyền','Biết chính xác hợp đồng cho phép định dạng, ngôn ngữ và lãnh thổ nào.'),('Quản lý thời hạn','Không lỡ mốc nào: bạn được nhắc trước mỗi lần hết hạn hay gia hạn.'),('Theo dõi phát hành','Nắm rõ tác phẩm đang bán ở đâu, dưới định dạng nào.'),('Đối soát doanh thu','Từng báo cáo bán hàng đều được so với điều khoản đã ký.'),('Phối hợp xử lý vi phạm','Thu thập bằng chứng rồi cùng bạn và nền tảng xử lý đến nơi đến chốn.')])
    protect=T('Ask about rights protection','咨询版权保护','Tư vấn bảo vệ bản quyền')
    body=f'''<section class="hero band" id="top"><div class="wrap">
  <div class="copy">
    <p class="eyebrow">{T('Hong Kong &amp; Vietnam · Worldwide','香港与越南 · 面向全球','Phân phối nội dung số')}</p>
    <h1>{T('Asian stories.','文字无界，','Chuyện kể phương Đông.')}<br><em>{T('New readers.','山海可越。','Độc giả muôn phương.')}</em></h1>
    <p class="lead">{T('A good story deserves to travel. We work with rights holders to bring ebooks, audiobooks and web fiction to readers in Vietnam and beyond.','每一部好作品，都值得拥有更辽阔的世界。我们通过独家数字发行与版权授权，让电子书、有声书与网络文学跨越语言与地域，在新的市场，遇见新的知音。','Một tác phẩm hay luôn xứng đáng có thêm những cuộc gặp gỡ. Qua các thoả thuận phân phối số độc quyền, LEAP APEX kết nối những tác phẩm đặc sắc của châu Á với độc giả Việt Nam và quốc tế qua sách điện tử, sách nói và tiểu thuyết mạng.')}</p>
    <div class="btns">{ask(T('Title list','作品目录','Danh mục tác phẩm'),T('Request a title list','获取作品目录','Nhận danh mục tác phẩm'),'btn g',4)}{ask(T('Submit a title','提交作品','Giới thiệu tác phẩm'),T('Submit a title','提交作品','Giới thiệu tác phẩm'),'btn o',7)}</div>
  </div>
  <div class="art"><img src="{r}book.jpg" width="1536" height="1024" alt="{T('A golden river winds between moonlit mountains rising from an open book','翻开的书中，金色河流蜿蜒于月下群山之间','Dòng sông vàng uốn lượn giữa núi non dưới trăng, hiện lên từ trang sách mở')}"></div>
</div></section>

<section class="band routes" id="who"><div class="wrap">
  <h2>{T('What brings you here?','您在寻找怎样的故事？','Bạn đang tìm kiếm điều gì?')}</h2>
  <div class="route">{''.join(f'<article><h3>{a}</h3><p>{b}</p>{ask(c,c,"",k)}</article>' for a,b,c,k in routes)}</div>
</div></section>

<div class="stats"><div class="wrap">
  <div><b data-stat="titles">{TITLES}</b><span>{T('titles on our watch list','部作品列入关注书单','tác phẩm trong danh sách theo dõi')}</span></div>
  <div><b data-stat="markets">{MARKETS}</b><span>{T('source markets tracked','个来源市场','thị trường nguồn')}</span></div>
  <div><b>6</b><span>{T('collections to explore','个精选合集','tuyển tập để lựa chọn')}</span></div>
  <div><b>{T('Worldwide','全球','Toàn cầu')}</b><span>{T('partners everywhere, in English, Chinese and Vietnamese','携手各地伙伴，中、英、越三语沟通','đồng hành cùng đối tác khắp nơi bằng tiếng Việt, Anh và Trung')}</span></div>
</div></div>

<section class="band shelfband" id="collections"><div class="wrap">
  <div class="head"><h2>{T('Six collections to explore','一书一世界，一阅一相逢。','Mỗi tuyển tập mở ra một thế giới.')}</h2><p class="lead">{T('Choose a collection and tell us your target market. We’ll check availability with the rights holders before offering any title for licensing.','依题材与读者喜好精心甄选。书单将附上您所关注市场的版权状况。','Những tác phẩm chúng tôi tuyển chọn theo thể loại và thị hiếu độc giả. Danh mục gửi đến bạn sẽ kèm thông tin về tình trạng bản quyền tại thị trường quan tâm.')}</p></div>
  <div class="cols">
{covers}
  </div>
</div></section>

<section class="band how" id="services"><div class="wrap">
  <h2>{T('Good stories travel both ways','让好故事，遇见更远的读者。','Để văn chương và tri thức vượt qua biên giới.')}</h2>
  <div class="trio">{''.join(f'<article><h3>{h}</h3><p>{p}</p>{ask(a[0],a[0],"btn g",a[1])}'+(ask(b[0],b[0],'more',b[1]) if b else '')+'</article>' for h,p,a,b in doors)}</div>
  <h3 class="flow" id="flow">{T('How distribution works','数字发行流程','Quy trình phân phối số')}</h3>
  <ol class="steps slim" aria-labelledby="flow">{''.join(f'<li><h3>{a}</h3></li>' for a in steps)}</ol>
</div></section>

<section class="band" id="protection"><div class="wrap qa">
  <div><h2>{T('Digital rights, from release to renewal','守护每一份创作，尊重每一份心血。','Để mỗi tác phẩm đi xa mà vẫn được bảo vệ.')}</h2><p class="lead">{T('We help rights holders and licensees track where each title appears, how it earns and when its licence comes up for renewal.','从权利核查、发行监测，到收益对账与侵权处理，让创作走得更远，让权益有人守护。','Quyền lợi của người sáng tạo được gìn giữ trong suốt hành trình khai thác tác phẩm, từ xác minh phạm vi bản quyền đến phối hợp xử lý vi phạm.')}</p><div class="btns">{ask(protect,protect,'btn n',9)}</div></div>
  <div class="rowlist">{items(guard)}</div>
</div></section>

<section class="band shelfband" id="why"><div class="wrap">
  <h2>{T('Why work with us?','为什么与我们合作','Vì sao chọn LEAP APEX')}</h2>
  <div class="why n{len(why)}">{items(why)}</div>
</div></section>

{contact(l,'home',T('Tell us about the work you have in mind.','说说您心中的那部作品。','Kể chúng tôi nghe về tác phẩm bạn tâm đắc.'),T('A title, a territory, a format: a few lines are enough to start. We reply in English, Chinese or Vietnamese.','一部作品、一个地区、一种格式，几句话就能开始。我们以中文、英文或越南文回复。','Thể loại, định dạng, thời gian dự kiến: vài dòng là đủ để bắt đầu.'),T('Send a request','提交需求','Gửi yêu cầu'),T('Digital rights enquiry','数字版权咨询','Yêu cầu bản quyền số'),T('Director, Rights &amp; Partnerships','版权与合作总监','Giám đốc Bản quyền &amp; Hợp tác'),EDU[l])}'''
    nav=[(T('Collections','合集','Tuyển tập'),'#collections',''),(T('Services','服务','Dịch vụ'),'#services',''),(T('Protection','版权保护','Bảo vệ bản quyền'),'#protection',''),(T('Why us','合作优势','Vì sao chọn chúng tôi'),'#why',''),(T('Get in touch','联系我们','Liên hệ'),'#contact','cta')]
    form=(T('Title, author or collection','作品、作者或合集','Tác phẩm, tác giả hoặc thể loại'),T('Territory and language','目标地区与语言','Lãnh thổ và ngôn ngữ'),T('e.g. Vietnam · Vietnamese','例如：越南 · 越南文','Ví dụ: Việt Nam · tiếng Việt'),T('I would like to','我想','Nhu cầu'),
      T(['To be discussed','License ebooks for my platform','License audiobooks for my platform','License web novels for my platform','License titles, format to be agreed','Distribute my titles in Vietnam','Distribute Vietnamese work abroad','Submit a title, market to be agreed','Get a market report','Protect digital rights'],['待商议','为平台申请电子书授权','为平台申请有声书授权','为平台申请网络小说授权','申请作品授权，格式待商议','在越南发行我的作品','在海外发行越南作品','提交作品，目标市场待商议','获取市场报告','保护数字版权'],['Cần trao đổi thêm','Khai thác sách điện tử','Khai thác sách nói','Khai thác tiểu thuyết mạng','Khai thác tác phẩm, định dạng cần trao đổi','Phân phối tác phẩm của tôi tại Việt Nam','Phân phối tác phẩm Việt Nam ra quốc tế','Gửi tác phẩm, thị trường cần trao đổi','Nhận báo cáo thị trường','Bảo vệ bản quyền số']),T('Tell us about your list, audience or timeline.','请介绍您的书目、受众或时间安排。','Danh mục, nhóm độc giả hoặc thời gian dự kiến.'))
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
    kinds=[('office',T('Offices','办公室','Văn phòng'),T('A clear sense of identity, with room for focused work and conversation.','让空间成为企业无声的名片。','Nơi bản sắc doanh nghiệp hiện diện trong từng trải nghiệm làm việc.')),
     ('food',T('Restaurants &amp; cafés','餐厅与咖啡馆','Nhà hàng &amp; café'),T('A welcoming atmosphere for guests and clear routes for staff.','以味留客，以境留心。','Đủ cuốn hút để khách ghé thăm, đủ dễ chịu để họ muốn trở lại.')),
     ('hotel',T('Hotels &amp; serviced apartments','酒店与民宿','Khách sạn &amp; lưu trú'),T('A consistent experience from the first step into the lobby to the last light switched off at night.','旅途有远方，落脚亦如归。','Một trải nghiệm được chăm chút từ khoảnh khắc bước vào sảnh đến khi khép cửa phòng.')),
     ('shop',T('Showrooms &amp; shops','展厅与零售店','Showroom &amp; bán lẻ'),T('Sightlines, lighting and displays that draw attention to the product.','让每一件作品，都有自己的主场。','Khi ánh sáng, vật liệu và cách trưng bày cùng tôn vinh giá trị sản phẩm.')),
     ('learn',T('Schools &amp; libraries','教育空间与图书馆','Giáo dục &amp; thư viện'),T('Carefully balanced light and acoustics for reading, study and discussion.','留一方静谧，容万千思想。','Những khoảng lặng cần thiết để tập trung, khám phá và nuôi dưỡng tri thức.')),
     ('house',T('Private homes','高端住宅','Nhà ở cao cấp'),T('Rooms shaped by the habits and routines of the people who live there.','一宅一境，一家一风景。','Được thiết kế theo nếp sinh hoạt, thói quen và gu thẩm mỹ của từng gia đình.'))]
    everywhere=T('Vietnam and worldwide','越南及全球','Việt Nam và quốc tế');local=T('Vietnam','越南','Tại Việt Nam')
    packs=[(T('Site surveys &amp; renovation advice','勘测与改造咨询','Khảo sát &amp; tư vấn cải tạo'),T('We assess the space and identify which improvements deserve priority.','评估现状，找出症结，排定优先次序，让每一分预算用在关键处。','Đánh giá hiện trạng, nhận diện những hạn chế và xác định các hạng mục cần ưu tiên để sử dụng ngân sách hiệu quả.'),everywhere),
     (T('Interior design','室内设计','Thiết kế nội thất'),T('We develop layouts, 3D views, lighting plans, material palettes and technical drawings coordinated with building services.','概念方案、空间布局、选材与灯光设计，并完成与机电系统协调一致的施工图纸。','Phát triển ý tưởng, tổ chức công năng, lựa chọn vật liệu, thiết kế ánh sáng và hoàn thiện hồ sơ kỹ thuật đồng bộ với hệ thống cơ điện.'),everywhere),
     (T('Turnkey renovation &amp; fit-out','整体改造施工','Thi công cải tạo trọn gói'),T('In Vietnam, we manage the work through to handover, including electrical, plumbing and air conditioning systems.','按确认的设计施工，统筹工期、质量与饰面收口，直至交付。','Tổ chức thi công theo thiết kế đã phê duyệt, quản lý tiến độ, chất lượng và các hạng mục hoàn thiện đến khi bàn giao.'),local),
     (T('Bespoke furniture &amp; sourcing','定制家具与中国采购','Nội thất đặt riêng &amp; cung ứng vật liệu quốc tế'),T('We commission furniture to your specifications and source materials and furnishings from makers in China.','与中国制造伙伴直接合作，设计、制作并甄选家具与材料。','Thiết kế, chế tác và tuyển chọn đồ nội thất, vật liệu trực tiếp từ các đối tác sản xuất tại Trung Quốc.'),everywhere)]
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
    bes=T([('Refine the design',''),('Choose materials in person',''),('Visit the workshops in Foshan',''),('Arrange production and delivery','')],
     [('与设计师共绘草图','一起推敲比例、造型与每一处细节，直到恰好适合您。'),('触摸材质','木的纹理、石的温度、皮革与织物的触感，亲手感受，再做决定。'),('走访工坊','与我们同赴中国佛山，亲眼看着构想渐渐成形。'),('制作与交付','从生产、收口到运输，全程跟进，直至送达现场。')],
     [('Phác thảo cùng nhà thiết kế','Tìm ra tỷ lệ, kiểu dáng và từng chi tiết phù hợp với bạn.'),('Cảm nhận chất liệu','Chạm vào thớ gỗ, mặt đá, lớp da và từng sợi vải trước khi đưa ra lựa chọn.'),('Ghé thăm xưởng chế tác','Cùng chúng tôi đến Phật Sơn, Trung Quốc, tận mắt nhìn thấy ý tưởng dần thành hình.'),('Chế tác &amp; bàn giao','Theo sát quá trình sản xuất, hoàn thiện và vận chuyển đến công trình.')])
    refs=[('ref-lounge.jpg',1400,934,'wide',T('Hotel lounge, Hangzhou','杭州酒店休息厅','Sảnh khách sạn, Hàng Châu')),
     ('ref-library.jpg',800,1200,'',T('Library table, Hangzhou','杭州酒店书吧','Bàn đọc sách, Hàng Châu')),
     ('ref-corner.jpg',800,1200,'',T('Lounge corner, Hangzhou','杭州酒店休闲角','Góc thư giãn, Hàng Châu')),
     ('ref-window.jpg',800,1200,'',T('Window seats, Hangzhou','杭州酒店窗边座位','Chỗ ngồi bên cửa sổ, Hàng Châu')),
     ('ref-cafe.jpg',800,1200,'',T('Plant-filled café, Nanjing','南京绿植咖啡馆','Café nhiều cây xanh, Nam Kinh'))]
    steps=T([('Site survey','We measure the site and note how it is used and reached.'),('Design','Concept, 3D views, materials and drawings.'),('Scope &amp; estimate','A clear budget and schedule for each work item.'),('Fit-out','We agree every change with you before we build it.'),('Handover','A walkthrough and a list of open items.')],
     [('现场勘测','记录尺寸、进场条件与现状。'),('设计','概念方案、效果图、选材与图纸。'),('范围与估价','逐项明确预算与工期。'),('施工','每项变更先确认后施工。'),('交付','共同验收，列明待完善事项。')],
     [('Khảo sát','Đo đạc, ghi nhận hiện trạng và điều kiện thi công.'),('Thiết kế','Ý tưởng, phối cảnh 3D, vật liệu và hồ sơ bản vẽ.'),('Dự toán','Ngân sách và tiến độ rõ theo từng hạng mục.'),('Thi công','Mọi thay đổi đều được bạn xác nhận trước khi làm.'),('Nghiệm thu','Cùng kiểm tra và lập danh sách việc cần hoàn thiện.')])
    faq=T([('Do you handle the whole renovation?','In Vietnam, yes. We design first, then carry out the full renovation. Elsewhere, we provide the design, bespoke furniture and construction advice. Electrical, plumbing and air conditioning are planned in the design, so they are not added late.'),('Can part of the space stay open during the work?','Tell us before the survey. We review which areas must keep operating and plan the schedule around them.'),('What if I change my mind during the work?','We confirm each change with you before going ahead.'),('Do you also advise on development and construction?','Yes. A separate team advises investors, landowners, lenders and manufacturers in Vietnam and abroad, from feasibility study to delivery. Its core members previously held management roles at Country Garden (HKEX: 2007). Projects they worked on there were developed by Country Garden. They are not LEAP APEX contracts or an endorsement.')],
     [('可以承接整体改造吗？','在越南可以：我们先设计，再完成整体改造。在其他地区，我们提供设计、定制家具与建设咨询。水电与空调在设计阶段一并规划，避免后期追加。'),('施工期间能否保持部分区域运营？','请在勘测前告知。我们会确认需保持运营的区域，并据此安排工期。'),('施工中想改方案怎么办？','每项变更都会先与您确认，再施工。'),('是否提供开发与建设咨询？','提供。另设专门团队，为越南及海外的投资者、土地方、贷款机构与制造企业提供从可行性研究到交付的咨询。核心成员曾在碧桂园（HKEX: 2007）担任管理职务；其当时参与的项目由碧桂园开发，并非 LEAP APEX 的合同项目，也不代表碧桂园的认可。')],
     [('LEAP APEX có làm trọn gói không?','Có, với công trình tại Việt Nam. Chúng tôi thiết kế trước rồi mới thi công toàn bộ. Điện, nước và điều hoà được tính ngay từ bản vẽ thiết kế để không phải bổ sung về sau.'),('Có thể vừa thi công vừa kinh doanh không?','Bạn hãy báo trước khi khảo sát. Chúng tôi xem khu vực nào cần tiếp tục hoạt động rồi sắp xếp tiến độ theo đó.'),('Đang thi công mà muốn đổi phương án thì sao?','Mọi thay đổi đều được bạn xác nhận trước khi làm tiếp.'),('Có tư vấn phát triển dự án và xây dựng không?','Có. Một nhóm riêng tư vấn cho nhà đầu tư, chủ đất, bên cho vay và nhà sản xuất tại Việt Nam và nước ngoài, từ nghiên cứu khả thi đến bàn giao. Các thành viên chủ chốt từng giữ vị trí quản lý tại Country Garden (HKEX: 2007). Những dự án họ tham gia khi đó do Country Garden phát triển, không phải hợp đồng của LEAP APEX và không phải sự bảo chứng của Country Garden.')])
    survey=T('Site survey request','预约现场勘测','Đăng ký khảo sát')
    body=f'''<section class="band space" id="top"><div class="wrap">
  <div><p class="eyebrow ey-lines"><span>{T('Global design &amp; bespoke furniture<br>Turnkey fit-out in Vietnam','全球设计与家具定制<br>越南一站式装修施工','Thiết kế và nội thất đặt riêng trên toàn cầu<br>Thi công trọn gói tại Việt Nam')}</span></p><h1>{T('Interior design','以设计见品位，','Không gian đẹp')}<br><em>{T('&amp; fit-out','以细节见真章。','bắt đầu từ sự thấu hiểu.')}</em></h1>
    <p class="lead">{T('An office that feels like your company. A restaurant guests return to. A home that fits the way you live.','好的空间，既有令人心动的美感，也经得起日复一日的使用。','Một văn phòng thể hiện bản sắc doanh nghiệp. Một nhà hàng khiến thực khách muốn quay lại. Một ngôi nhà vừa vặn với cách gia đình bạn sống.')}</p>
    {para(T('We offer interior design and bespoke furniture worldwide, with turnkey renovation and fit-out services in Vietnam.','从商业空间到私人住宅，我们以专业把握尺度，以细节回应每一种生活与经营需求。高端室内设计、改造咨询与定制家具面向全球，在越南提供设计施工一体化服务。','Thiết kế nội thất cao cấp, tư vấn cải tạo và chế tác nội thất theo yêu cầu trên thị trường quốc tế, cùng dịch vụ thi công trọn gói tại Việt Nam.'))}
    <div class="btns">{ask(survey,T('Book a site survey','预约勘测','Đặt lịch khảo sát'),'btn',1)}<a class="btn o" href="#packages">{T('Explore services','查看服务','Khám phá dịch vụ')} ↓</a></div></div>
  <figure><img src="{r}home.jpg" width="728" height="509" alt="{T('Sunlit apartment with custom timber shelving','阳光公寓与定制木质书架','Căn hộ nhiều nắng với kệ gỗ đóng riêng')}"><figcaption>{T('Living room concept','客厅概念','Ý tưởng phòng khách')}</figcaption></figure>
</div></section>

<section class="band" id="spaces"><div class="wrap">
  <h2>{T('Designed around the people who use each space','方寸之间，见天地。','Mỗi không gian có một cách để trở nên khác biệt.')}</h2>
  <div class="scope six">{''.join(f'<article><svg viewBox="0 0 48 48" aria-hidden="true">{ICON[k]}</svg><h3>{a}</h3><p>{b}</p></article>' for k,a,b in kinds)}</div>
</div></section>

<section class="band shelfband" id="packages"><div class="wrap">
  <h2>{T('From first sketch to handover','从第一笔草图，到交付那一天。','Từ nét phác đầu tiên đến ngày bàn giao.')}</h2>
  <p class="lead">{T('Choose individual services or work with one team throughout.','可单选一项，也可全程托付，由一个团队负责到底。','Bạn có thể lựa chọn từng hạng mục, hoặc giao trọn quá trình thực hiện cho một đầu mối duy nhất.')}</p>
  <div class="packs">{''.join(f'<article><i>0{n}</i><h3>{a}</h3><p>{b}</p><dl><dt>{T("Where","地区","Phạm vi")}</dt><dd>{w}</dd></dl>{ask(html.unescape(a),T("Request a quote","索取报价","Yêu cầu báo giá"),"",n)}</article>' for n,(a,b,w) in enumerate(packs,1))}</div>
  <div class="covers"><h3>{T('A full renovation can cover','整体改造可包含','Hạng mục thi công')}</h3><ul>{''.join(f'<li>{x}</li>' for x in covers)}</ul></div>
</div></section>

<section class="band bespoke" id="bespoke"><div class="wrap">
  <figure><img src="{r}bespoke.jpg" width="1500" height="1000" loading="lazy" alt="{T('Furniture sketches with timber, stone, leather and fabric samples','家具草图与木材、石材、皮革、布料样品','Bản phác đồ nội thất cùng mẫu gỗ, đá, da và vải')}"><figcaption>{T('Bespoke furniture concept','定制家具概念','Ý tưởng nội thất đặt riêng')}</figcaption></figure>
  <div><h2>{T('Made to fit','器以载情，物以见人。','Có những món đồ chỉ thực sự hoàn hảo khi được làm riêng.')}</h2>
    <p class="lead">{T('The curve of a chair back. The grain of a tabletop. The way a handle sits in your hand. We work through those details with you, from the first sketch to the workshop floor.','一木一纹，一器一心。从材质的选择到尺寸的推敲，从手感到细微的收口，每一处考量，都是为了让它恰好属于您。','Từ tỷ lệ của một chiếc ghế, đường vân trên mặt bàn đến cảm giác khi bàn tay chạm vào chất liệu. Mỗi lựa chọn đều góp phần tạo nên một món đồ vừa vặn với không gian và người sử dụng.')}</p>
    <ol class="bes">{''.join(f'<li><h3>{a}</h3>{para(b,"")}</li>' for a,b in bes)}</ol>
    <p class="fine">{T('We quote travel, lead time and delivery for each order.','行程、制作周期与运输按每份订单单独报价。','Chuyến đi, thời gian sản xuất và vận chuyển được báo giá theo từng đơn.')}</p>
    <div class="btns">{ask(T('Bespoke furniture','定制家具','Nội thất đặt riêng'),T('Start a design','开始设计','Bắt đầu thiết kế'),'btn g',4)}{ask(T('Foshan workshop visit','佛山工厂参观','Tham quan xưởng Phật Sơn'),T('Plan a workshop visit','预约参观工厂','Hẹn tham quan xưởng'),'btn o',5)}</div></div>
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

{contact(l,'fit',T('Tell us about the space you keep picturing.','说说您心中的那个空间。','Kể chúng tôi nghe về không gian bạn hình dung.'),T('Send the location, floor area and the feeling you want. We reply in English, Chinese or Vietnamese.','请告知地点、面积与您向往的氛围。我们以中文、英文或越南文回复。','Gửi địa điểm, diện tích và cảm giác bạn muốn có khi bước vào. Bạn có thể gửi ảnh hiện trạng qua Zalo.'),T('Request a quote','索取报价','Yêu cầu báo giá'),survey,T('Project enquiries','项目咨询','Tư vấn công trình'))}'''
    nav=[(T('Spaces','空间类型','Công trình'),'#spaces',''),(T('Services','服务','Gói dịch vụ'),'#packages',''),(T('Bespoke','定制家具','Đặt riêng'),'#bespoke',''),(T('Concepts','概念方案','Ý tưởng'),'#portfolio',''),(T('Process','流程','Quy trình'),'#delivery',''),(T('Get in touch','联系我们','Liên hệ'),'#contact','cta')]
    form=(T('Type of space and location','空间类型与地点','Loại công trình và địa điểm'),T('Approximate floor area','大致面积','Diện tích'),T('e.g. 150 m²','例如：150 m²','Ví dụ: 150 m²'),T('Service','服务','Gói dịch vụ'),
      T(['To be discussed','Survey and renovation advice','Interior design','Full renovation','Bespoke furniture and China sourcing','Foshan workshop visit','Construction advice'],['待商议','勘测与改造咨询','室内设计','整体改造施工','定制家具与中国采购','佛山工厂参观','建设咨询'],['Cần tư vấn thêm','Khảo sát và tư vấn cải tạo','Thiết kế nội thất','Thi công cải tạo trọn gói','Nội thất đặt riêng và nguồn hàng Trung Quốc','Tham quan xưởng Phật Sơn','Tư vấn xây dựng']),T('Describe the space, budget and target date.','请描述空间、预算与目标日期。','Hiện trạng, ngân sách dự kiến và thời gian mong muốn.'))
    page(l,'fit',T('Interior Design Worldwide, Renovation in Vietnam | LEAP APEX','全球室内设计，越南改造施工 | LEAP APEX 越极','Thiết kế & thi công cải tạo nội thất trọn gói | LEAP APEX'),T('Interior design, bespoke furniture and construction advice worldwide, with full renovation and fit-out in Vietnam.','面向全球提供室内设计、定制家具与建设咨询，在越南承接整体改造与装修施工。','Khảo sát, thiết kế và thi công cải tạo nội thất trọn gói cho văn phòng, nhà hàng, café, khách sạn, showroom và nhà ở. Nội thất đặt riêng tại Phật Sơn.'),'home.jpg',(728,509),nav,body,form)

def private_band(l):
    """The way into the Private Collection from the shared home page and the interiors page."""
    T=tr(l);r=root(l);to=r+path(l,'private')
    rooms=[('library',T('The Private Library','阅山河','Thư phòng')),('vault',T('The Collector’s Vault','藏珍阁','Phòng sưu tầm')),('sunday',T('The Sunday House','团圆里','Nhà mình ngày Chủ nhật'))]
    return f'''<section class="band pcband" id="private"><div class="wrap">
  <div><p class="eyebrow">{T('Private Collection','私享臻藏','Thế giới riêng')}</p><h2>{T('What would your room say about you?','有些时光，值得用<wbr>一整个房间<wbr>来安放。','Nếu một căn phòng có thể kể chuyện, bạn muốn nó kể điều gì về mình?')}</h2>
    <p class="lead">{T('Twelve rooms and one signature piece. Each is a starting point for something of your own.','十二方天地，一件私人定制家具。总有一处，恰好安放您的心之所爱。','Mười hai không gian. Một món nội thất mang dấu ấn riêng. Và vô vàn cách để chúng trở thành một phần trong thế giới của riêng bạn.')}</p>
    <div class="btns"><a class="btn g" href="{to}">{T('Explore the collection','走进一方天地','Bước vào thế giới riêng')} →</a></div></div>
  <div class="pcrow">{''.join(f'<a href="{to}#{i}"><img src="{r}rooms/{i}.jpg" width="1200" height="800" loading="lazy" alt=""><span>{n}</span></a>' for i,n in rooms)}</div>
</div></section>'''

def private(l):
    """Rooms, choices and the saved collection are drawn by collection.js. Its text for vi and zh is in collection-<language>.js."""
    T=tr(l);r=root(l);talk=T('Talk to a designer','咨询设计师','Trò chuyện cùng nhà thiết kế');close=T('Close','关闭','Đóng')
    concept=T('Concept','概念','Ý tưởng')
    see=T([('Cases for your bags','Every bag size, and room to grow.'),('Beautiful light','Lighting chosen to help limit fading.'),('A watch cabinet','How often you wear each watch and how you prefer to secure it.'),('A dressing room','Your height, reach and daily routine.')],
      [('包袋展示柜','每个展格的尺寸，并预留增加空间'),('动人的灯光','有助减缓褪色的灯光选型'),('腕表柜','佩戴习惯与安防方案'),('衣帽间','身高尺度、动线与日常习惯')],
      [('Tủ kính trưng bày túi','Kích thước từng khoang, chừa chỗ cho những chiếc sau này'),('Ánh sáng đẹp','Nguồn sáng được chọn để hạn chế phai màu'),('Tủ đồng hồ','Thói quen đeo và phương án an ninh'),('Phòng thay đồ','Chiều cao, tầm với và công năng sử dụng mỗi ngày')])
    more=[(T('The Signature Piece','私人定制','Dấu ấn riêng'),T('Start with one piece','从一件家具开始','Bắt đầu từ một món đồ của riêng bạn'),T('A reading chair, a writing desk, a cabinet for a growing collection. Tell us what you’d like to make your own.','一人，一物，一生所爱。一把阅读椅，一张书桌，或一座安放珍藏的柜子，从您的故事开始设计。','Một chiếc ghế đọc sách, một bàn viết, hay chiếc tủ cho bộ sưu tập đang lớn dần. Hãy kể chúng tôi nghe món đồ bạn muốn đặt làm riêng.'),T('Signature piece','私人定制家具','Món nội thất đặt riêng'),T('Design a piece','设计一件家具','Thiết kế một món đồ'),2),
      (T('Bring it home','心之所念','Miền thương nhớ'),T('A place that stayed with you','把远方，安放在家中','Mang cả phương trời về một góc nhà'),T('Perhaps it was the light in a hotel library or the view from a window seat. What would you bring home?','也许是远行时推窗见园的那间房，老酒店窗边的那把椅子，或是儿时家中的一抹斜阳。有些地方只去过一次，那份感觉却陪了我们许多年。</p><p>如果可以，您想把那里的什么带回家？','Căn phòng nhìn ra khu vườn trong một chuyến đi xa. Chiếc ghế bên khung cửa sổ của một khách sạn cũ. Hay vệt nắng chiều trong ngôi nhà thuở nhỏ.</p><p>Có những nơi ta đã rời đi từ rất lâu, nhưng lòng vẫn chưa từng rời khỏi.</p><p>Nếu có thể, bạn muốn mang điều gì từ nơi ấy trở về nhà?'),T('Recreate a place you love','重现心之所念','Tái hiện một miền thương nhớ'),T('Tell us about that place','说说您心中的那个地方','Kể chúng tôi nghe về nơi ấy'),1)]
    gift=(T('What do you give someone who has everything?','当一个人什么都不缺，我们还能送他什么？','Tặng gì cho một người dường như đã có tất cả?'),
      T('Perhaps a place for the one thing they never have enough time for.','送他一间书房，安放未读完的书。送她一座花园，收藏喜欢的四季。送父母一方安宁，送孩子一整个童话。或许，最珍贵的礼物，是你记得他曾经随口说过的一个愿望。','Có lẽ là một nơi để người ấy được làm điều mình yêu thích. Một thư phòng cho người vẫn thường đọc sách đến khuya. Một góc nhỏ ngập nắng cho mẹ. Một căn phòng để cha thong thả thưởng trà. Hay một thế giới cổ tích dành cho con.'),
      T('Some gifts are opened once.<br>Others are opened every morning.','有些礼物，拆开是一瞬间。<br>有些礼物，住进去是一辈子。','Có những món quà được mở ra trong một khoảnh khắc.<br>Có những món quà được trở về mỗi ngày.'))
    steps=T([('','Tell us your story','Who is it for? What would make it personal?'),('','Explore the idea','We turn your story into a concept and a design brief.'),('','Refine the details','Review 3D views, drawings and material samples.'),('','Meet the makers','We select workshops for their craft. Visits to Foshan can be arranged.'),('','See it take shape','We oversee production and finishing.')],
      [('您的故事','走进您的世界','您的故事、您的家人、您的重要时刻。'),('我们的想象','概念方案','将故事转化为概念方案与设计任务书。'),('您的设计','深化设计','三维效果图、施工图，以及可亲手触摸的材料样板。'),('付诸实现','甄选工厂','按材料与工艺选择工厂，可前往佛山参观。'),('付诸实现','生产与落地','我们全程监造，从结构到收口细节逐一把关。')],
      [('Câu chuyện của bạn','Tìm hiểu thế giới của bạn','Câu chuyện, người thân và dịp đặc biệt.'),('Trí tưởng tượng của chúng tôi','Lên phương án ý tưởng','Câu chuyện thành phương án ý tưởng và nhiệm vụ thiết kế.'),('Thiết kế của bạn','Triển khai chi tiết','Phối cảnh 3D, bản vẽ kỹ thuật và mẫu vật liệu để bạn xem, chạm tận tay.'),('Thành hình','Chọn xưởng chế tác','Chọn xưởng theo vật liệu và kỹ thuật gia công. Bạn có thể đến thăm tại Phật Sơn.'),('Thành hình','Sản xuất và hoàn thiện','Chúng tôi giám sát gia công, từ kết cấu đến chi tiết hoàn thiện cuối cùng.')])
    body=f'''<section class="band pc-hero" id="top"><div class="wrap">
  <div><p class="eyebrow">{T('The art of living well','私享臻藏 · 把心之所爱，安放于一方天地','Nghệ thuật sống theo cách của mình')}</p>
    <h1>{T('What would your room<br><em>say about you?</em>','一方天地，<br><em>独属于你。</em>','Nếu căn phòng có thể kể chuyện,<br><em>bạn muốn nó kể gì về mình?</em>')}</h1>
    <p class="lead">{T('The books you keep returning to. The records you play on Sundays. The little rituals that make a place yours. That’s where we begin.','有些热爱，不必向世界解释。有些珍藏，只为取悦自己。有些时光，值得用一整个房间来安放。','Một niềm đam mê đã theo bạn nhiều năm. Một ký ức vẫn còn nguyên vẹn. Hay đơn giản là một thú vui nho nhỏ mà bạn chưa từng muốn giải thích với ai. Chúng tôi dành cho những điều ấy một không gian xứng đáng.')}</p>
    <div class="btns"><a class="btn g" href="#wish">{T('Explore the collection','探索空间','Khám phá các không gian')} ↓</a>{ask(talk,talk,'btn o')}</div></div>
  <figure><img src="{r}rooms/hero.jpg" width="1536" height="1024" alt="{T('A private club room with dark green walls, a brass bar and leather sofas','深绿墙面的私人会所，配黄铜吧台与皮沙发','Hội quán riêng với tường xanh thẫm, quầy bar đồng và sofa da')}"><figcaption>{T('The Private Club','私人会所','Hội quán riêng')} · {concept}</figcaption></figure>
</div></section>

<section class="band" id="wish"><div class="wrap">
  <h2>{T('What would you like more time for?','若生活能多出一方天地，您想留给什么？','Nếu có thể dành thêm một khoảng trong cuộc sống, bạn sẽ dành cho điều gì?')}</h2>
  <p class="lead">{T('Choose as many as you like. We’ll suggest rooms that fit.','选择一项或多项，我们为您推荐相配的空间。','Chọn một hoặc nhiều điều, chúng tôi sẽ gợi ý những không gian hợp với bạn.')}</p>
  <div class="wishes" id="wishes" role="group" aria-label="{T('What you would like more time for','您希望多一些什么','Điều bạn muốn có thêm')}"></div>
  <div class="foryou" id="foryou" hidden aria-live="polite">
    <h2>{T('Your private collection','为您推荐的空间','Những không gian dành cho bạn')}</h2>
    <p class="lead"><em>{T('Inspired by the moments you want more of.','灵感来自您向往的时刻。','Lấy cảm hứng từ những khoảnh khắc bạn mong có thêm.')}</em></p>
    <div class="gal" id="picks"></div>
    <p><a href="#gallery" class="more">{T('Explore all twelve rooms and the signature piece','浏览全部空间','Xem tất cả không gian')} ↓</a></p>
  </div>
</div></section>

<section class="band" id="gallery" style="padding-top:0"><div class="wrap">
  <h2>{T('A room you didn’t know you wanted. <em class="until">Until now.</em>','有些房间，<em class="until">初见便如归。</em>','Có những căn phòng, <em class="until">vừa nhìn thấy đã muốn trở về.</em>')}</h2>
  <p class="lead">{T('Twelve rooms and one signature piece. Choose what speaks to you and we’ll design your own version.','十二个房间，一件私人定制家具，各有一番意境。若有一处让您心动，我们便与您一起，造出只属于您的那一版。','Mười hai không gian, một món nội thất mang dấu ấn riêng. Mỗi thiết kế khởi nguồn từ một cách tận hưởng cuộc sống. Nếu có một nơi khiến lòng bạn khẽ rung động, chúng tôi sẽ cùng bạn tạo nên phiên bản của riêng bạn.')}</p>
  <div class="gal" id="gal"></div>
  <p class="note">{T('All rooms shown are design concepts. They illustrate what we could create for you.','所有房间图片均为概念方案，并非已竣工项目。','Hình ảnh các căn phòng là phương án ý tưởng, không phải công trình đã thi công.')}</p>
</div></section>

<section class="band shelfband" id="thinking"><div class="wrap"><div class="think">
  <div><p class="motive">{T('The thinking behind the design','设计背后的思考','Suy nghĩ đằng sau thiết kế')}</p>
    <h2>{T('Before we draw a line, we listen.','落笔之前，先了解您的生活。','Tìm hiểu cách bạn sống rồi mới đặt bút vẽ.')}</h2>
    <p class="lead">{T('Tell us what you love about your space and what gets in the way. We’ll turn those details into a design brief.','您喜爱什么，哪里还能更好。然后，为您的空间拟定设计任务书。','Điều bạn yêu thích, điều còn có thể tốt hơn. Từ đó chúng tôi lập nhiệm vụ thiết kế xứng với không gian của bạn.')}</p></div>
  <div class="tbl"><p class="cap">{T('Inside the Collector’s Vault','示例：藏珍阁','Ví dụ: Phòng sưu tầm')}</p>
    <table><thead><tr><th>{T('What you see','您看到的','Điều bạn thấy')}</th><th>{T('What we study and design','我们研究与设计的','Điều chúng tôi nghiên cứu và thiết kế')}</th></tr></thead><tbody>{''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in see)}</tbody></table></div>
</div></div></section>

<section class="band" id="gifts"><div class="wrap">
  <div class="gift"><img src="{r}rooms/grand-2.jpg" width="1200" height="800" loading="lazy" alt="">
    <div><p class="motive">{T('A room as a gift','礼物','Quà tặng')}</p><h2>{gift[0]}</h2><p class="lead">{gift[1]}</p>{para(gift[2],'aside')}
      <div class="btns">{ask(T('Bespoke gift','定制礼物','Quà tặng đặt riêng'),T('Plan a gift','以爱为礼','Thiết kế một món quà'),'btn n',3)}</div></div></div>
  <div class="pc-trio two">{''.join(f'<article><p class="motive">{a}</p><h3>{h}</h3><p>{q}</p>{ask(z,b,"",k)}</article>' for a,h,q,z,b,k in more)}</div>
</div></section>

<section class="band bespoke" id="journey"><div class="wrap">
  <figure><img src="{r}bespoke.jpg" width="1500" height="1000" loading="lazy" alt="{T('Furniture sketches with timber, stone, leather and fabric samples','家具草图与木材、石材、皮革、布料样品','Bản phác đồ nội thất cùng mẫu gỗ, đá, da và vải')}"><figcaption>{T('Bespoke furniture concept','定制家具概念','Ý tưởng nội thất đặt riêng')}</figcaption></figure>
  <div><h2>{T('From your story to your space','源于您，成于我们，只属于您。','Cảm hứng từ bạn. Chúng tôi tạo nên. Chỉ riêng bạn có.')}</h2>
    <ol class="bes">{''.join(f'<li>{f'<span class="pill">{a}</span>' if a else ''}<h3>{h}</h3><p>{p}</p></li>' for a,h,p in steps)}</ol>
    <div class="btns">{ask(T('Foshan workshop visit','佛山工厂参观','Tham quan xưởng Phật Sơn'),T('Plan a workshop visit','预约参观工厂','Hẹn tham quan xưởng'),'btn g',4)}</div></div>
</div></section>

{contact(l,'private',T('Which room stayed with you?','哪一方天地，让您心动？','Căn phòng nào khiến bạn muốn trở về?'),T('Tell us which room caught your eye, where you live and what you’d change to make it yours.','请告诉我们您喜欢的房间、所在城市与您的喜好。我们以中文、英文或越南文回复。','Cho chúng tôi biết căn phòng bạn thích, nơi bạn sống và điều bạn yêu.'),talk,talk,T('Private consultations','私人咨询','Tư vấn riêng'))}'''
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
      T(['Talk to a designer','Private space','Signature piece','Bespoke gift','Foshan workshop visit'],['咨询设计师','私人空间','私人定制家具','定制礼物','佛山工厂参观'],['Trò chuyện cùng nhà thiết kế','Không gian riêng','Món nội thất đặt riêng','Quà tặng đặt riêng','Tham quan xưởng Phật Sơn']),T('Tell us about the room, the piece or the place you have in mind, and your date.','说说您心中的房间、家具或地方，以及期望的时间。','Kể về căn phòng, món đồ hoặc nơi bạn đang nghĩ tới, và thời gian mong muốn.'))
    page(l,'private',T('Private Collection | LEAP APEX','私享臻藏：专属定制的房间与家具 | LEAP APEX 越极','Thế giới riêng: phòng và nội thất thiết kế theo yêu cầu | LEAP APEX'),T('LEAP APEX Private Collection: rooms created around who you are, fully designed, then brought to life with trusted makers.','LEAP APEX 私享臻藏：以您为灵感的房间与家具，从设计到制作，由可信赖的工坊完成。','Thế giới riêng của LEAP APEX: những căn phòng, món đồ và quà tặng thiết kế theo câu chuyện của bạn, do các xưởng uy tín chế tác.'),'rooms/hero.jpg',(1536,1024),nav,body,form,fields,dialogs,scripts)

def entry(l):
    T=tr(l);r=root(l)
    rights=T('Digital rights &amp; licensing','数字版权与内容授权','Bản quyền &amp; phát hành số');inter=T('Interior design &amp; fit-out','室内设计与装修','Thiết kế &amp; thi công nội thất')
    halves=[('home','book.jpg',(1536,1024),rights,T('We bring international titles to Vietnam and Vietnamese writing to readers abroad through exclusive digital distribution agreements.','<i>文字无界，山海可越。</i>通过独家数字发行，让电子书、有声书与网络文学走进越南，也走向世界。','<i>Để những câu chuyện hay được đi xa hơn.</i>Qua các thoả thuận phân phối số độc quyền, chúng tôi đưa sách điện tử, sách nói và tiểu thuyết mạng đến với những thế hệ độc giả mới, từ thế giới đến Việt Nam và từ Việt Nam ra thế giới.'),T(['International titles','Vietnamese titles','Market insight'],['国际作品','越南作品','市场研究'],['Tác phẩm quốc tế','Tác phẩm Việt','Nghiên cứu thị trường']),T('Explore digital rights','走进版权世界','Khám phá thế giới bản quyền')),
      ('fit','home.jpg',(728,509),inter,T('We design interiors and bespoke furniture worldwide. In Vietnam, we also manage renovations and fit-outs from survey to handover.','<i>以设计见品位，以细节见真章。</i>高端室内设计、定制家具与建设咨询面向全球，在越南提供设计施工一体化服务。','<i>Không gian mang dấu ấn của người sở hữu.</i>Thiết kế nội thất cao cấp, chế tác theo yêu cầu và tư vấn xây dựng trên thị trường quốc tế, cùng thi công cải tạo trọn gói tại Việt Nam.'),T(['Offices','F&amp;B','Hotels','Retail','Homes'],['办公','餐饮','酒店','零售','住宅'],['Văn phòng','Ẩm thực','Khách sạn','Bán lẻ','Nhà ở']),T('Explore interiors','走进空间设计','Khám phá các giải pháp nội thất'))]
    cards=''.join(f'''
    <a class="half" href="{r}{path(l,k)}"><img src="{r}{i}" width="{w}" height="{h}" alt=""><div><h2>{t}</h2><p>{d}</p><ul>{''.join(f'<li>{x}</li>' for x in tags)}</ul><b class="btn g">{b} →</b></div></a>''' for k,i,(w,h),t,d,tags,b in halves)
    body=f'''<section class="band entry" id="top"><div class="wrap">
  <p class="eyebrow">{T('Hong Kong · Hanoi · Ho Chi Minh City','越山海 · 见天地 · 归于心','Hong Kong · Hà Nội · TP. Hồ Chí Minh')}</p>
  <h1>{T('Stories that travel.<br><em>Spaces to come home to.</em>','书有远方，<br><em>心有归处。</em>','Những câu chuyện đi xa.<br><em>Những không gian để trở về.</em>')}</h1>
  <p class="lead">{T('Based in Hong Kong and Vietnam, we bring books to new readers and design spaces around the people who use them.','好的作品，值得跨越山海；好的空间，能够安放心之所向。从数字版权到空间设计，越极让创意跨越国界，也让美好融入日常。','Từ những trang sách vượt qua biên giới đến những không gian mang dấu ấn riêng, LEAP APEX đưa sáng tạo quốc tế đến gần hơn với đời sống Việt Nam.')}</p>
  <div class="halves">{cards}
  </div>
</div></section>

{private_band(l)}

{contact(l,'entry',T('Tell us what you have in mind','每一个构想，都始于一次交谈。','Mọi ý tưởng đều bắt đầu từ một cuộc trò chuyện.'),T('A title you’d like to share? A space you’d like to change? Write to us in English, Chinese or Vietnamese.','聊聊您珍视的作品，或心中描绘已久的空间。中文、英文、越南文，我们都听得懂。','Hãy kể chúng tôi nghe về tác phẩm bạn tâm đắc, hay không gian bạn vẫn hình dung trong tâm trí. Chúng tôi lắng nghe bằng tiếng Việt, tiếng Anh và tiếng Trung.'),T('Get in touch','讲讲您的故事','Bắt đầu câu chuyện của bạn'),T('General enquiry','综合咨询','Yêu cầu tư vấn'),T('Digital rights · Interiors','数字版权 · 室内设计','Bản quyền số · Nội thất'))}'''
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
