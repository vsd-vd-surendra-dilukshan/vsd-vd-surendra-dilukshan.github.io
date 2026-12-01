(function(){
var SITE='https://vsd-vd-surendra-dilukshan.github.io/';
var CH={
 vsd:{n:'நாளைய தீர்ப்பு VSD கல்வித்துளி',en:'Naalaiya Theerpu VSD Kalvi Thuli',u:'https://www.youtube.com/@vsdofficial1'},
 fb:{n:'Framebound',en:'Framebound',u:'https://www.youtube.com/@FrameboundOfficial'},
 ar:{n:'அருளிசை | Arulisai Catholic Tamil',en:'Arulisai Catholic Tamil',u:'https://www.youtube.com/@ArulisaiCatholicTamil'}};
// Verified from each channel's public YouTube feed on 1 Dec 2026 (title, id, date)
var V=[
['cnVdbJ1m46Q','ar','2026-12-01','திருவருகை ஆயத்தம் | திருவருகைக் காலப் பாடல் | Tamil Catholic Song','song'],
['VMSmOiR7Y_8','vsd','2026-11-30','நீரியல் பொறியும் அமுக்கமும் | Hydraulics | வினா35 பாகம்1 | O/L Science Tamil','Physics'],
['sOv1CVGQ_sY','vsd','2026-11-30','நீர் பெறும் வெப்பமும் திணிவு விகிதமும் | Heat | வினா 34 பாகம் 2 | O/L Science Tamil','Physics'],
['p-PyIOvlypo','vsd','2026-11-30','வெப்பக் கலப்பும் சமநிலையும் | Calorimetry | வினா 34 பாகம் 1 | O/L Science Tamil','Physics'],
['5WyTQS8iDZk','vsd','2026-11-29','மூல் விகிதமும் திணிவும் | வினா32 பாகம்2 | Mole Ratios | O/L Science Tamil','Chemistry'],
['auZrh-RwriQ','vsd','2026-11-29','மூல் மற்றும் திணிவு | வினா32 பாகம்1 | Mole & Mass | O/L Science Tamil','Chemistry'],
['hzYbP2N6kJQ','vsd','2026-11-29','காபன் நைதரசன் சக்கரங்களும் சூழல் மாசும் | Cycles & Pollution | O/L Science Q5 Model 12','Biology'],
['Z-ITNitPLwk','vsd','2026-11-29','சூழல்தொகுதியும் சக்திப் பாய்ச்சலும் | Ecosystem | O/L Science Q5 Model 11','Biology'],
['fzp73r06EOY','vsd','2026-11-29','நுண்ணங்கிகளும் மூக்கோர் பரிசோதனையும் | Microorganisms | O/L Science Q5 Model 10','Biology'],
['fMVwYk1kYX8','vsd','2026-11-29','நரம்புத் தொகுதியும் முள்ளந்தண்டற்ற விலங்குகளும் | O/L Science Q5 Model 08','Biology'],
['ASm13YW-Wtw','vsd','2026-11-29','காந்த முனைகள் & தண்டவாளத் தேய்வு | வினா 31 பாகம் 2 | O/L Science Tamil','Physics'],
['LLqVhBc3uwc','vsd','2026-11-29','அங்கிகளின் பாகுபாடும் பெயரிடலும் | Classification | O/L Science Q5 Model 09','Biology'],
['gizWwOb_Ibw','vsd','2026-11-29','தாவர இழையங்களும் முள்ளந்தண்டுள்ள விலங்குகளும் | O/L Science Q5 Model 06','Biology'],
['rCM0SKcOPDw','vsd','2026-11-29','காந்த ரயில் & உராய்வு | வினா 31 பாகம் 1 | O/L Science Tamil','Physics'],
['hiGNJsXDNXo','vsd','2026-11-29','தாவர இனப்பெருக்கம் | Plant Reproduction | O/L Science Q5 Model 07','Biology'],
['VthJW4XySd8','vsd','2026-11-26','ஒளித்தொகுப்பு, கலப் புன்னங்கங்கள், உணவுச் சோதனைகள் | Biology Q5 மாதிரி 03 | O/L Science Tamil','Biology'],
['sLDWZUI5MgM','ar','2026-11-26','திருவருகை ஒளி | திருவருகைக் காலப் பாடல் | Tamil Catholic Song','song'],
['aAqBlBAJxLo','ar','2026-11-24','வாழ்க வாழ்கவே புனிதர் | புனித சவேரியார் பாடல் | Tamil Catholic Song','song'],
['PNY7k7PAmxY','fb','2026-11-22','Kingmaker Part 5 | The Trap','story'],
['JDvey4z4rGg','fb','2026-11-22','Kingmaker Part 4 | The Table','story'],
['kkWPOoHkEoI','fb','2026-11-19','Kingmaker Part 3 | The Ledger','story'],
['rtwk230ne9A','fb','2026-11-17','Kingmaker Part 2 | Every Smile Has a Price','story'],
['V9LLqcR3Wu8','fb','2026-11-16','Kingmaker Part 1 | You\'re Finished','story'],
['0iKcMZ6OkYo','fb','2026-11-15','The Top Shelf Part 6 | Benno Heads Home','story'],
['orJewZri0vc','fb','2026-11-14','The Top Shelf Part 5 | Benno Decides to Go Back','story'],
['l4FxZQs_KCE','fb','2026-11-13','The Top Shelf Part 4 | Will He Ever Go Back?','story'],
['N4PxOaJStrY','fb','2026-11-12','The Top Shelf Part 3 | Good Luck, Benno','story'],
['LhIlKVDsXy0','fb','2026-11-11','The Top Shelf Part 2 | The Climb','story'],
['c_jD_ZoSwno','fb','2026-11-10','The Top Shelf Part 1 | Benno\'s Big Fall','story'],
['MPbaAlBv_6U','fb','2026-11-08','The Last Waterhole Part 1 | Drink, Little One','story'],
['ZvU0LBKNxKg','fb','2026-11-07','The Empty Lunchbox Part 1 | He Didn\'t Wave Back','story'],
['V3u2R_EhDt4','fb','2026-10-31','The Spare Hand | Heartwarming Animated Short','story'],
['vx3piN4WG3w','fb','2026-10-28','The Umbrella That Walked Home | Heartwarming Animated Short','story']];
var NAV=[['index.html','Home'],['about.html','About'],['channels.html','Channels'],['videos.html','Videos'],['lessons.html','Lessons'],['gallery.html','Gallery'],['journey.html','Journey'],['ai-tools.html','AI Tools'],['press.html','Press Kit'],['follow.html','Follow'],['faq.html','FAQ']];
var page=document.body.getAttribute('data-page')||'index';
function $(s,r){return (r||document).querySelector(s)}function $$(s,r){return [].slice.call((r||document).querySelectorAll(s))}
function fdate(d){var x=new Date(d+'T00:00:00');return x.toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'})}
function theme(t){document.documentElement.setAttribute('data-theme',t);try{localStorage.setItem('vsdtheme',t)}catch(e){}}
try{theme(localStorage.getItem('vsdtheme')||'dark')}catch(e){theme('dark')}
// loader
var ld=document.createElement('div');ld.id='loader';ld.innerHTML='<b>VSD</b>';document.body.appendChild(ld);
// header
var h=document.createElement('header');
h.innerHTML='<div class="wrap bar"><a class="logo" href="index.html">V<span>S</span>D</a><button class="ico" id="menu" aria-label="Menu">&#9776;</button><nav id="nav">'+NAV.map(function(n){return '<a href="'+n[0]+'"'+(n[0].replace('.html','')===page?' class="on"':'')+'>'+n[1]+'</a>'}).join('')+'</nav><button class="ico" id="tg" aria-label="Dark or light mode" title="Dark / light">&#9788;</button></div>';
document.body.insertBefore(h,document.body.firstChild);
$('#menu').onclick=function(){$('#nav').classList.toggle('open')};
$('#tg').onclick=function(){theme(document.documentElement.getAttribute('data-theme')==='dark'?'light':'dark')};
// footer
var f=document.createElement('footer');
f.innerHTML='<div class="wrap"><div class="fg"><div><a class="logo" href="index.html">V<span>S</span>D</a><p style="color:var(--mut)">Official personal website of <b>V.D. Surendra Dilukshan</b> (VSD), student and YouTube creator from Puttalam district, Sri Lanka.</p></div><div><h4>Channels</h4><a href="'+CH.vsd.u+'">'+CH.vsd.n+'</a><a href="'+CH.fb.u+'">Framebound</a><a href="'+CH.ar.u+'">Arulisai Catholic Tamil</a></div><div><h4>Social</h4><a href="https://www.facebook.com/profile.php?id=61596966186483">Facebook profile</a><a href="https://www.facebook.com/profile.php?id=61596716507243">Facebook Page (Kalvi Thuli)</a><a href="https://www.instagram.com/v.surendradilukshan">Instagram</a></div></div><div class="copy">&copy; <span id="yr"></span> V.D. Surendra Dilukshan (VSD). All rights reserved. This site has no ads, no affiliate links and collects no personal data.</div></div>';
document.body.appendChild(f);$('#yr').textContent=new Date().getFullYear();
var tp=document.createElement('button');tp.id='top';tp.className='ico';tp.innerHTML='&#8593;';tp.setAttribute('aria-label','Back to top');tp.onclick=function(){window.scrollTo({top:0,behavior:'smooth'})};document.body.appendChild(tp);
window.addEventListener('scroll',function(){tp.classList.toggle('on',window.scrollY>500)});
// lightbox
var lb=document.createElement('div');lb.id='lb';lb.innerHTML='<img alt="">';document.body.appendChild(lb);lb.onclick=function(){lb.classList.remove('on')};
function open(src){$('img',lb).src=src;lb.classList.add('on')}
// age
var b=new Date(2010,4,1),n=new Date(),age=n.getFullYear()-b.getFullYear();if(n<new Date(n.getFullYear(),b.getMonth(),b.getDate()))age--;
$$('[data-age]').forEach(function(e){e.textContent=age});
// video card
function card(v){var c=CH[v[1]];var d=document.createElement('div');d.className='card vid reveal';d.innerHTML='<div class="th"><img loading="lazy" src="https://i.ytimg.com/vi/'+v[0]+'/hqdefault.jpg" alt=""></div><div class="in"><h3></h3><small>'+c.en+' &middot; '+fdate(v[2])+'</small></div>';$('h3',d).textContent=v[3];
 $('.th',d).onclick=function(){this.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+v[0]+'?autoplay=1&rel=0" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen title="'+v[3].replace(/"/g,'')+'"></iframe>';this.onclick=null};return d}
function fill(id,list){var el=document.getElementById(id);if(!el)return;el.innerHTML='';list.forEach(function(v){el.appendChild(card(v))});observe()}
var latest=document.getElementById('latest');if(latest){var l=V.slice().sort(function(a,b){return b[2]<a[2]?-1:1});var pick=[l.filter(function(v){return v[1]==='vsd'})[0],l.filter(function(v){return v[1]==='fb'})[0],l.filter(function(v){return v[1]==='ar'})[0]];fill('latest',pick)}
var vg=document.getElementById('vgrid');if(vg){var chips=$('#chips');var cur='all';function draw(){fill('vgrid',V.filter(function(v){return cur==='all'||v[1]===cur}))}
 [['all','All'],['vsd','Lessons (VSD)'],['fb','Framebound'],['ar','Arulisai songs']].forEach(function(c){var e=document.createElement('span');e.className='chip'+(c[0]==='all'?' on':'');e.textContent=c[1];e.onclick=function(){cur=c[0];$$('.chip',chips).forEach(function(x){x.classList.remove('on')});e.classList.add('on');draw()};chips.appendChild(e)});draw()}
var lh=document.getElementById('lessonhub');if(lh){['Physics','Chemistry','Biology'].forEach(function(s){var sec=document.createElement('div');sec.innerHTML='<h2>'+s+' <span>lessons</span></h2><div class="grid g3" id="ls-'+s+'"></div>';lh.appendChild(sec);fill('ls-'+s,V.filter(function(v){return v[4]===s}))})}
// counters
$$('[data-count]').forEach(function(e){var t=e.getAttribute('data-count');e.setAttribute('data-t',t=== 'videos'?V.length:t)});
// gallery
var gal=document.getElementById('gallery');
function photos(){if(!window.PH){return setTimeout(photos,150)}
 $$('[data-ph]').forEach(function(i){i.src=PH[i.getAttribute('data-ph')]});
 if(gal){var all=[PH.hero,PH.profile].concat(PH.g);all.forEach(function(s){var i=document.createElement('img');i.src=s;i.loading='lazy';i.alt='V.D. Surendra Dilukshan (VSD)';i.onclick=function(){open(s)};gal.appendChild(i)})}
 $$('[data-zoom]').forEach(function(i){i.onclick=function(){open(i.src)}})}
photos();
// observer + counters
var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');var c=x.target.querySelector('[data-t]');if(c&&!c.done){c.done=1;var t=+c.getAttribute('data-t'),k=0;var iv=setInterval(function(){k++;c.textContent=Math.round(t*k/30);if(k>=30)clearInterval(iv)},30)}}})},{threshold:.12});
function observe(){if(!io)return;$$('.reveal:not(.seen)').forEach(function(e){e.classList.add('seen');io.observe(e)})}
observe();
// share
$$('[data-share]').forEach(function(e){var k=e.getAttribute('data-share'),u=encodeURIComponent(SITE),t=encodeURIComponent('V.D. Surendra Dilukshan (VSD) official website');
 if(k==='wa')e.href='https://wa.me/?text='+t+'%20'+u;if(k==='fb')e.href='https://www.facebook.com/sharer/sharer.php?u='+u;
 if(k==='copy')e.onclick=function(){navigator.clipboard&&navigator.clipboard.writeText(SITE);e.textContent='Link copied'};
 if(k==='native'){if(!navigator.share)e.style.display='none';else e.onclick=function(){navigator.share({title:document.title,url:SITE})}}});
$$('[data-copy]').forEach(function(e){e.onclick=function(){var t=document.getElementById(e.getAttribute('data-copy')).innerText;navigator.clipboard&&navigator.clipboard.writeText(t);e.textContent='Copied'}});
// page transitions
$$('a[href]').forEach(function(a){var hr=a.getAttribute('href');if(/^[\w-]+\.html$/.test(hr)){a.addEventListener('click',function(ev){if(ev.metaKey||ev.ctrlKey)return;ev.preventDefault();document.body.classList.add('leaving');setTimeout(function(){location.href=hr},260)})}else if(/^https?:/.test(hr)){a.target='_blank';a.rel='noopener'}});
function ready(){document.body.classList.add('ready');ld.classList.add('hide')}
window.addEventListener('load',function(){setTimeout(ready,350)});setTimeout(ready,2500);window.addEventListener('pageshow',function(e){if(e.persisted){document.body.classList.remove('leaving')}});
})();
