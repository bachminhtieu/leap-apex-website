const $=s=>document.querySelector(s),zh=document.documentElement.lang.startsWith('zh'),MAIL='jetty@leap-apex.com'
const menu=$('.menu'),nav=$('#links'),dialog=$('#enquiry'),form=$('#request'),sub=$('#subject'),notice=$('#status'),fallback=$('#fallback'),hint=notice.textContent

function toggle(on){menu.setAttribute('aria-expanded',on);nav.classList.toggle('open',on)}
menu.onclick=()=>toggle(!nav.classList.contains('open'))
nav.onclick=()=>toggle(false)
document.addEventListener('keydown',e=>{if(e.key==='Escape')toggle(false)})

// Email links with a subject open the enquiry form. Without dialog support they stay plain email links.
document.querySelectorAll('a[href^="mailto:"][href*="subject="]').forEach(a=>a.onclick=e=>{
  if(!dialog.showModal)return
  e.preventDefault()
  const s=new URL(a.href).searchParams.get('subject')
  if(sub.textContent!==s)form.reset()
  sub.textContent=s;notice.textContent=hint;fallback.classList.remove('on')
  if(s.includes(' — '))form.elements.namedItem('title').value=s.split(' — ')[0]
  dialog.showModal()
})
$('#enquiry .close').onclick=()=>dialog.close()

function draft(){
  const d=new FormData(form),none=zh?'待商议':'To be discussed'
  const rows=['title','market','medium'].map(n=>form.elements.namedItem(n).closest('label').querySelector('span').textContent+(zh?'：':': ')+(d.get(n)||none))
  return [zh?'Jetty 您好：':'Hello Jetty,','',sub.textContent,...rows,'',d.get('message'),'',zh?'此致':'Best regards,'].join('\n')
}
form.onsubmit=e=>{e.preventDefault();location.href='mailto:'+MAIL+'?subject='+encodeURIComponent(sub.textContent)+'&body='+encodeURIComponent(draft())}
$('#copy').onclick=async()=>{
  const t=(zh?'收件人：':'To: ')+MAIL+(zh?'\n主题：':'\nSubject: ')+sub.textContent+'\n\n'+draft()
  try{await navigator.clipboard.writeText(t);notice.textContent=zh?'草稿已复制，请粘贴到邮件应用。':'Draft copied. Paste it into your email app.'}
  catch{fallback.value=t;fallback.classList.add('on');fallback.select();notice.textContent=zh?'请选择并复制下方草稿。':'Select and copy the draft below.'}
}

const photo=$('#photo')
if(photo){
  document.querySelectorAll('.tile').forEach(t=>t.onclick=()=>{
    const i=t.querySelector('img').cloneNode();i.loading='eager'
    photo.querySelector('div').replaceChildren(i)
    photo.querySelector('p').textContent=i.alt+' · '+t.closest('article').querySelector('.tagline').textContent
    photo.showModal()
  })
  photo.querySelector('button').onclick=()=>photo.close()
}

// Figures come from stats.json, refreshed after each monthly scan. The numbers in the HTML are the fallback.
if($('[data-stat]'))fetch('stats.json',{cache:'no-cache'}).then(r=>r.ok?r.json():null).then(d=>{
  const pos=n=>Number.isInteger(n)&&n>0
  if(!d||!pos(d.titles)||!pos(d.markets)||!/^\d{4}-(0[1-9]|1[0-2])$/.test(d.asOf))return
  const [y,m]=d.asOf.split('-').map(Number)
  const v={titles:d.titles,markets:d.markets,asOf:zh?`${y}年${m}月`:new Date(y,m-1).toLocaleString('en-US',{month:'long',year:'numeric'})}
  document.querySelectorAll('[data-stat]').forEach(e=>e.textContent=v[e.dataset.stat])
}).catch(()=>{})
