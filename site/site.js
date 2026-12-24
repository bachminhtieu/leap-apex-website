const $=s=>document.querySelector(s),MAIL='jetty@leap-apex.com',base=document.currentScript.src
const menu=$('.menu'),nav=$('#links'),dialog=$('#enquiry'),form=$('#request'),sub=$('#subject'),notice=$('#status'),hint=notice.textContent,send=form.querySelector('[type=submit]')

function toggle(on){menu.setAttribute('aria-expanded',on);nav.classList.toggle('open',on)}
menu.onclick=()=>toggle(!nav.classList.contains('open'))
nav.onclick=()=>toggle(false)
document.addEventListener('keydown',e=>{if(e.key==='Escape')toggle(false)})

let picked=0
// Email links with a subject open the enquiry form. Without dialog support they stay plain email links.
document.querySelectorAll('a[href^="mailto:"][href*="subject="]').forEach(a=>a.onclick=e=>{
  if(!dialog.showModal)return
  e.preventDefault()
  const s=new URL(a.href).searchParams.get('subject')
  const pick=+a.dataset.pick||0
  if(sub.textContent!==s||picked!==pick){form.reset();form.medium.selectedIndex=picked=pick}
  sub.textContent=form.subject.value=s;notice.textContent=hint;send.disabled=false
  if(s.includes(' — '))form.elements.namedItem('title').value=s.split(' — ')[0]
  dialog.showModal()
})
$('#enquiry .close').onclick=()=>dialog.close()

// Netlify stores each request. If sending fails, the visitor can send the same text by email.
form.onsubmit=async e=>{
  e.preventDefault();send.disabled=true;notice.textContent=form.dataset.sending
  try{
    const r=await fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(form)).toString()})
    if(!r.ok)throw r.status
    notice.textContent=form.dataset.sent
  }catch{notice.textContent=form.dataset.failed;send.disabled=false}
}
$('#bymail').onclick=()=>{
  const rows=[...form.querySelectorAll('label:not([hidden] label)')].map(l=>[l.querySelector('span').textContent,l.querySelector('input,select,textarea').value]).filter(r=>r[1])
  location.href='mailto:'+MAIL+'?subject='+encodeURIComponent(sub.textContent)+'&body='+encodeURIComponent(rows.map(r=>r.join(': ')).join('\n'))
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
if($('[data-stat]'))fetch(new URL('stats.json',base),{cache:'no-cache'}).then(r=>r.ok?r.json():null).then(d=>{
  const pos=n=>Number.isInteger(n)&&n>0
  if(!d||!pos(d.titles)||!pos(d.markets))return
  document.querySelectorAll('[data-stat]').forEach(e=>e.textContent=d[e.dataset.stat])
}).catch(()=>{})
