const ROOMS=[
{id:'chairman',name:'The Chairman’s Room',hook:'Tea poured. Doors closed. Time to talk things through.',deep:'#1a1411'},
{id:'vault',name:'The Collector’s Vault',hook:'Every piece you love, in its best light.',deep:'#8c6f5e'},
{id:'club',name:'The Private Club',hook:'A few close friends. No last orders.',deep:'#14231e'},
{id:'museum',name:'The Family Museum',hook:'One day, someone will ask who wore that watch.',deep:'#3d3326'},
{id:'secret',name:'The Secret Room',hook:'Pull one book from the shelf. A whole room opens up.',deep:'#17131c'},
{id:'artist',name:'The Artist’s Retreat',hook:'Leave a canvas unfinished. It’ll be waiting for you tomorrow.',deep:'#3c3a36'},
{id:'cinema',name:'The Private Cinema',hook:'Lights down. The best seat in the house, every night.',deep:'#0d0d14'},
{id:'sunday',name:'The Sunday House',hook:'A table with room for everyone, and always one more.',deep:'#5a3e26'},
{id:'garage',name:'The Gentleman’s Garage',hook:'Some cars are worth admiring even when they’re standing still.',deep:'#1b1d20'},
{id:'grand',name:'The Grandparents’ Suite',hook:'A chair at just the right height. A light within easy reach.',deep:'#4e5a52'},
{id:'little',name:'The Little World',hook:'A room small enough for a child, big enough for a whole childhood.',deep:'#3f6f8f'},
{id:'signature',name:'The Signature Piece',hook:'Designed around you, down to the last detail.',deep:'#4a3626'},
{id:'library',name:'The Private Library',hook:'A thousand worlds. One room of your own.',deep:'#121c2e'}]
{
const BASE=document.currentScript.src
const $=id=>document.getElementById(id)
const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))
const R=id=>ROOMS.find(r=>r.id===id)
// The English text doubles as the key: choices and tracking stay in English, collection-vi.js and collection-zh.js hold what the visitor reads.
const L=window.LEAP_LANG||{},t=s=>L.text&&L.text[s]||s
const pic=(id,i)=>new URL(`rooms/${id}${i?'-2':''}.jpg`,BASE).href
const isPiece=r=>r.id==='signature'

/* ---------- room-specific choices ---------- */
const MAKE={
 library:['A reading chair made for my body','A wall for my growing collection','A window seat overlooking the garden','A hidden tea corner','My own personalised library seal'],
 secret:['A door hidden in a bookcase','A reading nook for one','Soft, warm candle-like light','A small bar or tea corner','Walls that keep the world out'],
 artist:['North light for painting','A wall for finished works','A place for every tool','A corner for music or writing','A sink and an easy-clean floor'],
 vault:['Cases sized to each bag','Watch winders and a safe','A central display island','Light that protects leather','A mirror and dressing area'],
 museum:['A gallery wall of family photos','Cases for heirlooms','A corner for our family story','A table for albums and letters','Light for every treasure'],
 garage:['Gallery lighting for the car','A lounge to sit and admire','A wall for tools and trophies','Room for a second car','A small bar'],
 chairman:['A long table for meetings','A tea ceremony corner','A wall for art or calligraphy','Screens that hide away','A private entrance'],
 club:['A bar built for my collection','A card or mahjong table','Deep sofas for long nights','A wine or cigar room','Sound for live music'],
 cinema:['Seats for the whole family','Walls tuned for sound','A snack and drinks bar','A starlit ceiling','A screen sized to the room'],
 sunday:['A table long enough for everyone','An open kitchen','Doors onto the garden','A corner for the grandparents','A corner for the kids'],
 grand:['A bed at the right height','A safe, easy bathroom','A sunny reading chair','Storage within easy reach','A quiet corner to rest or pray'],
 little:['A loft bed or hideaway','A climbing wall','Storage that grows with them','A reading tent','A wall to draw on'],
 signature:['My initials or family crest','A material from a place I love','A hidden drawer or detail','A size made for my space','A story carved into it']
}
const PIECES={library:['A reading chair','A bookcase','A writing desk','A library ladder','A reading lamp','Not sure yet'],signature:['A chair','A table','A cabinet','A bed','A desk','A lamp','Not sure yet'],_:['A chair','A table','A cabinet or bookcase','A bed','A lamp','Not sure yet']}
const STYLE={library:'Warm and classic',secret:'Bold and dramatic',artist:'Modern and minimal',vault:'Modern and minimal',museum:'Warm and classic',garage:'Modern and minimal',chairman:'Oriental and calm',club:'Warm and classic',cinema:'Bold and dramatic',sunday:'Warm and classic',grand:'Oriental and calm',little:'Playful and bright',signature:'Modern and minimal'}
const STYLES=['Warm and classic','Modern and minimal','Oriental and calm','Bold and dramatic','Playful and bright','Not sure yet']
const WHO=['Myself','My partner','My parents','My children','My friends and guests','A gift for someone']

/* ---------- tracking layer (GA4 / Meta Pixel / dataLayer). Never send name, email, phone or message text. ---------- */
window.dataLayer=window.dataLayer||[]
const T=(()=>{let st={};try{st=JSON.parse(localStorage.getItem('leapTrack')||'{}')}catch(e){}
  const q=new URLSearchParams(location.search),utm={}
  ;['utm_source','utm_medium','utm_campaign','utm_content','market'].forEach(k=>{if(q.get(k))utm[k]=q.get(k).slice(0,60)})
  const tz=(Intl.DateTimeFormat().resolvedOptions().timeZone||'')
  const TZ={'Asia/Ho_Chi_Minh':'VN','Asia/Saigon':'VN','Asia/Kuala_Lumpur':'MY','Asia/Kuching':'MY','Asia/Singapore':'SG','Asia/Jakarta':'ID','Asia/Makassar':'ID','Asia/Jayapura':'ID','Asia/Manila':'PH','Asia/Shanghai':'CN','Asia/Hong_Kong':'HK','Asia/Taipei':'TW','Asia/Bangkok':'TH'}
  const now=Date.now(),fresh=!st.last||now-st.last>30*60e3
  if(!st.first){st.first=now;st.visits=0;st.ref='L'+now.toString(36).toUpperCase().slice(-5)+Math.random().toString(36).slice(2,5).toUpperCase()}
  if(fresh)st.visits=(st.visits||0)+1
  if(Object.keys(utm).length){st.last_touch=utm;if(!st.first_touch)st.first_touch=utm}
  st.last=now;try{localStorage.setItem('leapTrack',JSON.stringify(st))}catch(e){}
  const lt=st.last_touch||{}
  const ft=st.first_touch||{}
  return{fresh,st,base:{utm_source:lt.utm_source||'(direct)',utm_medium:lt.utm_medium||'(none)',utm_campaign:lt.utm_campaign||'(none)',utm_content:lt.utm_content||'(none)',
    first_source:ft.utm_source||'(direct)',first_campaign:ft.utm_campaign||'(none)',first_content:ft.utm_content||'(none)',
    ad_market:(lt.market||ft.market||'(none)').toUpperCase(),visitor_region:TZ[tz]||'OTHER',visit_number:st.visits,days_since_first:Math.floor((now-st.first)/864e5)}}})()
const track=(event,data={})=>{const p={...T.base,...data};window.dataLayer.push({event,...p});if(window.gtag)gtag('event',event,p);if(window.fbq)fbq('trackCustom',event,p)}
if(T.fresh&&T.st.visits>1)track('return_visit')
const slug=t=>String(t).toLowerCase().replace(/[^a-z0-9]+/g,'_').replace(/^_|_$/g,'')

/* ---------- saved collection: ids + each room's design ---------- */
let saved=[],designs={}
try{const d=JSON.parse(localStorage.getItem('leapCollection2')||'{}');saved=(d.ids||[]).filter(R);designs=d.designs||{}}catch(e){}
const b64e=o=>btoa(unescape(encodeURIComponent(JSON.stringify(o)))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'')
const b64d=t=>JSON.parse(decodeURIComponent(escape(atob(t.replace(/-/g,'+').replace(/_/g,'/')))))
let shared=null
const hm=location.hash.match(/^#my=([\w-]+)/)
if(hm){try{shared=b64d(hm[1]);(shared.ids||[]).filter(R).forEach(id=>{if(!saved.includes(id))saved.push(id)});Object.assign(designs,shared.designs||{});track('shared_open',{collection_ids:(shared.ids||[]).join(','),collection_count:(shared.ids||[]).length})}catch(e){shared=null}}
const store=()=>{try{localStorage.setItem('leapCollection2',JSON.stringify({ids:saved,designs}))}catch(e){}}
const toggleSave=id=>{if(saved.includes(id)){saved=saved.filter(x=>x!==id)}else{saved.push(id);track('save_room',{collection_id:id})}store();sync()}
function sync(){
  document.querySelectorAll('.heart').forEach(b=>{const on=saved.includes(b.dataset.room);b.setAttribute('aria-pressed',on);b.textContent=on?'♥':'♡'})
  $('mybar').hidden=!saved.length;$('mycount').textContent=saved.length
}

/* ---------- cards ---------- */
const card=r=>`<article class="room" id="${r.id}" style="--c:${r.deep}">
  <div class="shots" tabindex="-1">${[0,1].map(i=>`<img src="${pic(r.id,i)}" width="1200" height="800" loading="lazy" alt="${esc(t(r.name))}, ${esc(t('concept'))} ${i+1}" data-room="${r.id}" data-i="${i}">`).join('')}</div>
  <span class="dots" aria-hidden="true"><i></i><i></i></span>
  <button type="button" class="heart" data-room="${r.id}" aria-pressed="false" aria-label="${esc(t('Save to my collection'))}: ${esc(t(r.name))}">♡</button>
  <div class="txt"><h3>${esc(t(r.name))}</h3><p class="hook">${esc(t(r.hook))}</p>
  <button type="button" class="mine" data-room="${r.id}">${esc(t('Make it mine'))}</button></div></article>`
const GROUPS=[['For your own world',['library','secret','artist']],['For your passions',['vault','museum','garage']],['For your guests',['chairman','club','cinema']],['For your family',['sunday','grand','little']],['Or start with one piece',['signature']]]
$('gal').innerHTML=GROUPS.map(g=>`<div class="grp"><h3>${esc(t(g[0]))}</h3></div>`+g[1].map(id=>card(R(id))).join('')).join('')

/* dots follow horizontal swipe */
document.addEventListener('scroll',e=>{const s=e.target;if(!s.classList||!s.classList.contains('shots'))return
  const i=Math.round(s.scrollLeft/s.clientWidth);s.parentNode.querySelectorAll('.dots i').forEach((d,k)=>d.classList.toggle('on',k===i))},true)
const initDots=()=>document.querySelectorAll('.dots').forEach(d=>d.firstElementChild.classList.add('on'))

/* ---------- wishes ---------- */
// name for tracking, photo, rooms, and the wording shown when it differs
const WISH=[
 ['Time for myself','library',['library','secret','artist','signature'],'Time to myself'],
 ['Evenings with friends','club',['club','cinema','garage','chairman']],
 ['Moments with my family','sunday',['sunday','museum','grand','little'],'Family gatherings'],
 ['Space for my passions','vault',['vault','artist','garage','library'],'A favourite pursuit'],
 ['Something nobody else owns','signature',['signature','vault','museum'],'Collecting rare pieces'],
 ['A little more magic every day','secret',['secret','little','cinema'],'A little everyday magic']]
const on=new Set()
$('wishes').innerHTML=WISH.map((w,i)=>`<button type="button" aria-pressed="false" data-i="${i}"><img src="${pic(w[1])}" alt="" loading="lazy"><span>${esc(t(w[3]||w[0]))}</span></button>`).join('')
$('wishes').onclick=e=>{const b=e.target.closest('button');if(!b)return
  const i=+b.dataset.i;on.has(i)?on.delete(i):on.add(i);b.setAttribute('aria-pressed',on.has(i))
  const score={};[...on].forEach(i=>WISH[i][2].forEach((id,k)=>{score[id]=(score[id]||0)+10-k}))
  const top=Object.keys(score).sort((a,b)=>score[b]-score[a]).slice(0,3)
  $('foryou').hidden=!top.length
  if(on.has(i))track('wish_select',{wish_id:slug(WISH[i][0]),wish_ids:[...on].map(i=>slug(WISH[i][0])).join(',')});$('picks').innerHTML=top.map(id=>card(R(id))).join('');sync();initDots()
}

/* ---------- lightbox ---------- */
let lbRoom=null,lbI=0
const lbShow=()=>{$('lbimg').src=pic(lbRoom.id,lbI);$('lbimg').alt=t(lbRoom.name)+', '+t('concept');$('lbcap').textContent=t(lbRoom.name)+' · '+t('Concept')+' '+(lbI+1)+'/2'}
$('lbprev').onclick=$('lbnext').onclick=()=>{lbI=1-lbI;lbShow()}
$('lb').querySelector('.close').onclick=()=>$('lb').close()
$('lb').onclick=e=>{if(e.target.id==='lb')$('lb').close()}

/* ---------- make it mine ---------- */
const M=$('mine'),F=$('mineform')
let room=null,step=1
const POSS={'Myself':'my','My partner':'their','My parents':'their','My children':'their','My friends and guests':'our','A gift for someone':'their'}
function adapt(s,who){if(L.text)return t(s)
  const p=POSS[who]||'my';if(p==='my')return s
  s=s.replace('made for my body',p==='our'?'made for long conversations':'tailored to their comfort')
  const S=p==='their'?'they':'we'
  return s.replace(/\bMy\b/g,p[0].toUpperCase()+p.slice(1)).replace(/\bmy\b/g,p).replace(/\bI\b/g,S)}
const who=()=>F.querySelector('[name=for]:checked')?.value||'Myself'
const opts=(q,list,type,pre)=>{const el=F.querySelector(`[data-q="${q}"]`),keep=new FormData(F).getAll(q)
  el.innerHTML=list.map((v,i)=>{const on=Array.isArray(pre)?pre.includes(v):v===pre;return`<label><input type="${type}" name="${q}" value="${esc(v)}" ${on?'checked':''}><span>${esc(q==='change'?adapt(v,who()):t(v))}</span></label>`}).join('')}
const val=k=>new FormData(F).getAll(k).join(', ')
const cfg=()=>({for:who(),scope:isPiece(room)?'One piece':val('scope'),piece:val('piece'),change:new FormData(F).getAll('change'),style:val('style')})
const one=c=>isPiece(room)||c.scope==='One piece from this room'
function openMine(r){room=r;step=1
  const d=designs[r.id]||{}
  $('mineh').textContent=L.text?t(r.name):isPiece(r)?'Your Signature Piece':'Your '+r.name.replace(/^The /,'')
  $('mineimg').src=pic(r.id);$('mineimg').alt=t(r.name)+', '+t('concept')
  $('whoq').textContent=t(isPiece(r)?'Who is this piece for?':'Who will enjoy this space?')
  opts('for',WHO,'radio',d.for||'Myself')
  opts('scope',['The whole room','One piece from this room','Not sure yet'],'radio',d.scope&&d.scope!=='One piece'?d.scope:'The whole room')
  opts('piece',PIECES[r.id]||PIECES._,'radio',d.piece||'Not sure yet')
  opts('change',MAKE[r.id],'checkbox',d.change||[])
  opts('style',STYLES,'radio',d.style||STYLE[r.id])
  $('scopebox').hidden=isPiece(r);$('piecebox').hidden=!one(cfg())
  track('personalise_start',{collection_id:r.id});show()
  M.showModal?M.showModal():location.href='mailto:jetty@leap-apex.com?subject='+encodeURIComponent(t('Make it mine')+': '+t(r.name))}
F.addEventListener('change',e=>{
  if(e.target.name==='scope')track('scope_select',{collection_id:room.id,scope:e.target.value==='One piece from this room'?'one_piece':slug(e.target.value)})
  if(e.target.name==='piece')track('piece_select',{collection_id:room.id,piece:slug(e.target.value)})
  if(e.target.name==='style')track('style_select',{collection_id:room.id,design_style:slug(e.target.value)})
  if(e.target.name==='change'&&e.target.checked)track('personalise_detail',{collection_id:room.id,detail:slug(e.target.value)})
  if(e.target.name==='for')track('recipient_select',{collection_id:room.id,recipient:slug(e.target.value)})
  if(e.target.name==='scope')$('piecebox').hidden=e.target.value!=='One piece from this room'
  if(e.target.name==='for')F.querySelectorAll('[data-q=change] label').forEach(l=>{l.querySelector('span').textContent=adapt(l.querySelector('input').value,who())})})
const lc=t=>t.charAt(0).toLowerCase()+t.slice(1)
const list=a=>a.length<2?a.join(''):a.slice(0,-1).join(', ')+' and '+a[a.length-1]
const POEM={'Myself':'Created for the life you love.','My partner':'Created for the one who shares your life.','My parents':'Created for the people who taught you to dream.','My children':'Created for dreams that are only beginning.','My friends and guests':'Created for nights worth remembering.','A gift for someone':'Created for someone who has everything, except this.'}
const FOR={'Myself':'Just for you.','My partner':'For your partner.','My parents':'A gift for your parents.','My children':'For your children.','My friends and guests':'For the people you love to host.','A gift for someone':'A gift, designed for one person.'}
function show(){
  F.querySelectorAll('.step').forEach(s=>s.hidden=+s.dataset.s!==step)
  $('minestep').textContent=t('Step')+' '+step+'/4'
  $('back').hidden=step===1;$('next').hidden=step===4;$('finish').hidden=step!==4
  if(step===4){const c=cfg(),w=c.for,pieceTxt=c.piece&&c.piece!=='Not sure yet'?lc(c.piece):'one piece'
    const bits=c.change.map(x=>lc(adapt(x,w)))
    const start=L.story?'':one(c)?`${pieceTxt.replace(/^a /,'A ')}, designed only for ${w==='Myself'?'you':w==='My friends and guests'?'your home':'them'}`:`${room.name.replace(/^The /,'A ').replace(/^A ([AEIOU])/,'An $1')} shaped around ${w==='Myself'?'you':w==='My friends and guests'?'your guests':'them'}`
    const story=L.story?L.story(one(c)?c.piece&&c.piece!=='Not sure yet'?t(c.piece):t('one piece'):t(room.name),w,bits):start+(bits.length?', with '+list(bits):'')+'.'
    $('dcard').innerHTML=`<p class="k">${esc(t('Your private design'))}</p><h3>${esc($('mineh').textContent)}</h3><p class="poem">${esc(t(POEM[w]))}</p><p class="for">${esc(t(FOR[w]))}</p><p class="story">${esc(story)}</p><p class="tag">${esc(t(c.style))} · ${esc(t('Personalised design'))}</p>`
    $('summary').innerHTML=[['For',t(w)],['Scope',t(one(c)?(c.piece||'One piece'):c.scope)],['Make it yours',c.change.map(x=>adapt(x,w)).join(', ')||t('Open to your ideas')],['Atmosphere',t(c.style)]].map(r=>`<li><b>${esc(t(r[0]))}</b><span>${esc(r[1])}</span></li>`).join('')
    $('savemine').textContent=saved.includes(room.id)&&designs[room.id]?'♥ '+t('Design saved'):'♡ '+t('Save my design')}
  track('personalise_step',{collection_id:room.id,step})
  F.querySelector('.close').focus()
}
$('next').onclick=()=>{step++;show()}
$('back').onclick=()=>{step--;show()}
$('savemine').onclick=()=>{designs[room.id]=cfg();if(!saved.includes(room.id))saved.push(room.id);store();sync();track('save_design',designParams(room.id,designs[room.id]));$('savemine').textContent='♥ '+t('Design saved')}
F.querySelector('.close').onclick=()=>M.close()
const designParams=(id,c)=>({collection_id:id,design_style:slug(c.style),scope:isPiece(R(id))||c.scope==='One piece from this room'?'one_piece':slug(c.scope),piece:c.piece&&c.piece!=='Not sure yet'?slug(c.piece):'(none)',recipient:slug(c.for),details:(c.change||[]).map(slug).join(','),detail_count:(c.change||[]).length})
// Same order as the form's hidden service list
const MEDIUM=['Talk to a designer','Private space','Signature piece','Bespoke gift','Foshan workshop visit']
let curLead={}
function enquire(subject,whoV,medium,message,ctx={}){curLead=ctx
  const go=$('minego');go.href='mailto:jetty@leap-apex.com?subject='+encodeURIComponent(subject);go.click()
  const en=$('request');en.elements.namedItem('title').value=whoV&&t(whoV)
  const set=(n,v)=>{const el=en.elements.namedItem(n);if(el)el.value=v||''}
  set('lead_ref',T.st.ref);set('collection_id',ctx.collection_ids||ctx.collection_id||'');set('design_style',ctx.design_style||'');set('scope',ctx.scope||'')
  set('utm_source',T.base.utm_source);set('utm_campaign',T.base.utm_campaign);set('utm_content',T.base.utm_content);set('ad_market',T.base.ad_market);set('first_source',T.base.first_source);set('first_campaign',T.base.first_campaign);set('first_content',T.base.first_content)
  en.elements.namedItem('medium').selectedIndex=MEDIUM.indexOf(medium);en.elements.namedItem('message').value=message
  track('enquiry_open',{collection_id:curLead.collection_id||'(general)',scope:curLead.scope||'(none)',design_style:curLead.design_style||'(none)'})
}
const describe=(id,c)=>{const r=R(id);if(!c)return t(r.name)
  const pc=isPiece(r)||c.scope==='One piece from this room'
  const row=(k,v)=>'\n  '+t(k)+': '+v
  return t(r.name)+row('For',t(c.for))+row('Scope',t(pc?(c.piece||'One piece'):c.scope))+(c.change&&c.change.length?row('Details',c.change.map(x=>adapt(x,c.for)).join(', ')):'')+row('Atmosphere',t(c.style))}
F.onsubmit=e=>{e.preventDefault();designs[room.id]=cfg();store();M.close()
  const c=designs[room.id]
  enquire(t('Make it mine')+': '+t(room.name),c.for,one(c)?'Signature piece':(c.for==='A gift for someone'?'Bespoke gift':'Private space'),
   t('Design')+': '+describe(room.id,c)+(saved.filter(x=>x!==room.id).length?'\n\n'+t('Also in my collection')+':\n'+saved.filter(x=>x!==room.id).map(x=>describe(x,designs[x])).join('\n'):''),{...designParams(room.id,c),collection_ids:saved.includes(room.id)?saved.join(','):room.id})
}

/* ---------- my collection ---------- */
function openMy(){
  $('mylist').innerHTML=saved.map(id=>{const r=R(id),d=designs[id];return`<div class="myi"><img src="${pic(id)}" alt=""><span>${esc(t(r.name))}<small>${esc(d?t(d.for)+' · '+t(d.style):t('Not personalised yet'))}</small><button type="button" class="linkish" data-edit="${id}">${esc(t(d?'Edit design':'Make it mine'))}</button></span><button type="button" data-rm="${id}" aria-label="${esc(t('Remove'))} ${esc(t(r.name))}">×</button></div>`}).join('')||`<p>${esc(t('Tap ♡ on any room to add it here.'))}</p>`
  const n=['','One idea','Two ideas','Three ideas','Four ideas','Five ideas'][saved.length]||saved.length+' ideas'
  $('mytag').innerHTML=saved.length?`<em>${L.count?L.count(saved.length):n+'. One home. Entirely yours.'}</em>`:'';$('mystatus').textContent=''
  $('my').showModal()}
$('mybar').onclick=openMy
$('my').querySelector('.close').onclick=()=>$('my').close()
$('mylist').onclick=e=>{const b=e.target.closest('[data-rm]');if(b){toggleSave(b.dataset.rm);delete designs[b.dataset.rm];store();saved.length?openMy():$('my').close();return}
  const ed=e.target.closest('[data-edit]');if(ed){$('my').close();openMine(R(ed.dataset.edit))}}
$('myshare').onclick=async()=>{
  const url=location.href.split('#')[0]+'#my='+b64e({ids:saved,designs:Object.fromEntries(saved.filter(x=>designs[x]).map(x=>[x,designs[x]]))})
  const text=t('My LEAP APEX private collection')+': '+saved.map(x=>t(R(x).name)).join(', ')
  track('share_collection',{collection_ids:saved.join(','),collection_count:saved.length})
  try{if(navigator.share){await navigator.share({title:t('My private collection'),text,url});return}
    await navigator.clipboard.writeText(url);$('mystatus').textContent=t('Link copied. Send it to anyone you like.')}catch(e){$('mystatus').textContent=url}}
$('myask').onclick=()=>{$('my').close();enquire(t('My private collection'),'','Private space',t('My private collection')+':\n'+saved.map(x=>describe(x,designs[x])).join('\n'),{collection_ids:saved.join(','),collection_id:saved[0]})}

/* ---------- clicks ---------- */
document.addEventListener('click',e=>{
  const h=e.target.closest('.heart');if(h){toggleSave(h.dataset.room);return}
  const m=e.target.closest('.room .mine');if(m){openMine(R(m.dataset.room));return}
  const im=e.target.closest('.shots img');if(im&&$('lb').showModal){lbRoom=R(im.dataset.room);lbI=+im.dataset.i;lbShow();$('lb').showModal();track('view_image',{collection_id:lbRoom.id,image:lbI+1})}
})
/* collection seen: 60% on screen for 1 second, once per visit */
const seen=new Set(),timers={}
if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>es.forEach(en=>{const id=en.target.id
  if(en.isIntersecting){timers[id]=setTimeout(()=>{if(!seen.has(id)){seen.add(id);track('view_collection',{collection_id:id})}},1000)}else clearTimeout(timers[id])}),{threshold:.6})
  document.querySelectorAll('#gal .room').forEach(r=>io.observe(r))}
/* successful lead: site.js writes the data-sent text into #status */
{const fm=$('request'),stt=$('status');let sent=false
 new MutationObserver(()=>{if(!sent&&stt.textContent.trim()===fm.dataset.sent){sent=true
   track('generate_lead',{collection_id:curLead.collection_id||'(general)',collection_ids:curLead.collection_ids||'',scope:curLead.scope||'(none)',design_style:curLead.design_style||'(none)',lead_ref:T.st.ref})}}).observe(stt,{childList:true,characterData:true,subtree:true})}
/* direct contact: phone, WhatsApp, Zalo, WeChat (no number or name is sent) */
const ch=h=>/^tel:/.test(h)?'phone':/wa\.me/.test(h)?'whatsapp':/zalo\.me/.test(h)?'zalo':/wechat|weixin/.test(h)?'wechat':/^mailto:/.test(h)?'email':''
document.addEventListener('click',e=>{const a=e.target.closest('a[href]');if(!a)return;const c=ch(a.getAttribute('href'));if(!c||a.id==='minego'||a.dataset.pick)return
  track('contact_click',{channel:c,collection_id:curLead.collection_id||(saved[0]||'(general)'),lead_ref:T.st.ref})},true)
/* WhatsApp opens with the visitor's reference, so a chat lead can be matched to its ad */
document.querySelectorAll('a[href^="https://wa.me/"]').forEach(a=>{a.href=a.href.split('?')[0]+'?text='+encodeURIComponent(t('Hello LEAP APEX, I would like to talk about a private collection.')+' (Ref '+T.st.ref+')')})
document.querySelectorAll('a[data-pick]:not(#minego),.contact .acts a[href^="mailto:"]').forEach(a=>a.addEventListener('click',()=>{if(!curLead.collection_id)return;curLead={};['title','collection_id','design_style','scope'].forEach(n=>$('request').elements.namedItem(n).value='');$('request').elements.namedItem('message').value=''}))
sync();initDots()
if(shared){setTimeout(openMy,500)}
}
