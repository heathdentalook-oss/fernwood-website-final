from common import *
from pages_site import phero

BOOK_CSS = '''<style>
.bk{display:grid;grid-template-columns:1.35fr 1fr;gap:28px;align-items:start}
.bk>*{min-width:0}
.app{background:#fff;border:1px solid var(--line);border-radius:24px;overflow:hidden}
.prog{display:flex;gap:6px;padding:18px 24px 0}
.prog span{flex:1;height:6px;border-radius:9px;background:var(--line)}
.prog span.on{background:var(--fern)}
.stp{padding:22px 24px 26px;display:grid;gap:16px}
.stp h2{font-size:30px!important}
.opts2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.opt2{font:inherit;text-align:left;border:2px solid var(--line);border-radius:16px;padding:14px 16px;background:#fff;cursor:pointer;color:var(--navy);display:flex;gap:12px;align-items:flex-start}
.opt2:hover{border-color:var(--fern)}
.opt2[aria-pressed="true"]{border-color:var(--fern);background:var(--fern-tint)}
.opt2 b{display:block;font-size:17px}.opt2 small{display:block;color:var(--muted);font-size:14px}
.opt2 .tg{background:var(--orange);color:#fff;border-radius:999px;font-size:12px;font-weight:800;padding:2px 8px;margin-left:6px}
.days{display:flex;gap:8px;overflow-x:auto;padding-bottom:6px;scrollbar-width:thin}
.day{font:inherit;flex:0 0 auto;border:2px solid var(--line);border-radius:14px;background:#fff;padding:10px 14px;cursor:pointer;text-align:center;color:var(--navy);min-width:84px}
.day b{display:block;font-size:20px}.day small{display:block;font-size:13px;color:var(--muted)}
.day[aria-pressed="true"]{border-color:var(--fern);background:var(--fern-tint)}
.day .late{color:var(--orange-dark);font-weight:800}
.slots{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.slot{font:inherit;font-weight:600;border:2px solid var(--line);border-radius:12px;background:#fff;padding:10px 4px;cursor:pointer;color:var(--navy);font-variant-numeric:tabular-nums}
.slot[aria-pressed="true"]{border-color:var(--orange);background:#FFF1E7}
.slot:disabled{opacity:.35;cursor:not-allowed;text-decoration:line-through}
.nav2{display:flex;justify-content:space-between;gap:10px}
.sum{background:var(--cream);border-radius:16px;padding:14px 16px;font-size:16px;display:grid;gap:4px}
.done{text-align:center;justify-items:center}
.done .big{width:76px;height:76px;border-radius:50%;background:var(--fern);color:#fff;display:grid;place-items:center}
.done .big svg{width:40px;height:40px}
.next{display:grid;gap:10px;text-align:left;width:100%}
.next div{display:flex;gap:12px;align-items:flex-start;background:var(--cream);border-radius:14px;padding:12px 14px}
.next b{display:block}
.flow{background:var(--navy);color:#fff;border-radius:24px;padding:24px;display:grid;gap:14px;position:sticky;top:96px}
.flow h3{font-family:var(--serif);font-weight:400;font-size:26px}
.flow p{color:#C9D3E6!important;font-size:15px}
.mode{display:flex;background:rgba(255,255,255,.1);border-radius:999px;padding:4px}
.mode button{flex:1;font:inherit;font-weight:700;font-size:14px;border:0;border-radius:999px;padding:8px 10px;background:none;color:#C9D3E6;cursor:pointer}
.mode button[aria-pressed="true"]{background:#fff;color:var(--navy)}
.nodes{list-style:none;padding:0;display:grid;gap:0}
.nodes li{display:grid;grid-template-columns:34px 1fr;gap:12px;padding-bottom:14px;position:relative;opacity:.45;transition:opacity .3s}
.nodes li::after{content:"";position:absolute;left:16px;top:34px;bottom:0;width:2px;background:rgba(255,255,255,.2)}
.nodes li:last-child::after{display:none}
.nodes li.lit{opacity:1}
.nodes i{width:34px;height:34px;border-radius:50%;background:rgba(255,255,255,.12);display:grid;place-items:center;font-style:normal;font-weight:800;font-size:14px}
.nodes li.lit i{background:var(--mint);color:var(--navy)}
.nodes b{display:block;font-size:16px}
.nodes small{display:block;font-size:14px;color:#C9D3E6;line-height:1.4}
.nodes code{background:rgba(255,255,255,.12);border-radius:6px;padding:1px 6px;font-size:12.5px}
.emerg-bar{display:none;background:var(--alert-tint);border-radius:14px;padding:12px 14px;gap:10px;align-items:center;justify-content:space-between;flex-wrap:wrap}
.emerg-bar.on{display:flex}
@container site (max-width:900px){.bk{grid-template-columns:1fr}.flow{position:static}}
@container site (max-width:620px){.opts2{grid-template-columns:1fr}.slots{grid-template-columns:repeat(3,1fr)}.stp{padding:18px}}
</style>'''

def book():
    svcs = [("checkup", "Checkup & cleaning", "Exam, X-rays if needed, cleaning", ""), ("emergency", "Tooth pain or emergency", "Same day whenever we can", ""),
            ("kids", "Children's visit", "First visits from age one", ""), ("whitening", "GLO teeth whitening", "Professional whitening", "50% off"),
            ("implants", "Implant consultation", "Replace a missing tooth", "New"), ("invisalign", "Invisalign consultation", "Clear aligner check", ""),
            ("other", "Something else", "Fillings, crowns, dentures and more", "")]
    s1 = "".join(f'<button class="opt2" data-svc="{k}" aria-pressed="false"><span><b>{t}{f"<span class=tg>{g}</span>" if g else ""}</b><small>{d}</small></span></button>' for k, t, d, g in svcs)
    app = f'''<div class="app" id="app"><div class="prog" aria-hidden="true"><span class="on"></span><span></span><span></span><span></span></div>
<div class="stp" data-step="1"><span class="eyebrow">Step 1 of 4</span><h2>What do you need?</h2><div class="opts2">{s1}</div></div>
<div class="stp" data-step="2" hidden><span class="eyebrow">Step 2 of 4</span><h2>A bit about you</h2>
<div class="opts2"><button class="opt2" data-pt="new" aria-pressed="false"><span><b>New patient</b><small>First time at Fernwood</small></span></button><button class="opt2" data-pt="existing" aria-pressed="false"><span><b>Existing patient</b><small>Including Dr. Shier's patients</small></span></button></div>
<p style="font-weight:700;margin-top:4px">How will you pay?</p><div class="opts2"><button class="opt2" data-pay="insurance" aria-pressed="false"><span><b>Dental insurance</b><small>We bill it directly</small></span></button><button class="opt2" data-pay="cdcp" aria-pressed="false"><span><b>CDCP</b><small>Canadian Dental Care Plan</small></span></button><button class="opt2" data-pay="self" aria-pressed="false"><span><b>No insurance</b><small>We explain costs first</small></span></button><button class="opt2" data-pay="unsure" aria-pressed="false"><span><b>Not sure</b><small>We'll help you check</small></span></button></div>
<div class="nav2"><button class="btn line sm" data-back>Back</button><button class="btn go sm" data-next disabled>Next: pick a time</button></div></div>
<div class="stp" data-step="3" hidden><span class="eyebrow">Step 3 of 4</span><h2>Pick a time</h2>
<div class="emerg-bar" id="emerg-bar"><span><b>In pain right now?</b> Call and we'll fit you in today if we can.</span><a class="btn alert sm" href="tel:{C["telh"]}" data-cta="call" data-loc="book-emergency">{ic("phone")}Call now</a></div>
<div class="days" id="days" role="group" aria-label="Day"></div><div class="slots" id="slots" role="group" aria-label="Time"></div>
<p class="fine muted" style="font-size:14px">Times shown in Mississauga time. {note("Demo openings. Live openings come from Akitu.")}</p>
<div class="nav2"><button class="btn line sm" data-back>Back</button><button class="btn go sm" data-next disabled>Next: your details</button></div></div>
<form class="stp" data-step="4" hidden novalidate><span class="eyebrow">Step 4 of 4</span><h2>Your details</h2><div class="sum" id="sum"></div>
<div class="form" style="border:0;padding:0"><div class="row2"><label>First name<input id="b-first" autocomplete="given-name" required></label><label>Last name<input id="b-last" autocomplete="family-name" required></label></div>
<div class="row2"><label>Mobile<input id="b-tel" type="tel" inputmode="tel" autocomplete="tel" required></label><label>Email (optional)<input id="b-email" type="email" autocomplete="email"></label></div>
<label class="check"><input id="b-sms" type="checkbox" checked> Text me my confirmation and reminders. Reply STOP any time.</label></div>
<div class="nav2"><button class="btn line sm" type="button" data-back>Back</button><button class="btn go" type="submit" data-cta="book-submit">{CTA}</button></div></form>
<div class="stp done" data-step="5" hidden><span class="big">{ic("check")}</span><h2 id="done-h">You're booked</h2><p id="done-p"></p>
<div class="next" id="done-next"></div><div class="btns" style="justify-content:center"><a class="btn line" href="{C["maps"]}" target="_blank" rel="noopener">{ic("pin")}Directions</a><a class="btn go" href="home.html">Back to home</a></div></div></div>'''
    flow = f'''<aside class="flow" aria-labelledby="fl-h"><h3 id="fl-h">Where your booking goes</h3><p>This panel is for the team. It lights up as the patient moves through the steps.</p>
<div class="mode" role="group" aria-label="Booking system"><button data-mode="akitu" aria-pressed="true">When Akitu is live</button><button data-mode="request" aria-pressed="false">Until then</button></div>
<ol class="nodes" id="nodes-akitu"><li data-at="1"><i>1</i><span><b>Fernwood website</b><small>Patient picks a service, says new or existing and how they pay. Event <code>book_start</code></small></span></li>
<li data-at="3"><i>2</i><span><b>Akitu online booking</b><small>Shows real openings from Fernwood's schedule and holds the slot</small></span></li>
<li data-at="5"><i>3</i><span><b>Appointment saved in the practice software</b><small>No phone call needed to confirm. Record Maps can be retired (Dr. Sam, Nov 25)</small></span></li>
<li data-at="5"><i>4</i><span><b>Go High Level, Fernwood sub-account</b><small>Contact created with tags: service, new or existing, insurance, source (Google, Meta, website)</small></span></li>
<li data-at="5"><i>5</i><span><b>AI assistant texts the patient</b><small>Confirmation, new patient forms link, reminders 2 days and 2 hours before</small></span></li>
<li data-at="5"><i>6</i><span><b>Central PCC dashboard</b><small>Booking shows in one place with Google and Meta leads. Events <code>book_complete</code> and Meta <code>Lead</code></small></span></li></ol>
<ol class="nodes" id="nodes-request" hidden><li data-at="1"><i>1</i><span><b>Fernwood website</b><small>Same four steps. The patient picks a preferred time</small></span></li>
<li data-at="5"><i>2</i><span><b>GHL form "Contact us"</b><small>Israa's form for Fernwood, ID <code>Z4gTnE9oYUdkN8NFCwj6</code>, or our form sent to a GHL webhook</small></span></li>
<li data-at="5"><i>3</i><span><b>Instant text to the patient</b><small>"Thanks, we got your request for {{day}} at {{time}}. We'll confirm shortly."</small></span></li>
<li data-at="5"><i>4</i><span><b>Task for the PCC team</b><small>They confirm the time in the practice software and reply by text or call</small></span></li>
<li data-at="5"><i>5</i><span><b>Confirmed, then reminders</b><small>The button should read "Request a Visit" in this mode (Israa)</small></span></li></ol></aside>'''
    js = '''<script>
(function(){const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const st={svc:null,pt:null,pay:null,day:null,time:null,mode:'akitu'};
const NAMES={checkup:'Checkup & cleaning',emergency:'Tooth pain or emergency',kids:"Children's visit",whitening:'GLO teeth whitening (50% off)',implants:'Implant consultation',invisalign:'Invisalign consultation',other:'Something else'};
const H=window.FW_HOURS;
function go(n){$$('#app .stp').forEach(s=>s.hidden=+s.dataset.step!==n);$$('.prog span').forEach((p,i)=>p.classList.toggle('on',i<Math.min(n,4)));lite(n);const a=$('#app');if(n>1&&a.getBoundingClientRect().top<0)a.scrollIntoView({behavior:'smooth'});if(window.dataLayer)dataLayer.push({event:'book_step',step:n})}
function lite(n){$$('.nodes li').forEach(li=>li.classList.toggle('lit',n>=+li.dataset.at))}
function press(btns,b){btns.forEach(x=>x.setAttribute('aria-pressed',String(x===b)))}
const s1=$$('[data-svc]');s1.forEach(b=>b.addEventListener('click',()=>{press(s1,b);st.svc=b.dataset.svc;$('#emerg-bar').classList.toggle('on',st.svc==='emergency');setTimeout(()=>go(2),180)}));
const pt=$$('[data-pt]'),pay=$$('[data-pay]');
function chk2(){$('[data-step="2"] [data-next]').disabled=!(st.pt&&st.pay)}
pt.forEach(b=>b.addEventListener('click',()=>{press(pt,b);st.pt=b.dataset.pt;chk2()}));pay.forEach(b=>b.addEventListener('click',()=>{press(pay,b);st.pay=b.dataset.pay;chk2()}));
$$('[data-next]').forEach(b=>b.addEventListener('click',()=>{const n=+b.closest('.stp').dataset.step;if(n===2)days();if(n===3)summary();go(n+1)}));
$$('[data-back]').forEach(b=>b.addEventListener('click',()=>go(+b.closest('.stp').dataset.step-1)));
function fmt(m){let h=Math.floor(m/60),mm=m%60,ap=h>=12?'pm':'am';h=h%12||12;return h+':'+String(mm).padStart(2,'0')+' '+ap}
function days(){const box=$('#days');box.innerHTML='';const d0=new Date();let made=0;for(let i=0;made<8&&i<21;i++){const d=new Date(d0.getFullYear(),d0.getMonth(),d0.getDate()+i);const w=d.getDay();if(!H[w])continue;made++;
 const b=document.createElement('button');b.className='day';b.type='button';b.setAttribute('aria-pressed','false');b.dataset.i=i;b.innerHTML='<small>'+d.toLocaleDateString('en-CA',{weekday:'short'})+'</small><b>'+d.getDate()+'</b><small'+(w===window.FW_LATE.d?' class="late">till '+window.FW_LATE.t:'>'+d.toLocaleDateString('en-CA',{month:'short'}))+'</small>';
 b.addEventListener('click',()=>{press($$('.day'),b);st.day=d;st.time=null;slots(d,i);chkd()});box.appendChild(b)}
 const first=box.querySelector('.day');if(first)first.click()}
function slots(d,i){const box=$('#slots');box.innerHTML='';const h=H[d.getDay()];let seed=d.getDate()*7+d.getMonth();
 for(let m=h[0];m<=h[1]-60;m+=30){seed=(seed*9301+49297)%233280;const taken=(seed/233280)<.38;const b=document.createElement('button');b.type='button';b.className='slot';b.textContent=fmt(m);b.disabled=taken||(i===0&&m<(new Date().getHours()*60+new Date().getMinutes()+60));b.setAttribute('aria-pressed','false');
 b.addEventListener('click',()=>{press($$('.slot'),b);st.time=fmt(m);chkd()});box.appendChild(b)}}
function chkd(){$('[data-step="3"] [data-next]').disabled=!(st.day&&st.time)}
function when(){return st.day.toLocaleDateString('en-CA',{weekday:'long',month:'long',day:'numeric'})+' at '+st.time}
function summary(){$('#sum').innerHTML='<b>'+NAMES[st.svc]+'</b><span>'+when()+'</span><span>'+(st.pt==='new'?'New patient':'Existing patient')+' · '+({insurance:'Dental insurance',cdcp:'CDCP',self:'No insurance',unsure:'Not sure about coverage'})[st.pay]+'</span>'}
$('[data-step="4"]').addEventListener('submit',ev=>{ev.preventDefault();const f=$('#b-first').value.trim()||'there';const ak=st.mode==='akitu';
 $('#done-h').textContent=ak?"You're booked, "+f+"!":"Request received, "+f+"!";
 $('#done-p').textContent=ak?NAMES[st.svc]+' on '+when()+' at Fernwood Family Dentistry.':'We got your request for '+when()+'. We will text you to confirm the time.';
 const items=ak?[['Now','A confirmation text with the address and a calendar link'],[st.pt==='new'?'Today':'Before your visit',st.pt==='new'?'A short new patient form by text, about 3 minutes':'Nothing to fill in. We have your records'],['2 days before','A reminder text. Reply C to confirm or R to reschedule'],['On the day','Arrive 10 minutes early. Bring your '+(st.pay==='cdcp'?'CDCP member ID':'insurance card')]]
  :[['Within minutes','A text saying we received your request'],['During office hours','The team confirms your exact time by text or call'],['After confirming','Reminders 2 days and 2 hours before']];
 $('#done-next').innerHTML=items.map(x=>'<div><span class="status open"></span><span><b>'+x[0]+'</b>'+x[1]+'</span></div>').join('')+'<p class="demo-msg">Demo only. Nothing was sent.</p>';
 go(5);if(window.dataLayer)dataLayer.push({event:'book_complete',service:st.svc,patient:st.pt,pay:st.pay})});
const mb=$$('[data-mode]');mb.forEach(b=>b.addEventListener('click',()=>{press(mb,b);st.mode=b.dataset.mode;$('#nodes-akitu').hidden=st.mode!=='akitu';$('#nodes-request').hidden=st.mode==='akitu';const cur=+[...$$('#app .stp')].find(s=>!s.hidden).dataset.step;lite(cur)}));
lite(1);
const MAP={'checkups-and-cleanings':'checkup',checkup:'checkup',emergency:'emergency','childrens-dentistry':'kids',kids:'kids','teeth-whitening':'whitening',whitening:'whitening','dental-implants':'implants',implants:'implants',invisalign:'invisalign',cdcp:null,existing:null};
const h=location.hash.slice(1);if(h==='existing'){const b=$('[data-pt="existing"]');b&&b.click()}if(h==='cdcp'){const b=$('[data-pay="cdcp"]');b&&b.click()}
if(MAP[h]){const b=$('[data-svc="'+MAP[h]+'"]');b&&b.click()}
})();
</script>'''
    body = phero(CTA, "Book your visit <em>in under a minute</em>", "Four quick steps. New and existing patients welcome.", [(CTA, None)], plain=True, btns=False)
    body += f'<section class="sec tight"><div class="w bk">{app}{flow}</div></section>'
    return page(f"{CTA} | Fernwood Family Dentistry, Mississauga", "Book a dental visit at Fernwood Family Dentistry in Mississauga online in four quick steps.", body, "journey", "", "book/", extra_head=BOOK_CSS, promo=False).replace('</body>', js + '</body>')

JOURNEY_CSS = '''<style>
.phone-mock{width:320px;max-width:100%;border:10px solid #14161a;border-radius:38px;background:#ECE5DD;overflow:hidden;box-shadow:0 24px 50px rgba(11,36,80,.25);margin:0 auto}
.pm-top{background:#075E54;color:#fff;padding:12px 14px;display:flex;align-items:center;gap:10px}
.pm-top .av{width:36px;height:36px;border-radius:50%;background:#fff;display:grid;place-items:center;overflow:hidden}
.pm-top .av img{width:34px;height:auto}
.pm-top b{display:block;font-size:15px}.pm-top small{font-size:12px;opacity:.85}
.pm-body{padding:12px;display:grid;gap:8px;font-size:14px;line-height:1.4;min-height:520px;align-content:start}
.bub{max-width:86%;padding:8px 10px 6px;border-radius:10px;box-shadow:0 1px 1px rgba(0,0,0,.1);color:#111}
.bub.in{background:#fff;justify-self:start;border-top-left-radius:2px}
.bub.out{background:#DCF8C6;justify-self:end;border-top-right-radius:2px}
.bub .t{display:block;text-align:right;font-size:11px;color:#667}
.bub.sys{justify-self:center;background:#E1F3FB;font-size:12px;color:#335}
.qr{display:flex;flex-wrap:wrap;gap:6px;justify-self:start;max-width:92%}
.qr span{background:#fff;color:#075E54;border-radius:999px;padding:5px 10px;font-size:13px;font-weight:600;border:1px solid #CFE3DC}
.flowmap{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;align-items:stretch}
.flowmap>div{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px;display:flex;flex-direction:column;gap:6px;position:relative;min-width:0}
.flowmap>div:not(:last-child)::after{content:"→";position:absolute;right:-12px;top:50%;transform:translateY(-50%);color:var(--fern);font-weight:800;font-size:18px}
.flowmap b{font-size:17px}.flowmap small{font-size:14px;color:var(--muted)}
.flowmap .hl{background:var(--fern);color:#fff;border-color:var(--fern)}.flowmap .hl small{color:#DCEDE5}
.tpl{background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px;display:grid;gap:8px}
.tpl .when{font-size:13px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--orange-dark)}
.tpl blockquote{margin:0;background:#F1F6F3;border-radius:12px;padding:12px 14px;font-size:16px;color:var(--navy)}
.bp{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.bp>div{background:#fff;border-radius:18px;padding:18px;border:1px solid var(--line);display:grid;gap:6px;align-content:start}
.who{display:grid;gap:8px}
.who div{display:grid;grid-template-columns:1fr auto;gap:10px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px 16px;font-size:16px}
.who span{font-weight:700;color:var(--fern)}
@container site (max-width:900px){.flowmap{grid-template-columns:1fr 1fr}.flowmap>div::after{display:none}.bp{grid-template-columns:1fr}}
@container site (max-width:620px){.flowmap{grid-template-columns:1fr}}
</style>'''

def journey():
    t = C["tel"]
    body = phero("For the team", "Every tap on the number <em>becomes a conversation</em>", "How calls, texts and online booking work together on the new Fernwood site, and what the AI assistant says.", [("Booking & text journey", None)], plain=True, btns=False)
    body += (f'<section class="sec tight"><div class="w stack"><span class="eyebrow">1. When someone taps the phone number</span><h2>Call or text, <em>their choice</em></h2>'
             f'<p class="prose">Dr. Sam asked on Nov 25 that clicking a number offers Call or Text, with the agent chatting by text, then calling back if the patient wants. Every call button dials straight away. "Text us" opens a short form (name, mobile number and the reason for the text), and the assistant or the team texts back. The phone bar at the bottom of the screen keeps one-tap Call for people in a hurry.</p>'
             f'<div class="btns"><button class="btn go" data-contact="text" data-loc="journey-demo">{ic("msg")}Try it: tap Text us</button><a class="btn line" href="home.html">See it on the website</a></div>'
             f'<div class="flowmap"><div><b>Tap the number</b><small>Header, footer, any page</small></div><div><b>Call or Text us</b><small>Call dials straight away · Text us is a 3-field form</small></div>'
             f'<div class="hl"><b>AI assistant replies</b><small>In seconds, 24/7. Books, answers, triages emergencies</small></div><div><b>Person takes over</b><small>PCC team calls back when the patient asks, or when the assistant is unsure</small></div>'
             f'<div><b>One dashboard</b><small>Every ticket in one place, tagged by source</small></div></div></div></section>')
    convo = f'''<div class="phone-mock" role="img" aria-label="Mock-up of a text conversation with Fernwood's assistant"><div class="pm-top"><span class="av"><img src="media/fw-logo.png" alt=""></span><span><b>Fernwood Family Dentistry</b><small>Text message · replies instantly</small></span></div>
<div class="pm-body"><span class="bub sys">Today</span>
<span class="bub out">Hi Fernwood, I'd like to book a visit.<span class="t">5:42 pm</span></span>
<span class="bub in">Hi! Thanks for messaging Fernwood Family Dentistry. I'm the clinic's virtual assistant, and a team member is always one message away.<br><br>How can we help today? Reply 1 to book a visit, 2 for tooth pain, 3 for insurance or CDCP, or 4 to talk to a person.<span class="t">5:42 pm</span></span>
<span class="bub out">1<span class="t">5:42 pm</span></span>
<span class="bub in">Great. Are you a new patient, or have you been here before (including Dr. Shier's office)?<span class="t">5:42 pm</span></span>
<span class="bub out">New, for me and my son<span class="t">5:43 pm</span></span>
<span class="bub in">Welcome! The next openings for two back-to-back visits are:<br>• Tue Dec 2, 5:30 pm<br>• Wed Dec 3, 8:00 am<br>• Fri Dec 5, 9:30 am<br>Which works best?<span class="t">5:43 pm</span></span>
<span class="bub out">Tuesday 5:30<span class="t">5:43 pm</span></span>
<span class="bub in">Done. You're both booked for Tuesday, Dec 2 at 5:30 pm. I'll send a short new patient form and a reminder the day before. Anything else?<span class="t">5:43 pm</span></span></div></div>'''
    body += (f'<section class="sec white"><div class="w split"><div>{convo}</div><div class="stack"><span class="eyebrow">2. The text welcome message</span><h2>"How can we <em>help you today?</em>"</h2>'
             f'<p>The first reply is automatic and friendly, says it is a virtual assistant, and offers four numbered options. Patients can also just type in their own words.</p>'
             f'<div class="tpl"><span class="when">Greeting · sent instantly</span><blockquote>Hi! Thanks for messaging Fernwood Family Dentistry. I\'m the clinic\'s virtual assistant, and a team member is always one message away. How can we help today? Reply 1 to book a visit, 2 for tooth pain, 3 for insurance or CDCP, or 4 to talk to a person.</blockquote></div>'
             f'<div class="tpl"><span class="when">If they reply 2 (tooth pain)</span><blockquote>I\'m sorry you\'re in pain. If you have swelling that makes it hard to breathe or swallow, or bleeding that won\'t stop, please go to the nearest emergency room or call 911. Otherwise, we usually see emergencies the same day. Would you like a call from our team now, or should I book the first opening?</blockquote></div>'
             f'<div class="tpl"><span class="when">After hours</span><blockquote>We\'re closed right now and open again {{next_open}}. I can book you in now, or have the team call you first thing. For a medical emergency, go to the nearest emergency room.</blockquote></div>'
             f'{note("Draft wording for Dr. Sam and the PCC team to approve. The bot must not give diagnoses.")}</div></div></section>')
    tpls = [("Missed call · within 1 minute", f"Sorry we missed your call! This is Fernwood Family Dentistry. Reply here to book or ask a question, or call us back at {t}. Reply STOP to opt out."),
            ("Website form · instantly", "Hi {first_name}, thanks for reaching out to Fernwood Family Dentistry. We got your request for {service}. Want the first opening? Reply YES and we'll book it."),
            ("Reminder · 2 days before", "Hi {first_name}, see you {day} at {time} at Fernwood Family Dentistry, 3095 Glen Erin Dr #12. Reply C to confirm or R to reschedule."),
            ("After the visit · next day", "Thanks for visiting Fernwood, {first_name}! How did we do? A quick Google review helps local families find us: {review_link}")]
    body += (f'<section class="sec"><div class="w stack"><span class="eyebrow">3. Text messages</span><h2>Four texts that <em>win patients back</em></h2>'
             f'<p class="prose">The missed-call text answers Dr. Sam\'s note that dropped calls should get a "we lost you" message. The review request helps lift the 4.6 rating Nabeel flagged as a priority.</p>'
             f'<div class="grid two">' + "".join(f'<div class="tpl"><span class="when">{w}</span><blockquote>{e(q)}</blockquote></div>' for w, q in tpls) + '</div></div></section>')
    body += (f'<section class="sec white"><div class="w stack"><span class="eyebrow">4. Online booking</span><h2>Where a booking <em>ends up</em></h2>'
             f'<p class="prose">Open the booking page and watch the panel on the right light up step by step. It shows both paths: Akitu real-time booking (Dr. Sam\'s goal, so Record Maps can be retired) and the request form we use until Akitu is switched on.</p>'
             f'<div class="btns"><a class="btn go" href="book.html">Open the booking flow</a></div>'
             f'<div class="flowmap"><div><b>Book Online</b><small>4 steps on the site</small></div><div><b>Akitu</b><small>Live openings, slot held</small></div><div><b>Practice software</b><small>Appointment saved</small></div><div class="hl"><b>Go High Level</b><small>Contact, tags, source, texts</small></div><div><b>PCC dashboard</b><small>One view of every booking and lead</small></div></div></div></section>')
    bps = [("Reply in under 5 minutes", "Leads contacted within minutes are far more likely to book than leads called back an hour later. The assistant answers in seconds, any time."),
           ("Always offer a human", "Every message offers 'Talk to a person'. The assistant hands over on any clinical question or complaint."),
           ("Keep health details out of chat", "Under Ontario's PHIPA, chat is for booking, not diagnosis. The assistant asks only what it needs to book."),
           ("Consent and opt-out", "Texts only go to people who contacted us or asked to be texted, and every marketing text has Reply STOP, as CASL expects."),
           ("One number everywhere", "Use the Patient Prism tracking number in every tel link so calls are recorded and tagged by source."),
           ("Tag every lead by source", "Google, Meta, website, missed call or text, so the dashboard shows what brings patients in.")]
    body += f'<section class="sec"><div class="w stack"><span class="eyebrow">5. Best practice</span><h2>Built on what <em>works in dental</em></h2><div class="bp">' + "".join(f'<div><b>{t}</b><p style="font-size:16px">{d}</p></div>' for t, d in bps) + '</div></div></section>'
    who = [("Texting on the clinic number, linked to GHL, with A2P registration", "Muhannad / Laith"), ("Assistant script and hand-over rules approved", "Dr. Sam / PCC team"),
           ("Akitu online booking switched on for Fernwood", "Qais / clinic"), ("Phone: the site uses the clinic number (905) 828-1411 (Christine, 9 Dec). Swap in the Patient Prism number if it is different", "Muhannad"),
           ("GHL workflows: missed call, form, reminders, reviews", "Israa"), ("GTM events and Meta Lead on the thank-you page", "Nabeel / Muhannad")]
    body += f'<section class="sec white"><div class="w split top"><div class="stack"><span class="eyebrow">6. To go live</span><h2>Who connects <em>what</em></h2><p>I build the pages and hand over the files. The team connects the systems.</p></div><div class="who">' + "".join(f'<div>{a}<span>{b}</span></div>' for a, b in who) + '</div></div></section>'
    return page("Booking & Text Journey | Fernwood Draft 5", "How calls, texts and online booking work on the new Fernwood website.", body, "journey", "", None, extra_head=JOURNEY_CSS, chrome=False)
