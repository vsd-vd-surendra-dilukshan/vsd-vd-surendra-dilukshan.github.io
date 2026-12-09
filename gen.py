SITE='https://vsd-vd-surendra-dilukshan.github.io/'
TA='வி.டி. சுரேந்திர திலுக்ஷன்'
N='V.D. Surendra Dilukshan (VSD)'
def page(slug,title,desc,body,extra_head=''):
    ld='''<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person","name":"V.D. Surendra Dilukshan","alternateName":["VSD","Surendra Dilukshan","V D Surendra Dilukshan","V.D.Surendra Dilukshan","VSD Dilukshan","%s"],"description":"V.D. Surendra Dilukshan (VSD) is a student and YouTube creator from Puttalam district, Sri Lanka. He makes Tamil O/L Science lessons, original English story videos and Tamil Catholic devotional songs, and plans to study Commerce and grow in business.","image":{"@type":"ImageObject","url":"https://vsd-vd-surendra-dilukshan.github.io/v-d-surendra-dilukshan-vsd.jpg","name":"V.D. Surendra Dilukshan (VSD) portrait","caption":"Portrait of V.D. Surendra Dilukshan (VSD)","contentUrl":"https://vsd-vd-surendra-dilukshan.github.io/v-d-surendra-dilukshan-vsd.jpg"},"url":"%s","jobTitle":"Student and YouTube creator","knowsLanguage":["ta","si","en"],"homeLocation":{"@type":"Place","address":{"@type":"PostalAddress","addressRegion":"Puttalam","addressCountry":"LK"}},"sameAs":["https://www.youtube.com/@vsdofficial1","https://www.youtube.com/@FrameboundOfficial","https://www.youtube.com/@ArulisaiCatholicTamil","https://www.facebook.com/profile.php?id=61596966186483","https://www.instagram.com/v.surendradilukshan","https://x.com/vsdDilukshan51"]}</script>'''%(TA,SITE)
    url=SITE if slug=='index' else SITE+slug+'.html'
    h='''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:type" content="website"><meta property="og:url" content="%s"><meta property="og:image" content="https://vsd-vd-surendra-dilukshan.github.io/v-d-surendra-dilukshan-vsd.jpg"><meta property="og:image:alt" content="V.D. Surendra Dilukshan (VSD) portrait"><meta name="twitter:card" content="summary"><meta name="twitter:image" content="https://vsd-vd-surendra-dilukshan.github.io/v-d-surendra-dilukshan-vsd.jpg">
<meta name="author" content="V.D. Surendra Dilukshan">
<link rel="stylesheet" href="style.css?v=3">
%s
%s
</head><body data-page="%s">
<main>
%s
</main>
<script src="photos.js"></script><script src="app.js"></script>
</body></html>
'''%(title,desc,url,title,desc,url,ld,extra_head,slug,body)
    open(slug+'.html','w').write(h)

MOM = (
'<section><div class="wrap"><h2 class="reveal">My <span>dreams</span> / என் கனவுகள்</h2>'
'<p class="lead reveal">One day I dream of meeting the stars I admire.<br>நான் விரும்பும் நட்சத்திரங்களை ஒருநாள் சந்திக்க வேண்டும் என்பது என் கனவு.</p>'
'<div class="quote reveal" style="margin:18px 0">I dream of looking after my parents like a king and a queen: asking what they like and making it happen. I also want to share this on my channels, to inspire other children to love, respect and honour their parents.<br><small style="color:var(--mut)">என் பெற்றோரை ஒரு அரசனையும் அரசியையும் போல பார்த்துக்கொள்ள வேண்டும் என்பது என் கனவு. அவர்களுக்கு என்ன பிடிக்கும் என்று கேட்டு, அதை நிறைவேற்றுவேன். இதைப் பற்றிப் பதிவிட்டு, மற்ற பிள்ளைகளும் தங்கள் பெற்றோரை மதித்து, அன்போடு கௌரவிக்க ஊக்கமளிக்க விரும்புகிறேன்.</small></div>'
'<div class="grid g3"><div class="card reveal ai" style="grid-column:span 2"><div class="aiw"><img data-ph="moment" alt="AI-generated imagination of a dream, not a real photo" style="border-radius:12px;width:100%"><span>AI-generated imagination, not a real photo / not a real meeting.<br>AI உருவாக்கிய கற்பனைப் படம்; உண்மையான புகைப்படம் அல்ல; உண்மையான சந்திப்பும் அல்ல.</span></div></div>'
'<div class="card reveal ai"><div class="aiw"><img data-ph="moment2" alt="AI-generated imagination of a dream, not a real photo" style="border-radius:12px;width:100%"><span>AI-generated imagination, not a real photo / not a real meeting.<br>AI உருவாக்கிய கற்பனைப் படம்; உண்மையான புகைப்படம் அல்ல; உண்மையான சந்திப்பும் அல்ல.</span></div></div></div>'
'<p class="note reveal" style="margin-top:14px">These images are made with AI to show a dream. They are not real photos. They do not show a real meeting, and they do not mean any partnership, endorsement or friendship with anyone.</p></div></section>')
def moments():
    return MOM
def _old_moments():
    cap1='A memorable moment with actors Ajith Kumar and Vijay.'
    cap2='Event photos of actors Ajith Kumar and Vijay. V.D. Surendra Dilukshan is not in these three photos.'
    im=lambda k,a:'<img data-ph="%s" data-zoom alt="%s" style="border-radius:12px;cursor:zoom-in;width:100%%">'%(k,a)
    return '<section><div class="wrap"><h2 class="reveal"><span>Moments</span></h2><div class="grid g3"><div class="card reveal" style="grid-column:span 2">%s<p>%s</p></div><div class="card reveal">%s<p>%s</p></div></div><h3 class="reveal" style="margin-top:26px">At the event</h3><div class="grid g3"><div class="card reveal">%s</div><div class="card reveal">%s</div><div class="card reveal">%s</div></div><p class="note reveal" style="margin-top:14px">%s Photos are shown as a memory only and do not mean any partnership or endorsement. Image credit to the original photographers.</p></div></section>'%(im('moment','V.D. Surendra Dilukshan with actors Ajith Kumar and Vijay'),cap1,im('moment2','V.D. Surendra Dilukshan with actors Ajith Kumar and Vijay'),cap1,im('ev1','Actors Ajith Kumar and Vijay at an event'),im('ev2','Actors Vijay and Ajith Kumar at an event'),im('ev3','Actors Vijay and Ajith Kumar waving at an event'),cap2)
def head(h2,p,ta=''):
    return '<div class="wrap page-head reveal"><h1>%s</h1><p>%s</p></div>'%(h2,p)
P={}
# INDEX
page('index','V.D. Surendra Dilukshan (VSD) | Student, Creator, Future Business Leader | Puttalam, Sri Lanka',
'Official website of V.D. Surendra Dilukshan (VSD), a student and YouTube creator from Puttalam district, Sri Lanka. Tamil science lessons, original stories, devotional songs. He plans to study Commerce and grow in business.',
'''<div class="wrap hero"><div class="reveal"><span class="tag">Student &bull; Creator &bull; Future business leader</span>
<div class="big">VSD</div><h1>V.D. Surendra Dilukshan</h1>
<p class="lead">%s</p>
<p class="lead">YouTube creator from Puttalam district, Sri Lanka. I make Tamil science lessons, original story videos and devotional songs, and I plan to study Commerce and grow in business.</p>
<div class="row"><a class="btn" href="videos.html">Watch videos</a><a class="btn o" href="about.html">About me</a><a class="btn o" href="channels.html">My channels</a></div></div>
<div class="ph reveal"><img src="photos/v-d-surendra-dilukshan-vsd-01-black-hoodie.jpg" width="640" height="853" alt="V.D. Surendra Dilukshan (VSD), student and YouTube creator from Puttalam district, Sri Lanka" title="V.D. Surendra Dilukshan (VSD)"></div></div>
<section><div class="wrap grid g4">
<div class="card stat reveal"><b data-count="3">0</b><span>YouTube channels</span></div>
<div class="card stat reveal"><b data-count="3">0</b><span>languages: Tamil, Sinhala &amp; English</span></div>
<div class="card stat reveal"><b data-count="videos">0</b><span>recent videos listed on this site</span></div>
<div class="card stat reveal"><b data-age>16</b><span>years old</span></div></div></section>
<section><div class="wrap"><h2 class="reveal">Latest <span>videos</span></h2><p class="lead reveal">One recent upload from each channel. Press play to watch here.</p><div class="grid g3" id="latest"></div><div class="row"><a class="btn o" href="videos.html">See all videos</a></div></div></section>
<section><div class="wrap grid g3">
<a class="card reveal" href="lessons.html"><h3>Study hub</h3><p>Tamil O/L Science lessons grouped by Physics, Chemistry and Biology.</p></a>
<a class="card reveal" href="journey.html"><h3>Journey</h3><p>What I have built so far and where I am heading.</p></a>
<a class="card reveal" href="ai-tools.html"><h3>AI tools I use</h3><p>The tools behind my videos, with official links.</p></a></div></section>
<section><div class="wrap"><div class="quote reveal">I plan to study Commerce for my A/Levels, grow in the world of business, and become successful and financially strong. I will keep telling stories and making videos along the way.</div></div></section>
'''%TA)
# ABOUT
page('about','About V.D. Surendra Dilukshan (VSD) | Student and YouTube creator','Who V.D. Surendra Dilukshan (VSD) is: a Grade 11 student and YouTube creator from Puttalam district, Sri Lanka, with a plan to study Commerce.',
head('About <span>me</span> / என்னைப் பற்றி','The short story, the facts and the plan.')+'''
<div class="wrap"><div class="grid g2"><div class="reveal"><div class="card"><p style="color:var(--ink)">I am V.D. Surendra Dilukshan, known online as <b>VSD</b>. I live in Puttalam district, Sri Lanka, and I study in Grade 11 at Puttalam Kattaikadu Roman Catholic Tamil Maha Vidyalayam, in Tamil medium. I love technology, cinema and music. I make videos to help other students learn and to tell original stories.</p>
<p style="color:var(--ink)">நான் %s, இணையத்தில் <b>VSD</b>. இலங்கை புத்தளம் மாவட்டத்தில் வசிக்கும் மாணவன். தொழில்நுட்பம், சினிமா, இசை மீது ஆர்வம் கொண்டு, மாணவர்களுக்கான கல்வி வீடியோக்களையும் சொந்தக் கதைகளையும் உருவாக்குகிறேன்.</p></div>
<div class="facts" style="margin-top:16px"><div><small>Name</small>V.D. Surendra Dilukshan (VSD)</div><div><small>Also known as</small>VSD &bull; Surendra Dilukshan &bull; வி.டி. சுரேந்திர திலுக்ஷன்</div><div><small>Age</small><span data-age>16</span> years</div><div><small>Location</small>Puttalam district, Sri Lanka</div><div><small>Parents</small>Devaraj and Sivanthi</div><div><small>Languages</small>Tamil, Sinhala &amp; English</div><div><small>Interests</small>Business, storytelling, filmmaking, music, teaching</div></div></div>
<div class="ph reveal"><img src="v-d-surendra-dilukshan-vsd.jpg" width="800" height="1000" title="V.D. Surendra Dilukshan (VSD)" alt="V.D. Surendra Dilukshan (VSD), student and YouTube creator from Puttalam district, Sri Lanka"></div></div></div>
<section><div class="wrap"><h2 class="reveal">Highlights / <span>சிறப்பம்சங்கள்</span></h2><div class="grid g3">
<div class="card reveal"><h3>Short-film award</h3><p>Second place in the short-film category of the Chilaw Hapasanka competition (October 2026), with a cash prize and a certificate presented by the bishop.<br><small style="color:var(--mut)">சிலாபம் Hapasanka போட்டியில் குறும்படப் பிரிவில் இரண்டாம் இடம் (ஒக்டோபர் 2026).</small></p></div>
<div class="card reveal"><h3>Three channels</h3><p>Runs three YouTube channels in Tamil and English while studying in Grade 11.<br><small style="color:var(--mut)">11ஆம் வகுப்பில் படிக்கும் போதே மூன்று YouTube சேனல்களை நடத்துகிறார்.</small></p></div>
</div></div></section>
<section><div class="wrap"><h2 class="reveal">My <span>dream</span></h2><div class="quote reveal">I plan to study Commerce for my A/Levels, grow in the world of business, and become successful and financially strong. I will keep telling stories and making videos along the way.<br><small style="color:var(--mut)">என் கனவு: உயர்தரத்தில் வணிகப் பிரிவில் படித்து, வணிகத் துறையில் வளர்ந்து, வெற்றியும் நிதி வலிமையும் பெறுவது. ஊக்கம்: டாக்டர் ஏ.பி.ஜே. அப்துல் கலாம்.</small></div></div></section>
'''%TA+moments())
# CHANNELS
def chan(t,d,u,tag):
    return '<div class="card reveal"><span class="tag">%s</span><h3>%s</h3><p>%s</p><div class="row"><a class="btn" href="%s">Open on YouTube</a></div></div>'%(tag,t,d,u)
page('channels','My YouTube channels | V.D. Surendra Dilukshan (VSD)','The three YouTube channels of V.D. Surendra Dilukshan (VSD): Tamil education lessons, English original stories, and Tamil Catholic devotional songs.',
head('My <span>channels</span> / என் சேனல்கள்','Three channels, three languages. All links go to the official YouTube pages.')+'''<div class="wrap"><div class="grid g3">'''+
chan('நாளைய தீர்ப்பு VSD கல்வித்துளி','Tamil education lessons for Grade 10 and 11 students (G.C.E. O/L Science, Tamil medium), plus cinema and creative videos.','https://www.youtube.com/@vsdofficial1','Tamil &bull; Education')+
chan('Framebound','English channel. Tagline: Real Wonders. Original Stories. It publishes original animated short stories such as Kingmaker and The Top Shelf.','https://www.youtube.com/@FrameboundOfficial','English &bull; Stories')+
chan('அருளிசை | Arulisai Catholic Tamil','Tamil Catholic devotional songs with lyric videos, including songs for the Advent season and a song for St. Francis Xavier.','https://www.youtube.com/@ArulisaiCatholicTamil','Tamil &bull; Songs')+
'''</div><p class="note reveal" style="margin-top:20px">Subscriber and view numbers are not shown here on purpose, because they change daily. Check each channel page for the live numbers.</p></div>''')
# VIDEOS
page('videos','Videos | V.D. Surendra Dilukshan (VSD)','Recent videos from the three channels of V.D. Surendra Dilukshan (VSD): Tamil O/L Science lessons, Framebound stories and Arulisai songs.',
head('Recent <span>videos</span>','The latest uploads from each channel. Use the filters, then press play to watch here without leaving the site.')+'''<div class="wrap"><div id="chips"></div><div class="grid g3" id="vgrid"></div><p class="note" style="margin-top:20px">Titles and dates come from each channel's public YouTube feed on 1 December 2026. For everything older, open the channel on YouTube.</p></div>''')
# LESSONS
page('lessons','Study hub: Tamil O/L Science lessons | V.D. Surendra Dilukshan (VSD)','Tamil-medium G.C.E. O/L Science video lessons by VSD, grouped by Physics, Chemistry and Biology.',
head('Study <span>hub</span>','Tamil-medium O/L Science lessons from my channel, grouped by subject. Videos are numbered by question and part, so you can follow them in order.')+'''<div class="wrap" id="lessonhub"></div><div class="wrap"><p class="note" style="margin-top:20px">All lessons are free on YouTube. These are my own videos only. No paid courses, no past-paper downloads and no outside links are listed here. Subject groups are my own sorting by topic. Videos are made with the help of AI tools (see the AI Tools page), so please check answers with your teacher and your textbook.</p><div class="row"><a class="btn" href="https://www.youtube.com/@vsdofficial1/videos">All lessons on YouTube</a></div></div>''')
# GALLERY
GAL_SOLO_NEW=[
('v-d-surendra-dilukshan-vsd-2026-jersey-portrait.jpg','smiling in a dark blue jersey with a portrait print',900,1200),
('v-d-surendra-dilukshan-vsd-2026-jersey-palm-trees.jpg','standing in a dark blue jersey among palm trees',900,1200),
('v-d-surendra-dilukshan-vsd-2026-black-tank-top.jpg','in a black tank top among palm trees',900,1200),
('v-d-surendra-dilukshan-vsd-2026-checked-shirt.jpg','in a brown checked shirt outdoors',900,1200),
('v-d-surendra-dilukshan-vsd-2026-jersey-close-up.jpg','close-up in a dark blue jersey',1200,1200),
('v-d-surendra-dilukshan-vsd-2026-black-suit.jpg','in a black suit and white shirt outdoors',900,1200),
('v-d-surendra-dilukshan-vsd-2026-jersey-outdoor.jpg','in a dark blue jersey outdoors',900,1200),
('v-d-surendra-dilukshan-vsd-beach-headphones.jpg','on the beach with headphones around his neck',960,1200),
('v-d-surendra-dilukshan-vsd-2026-jersey-smile.jpg','smiling in a dark blue jersey',900,1200),
('v-d-surendra-dilukshan-vsd-2023-black-tshirt.jpg','in a black t-shirt',1200,900),
('v-d-surendra-dilukshan-vsd-2022-white-shirt-01.jpg','in a white shirt',675,1200),
('v-d-surendra-dilukshan-vsd-2022-white-shirt-02.jpg','in a white shirt',675,1200),
('v-d-surendra-dilukshan-vsd-2022-white-shirt-03.jpg','in a white shirt',675,1200),
('v-d-surendra-dilukshan-vsd-2022-white-shirt-04.jpg','in a white shirt',675,1200),
('v-d-surendra-dilukshan-vsd-2022-white-shirt-05.jpg','in a white shirt',675,1200),
('v-d-surendra-dilukshan-vsd-2022-white-shirt-06.jpg','in a white shirt',675,1200),
('v-d-surendra-dilukshan-vsd-2022-yellow-tshirt-01.jpg','in a yellow t-shirt',675,1200),
('v-d-surendra-dilukshan-vsd-2022-yellow-tshirt-02.jpg','in a yellow t-shirt',675,1200),
('v-d-surendra-dilukshan-vsd-2022-yellow-tshirt-03.jpg','in a yellow t-shirt',675,1200),
('v-d-surendra-dilukshan-vsd-2022-yellow-tshirt-04.jpg','in a yellow t-shirt',675,1200),
('v-d-surendra-dilukshan-vsd-2022-yellow-tshirt-05.jpg','in a yellow t-shirt',675,1200),
('v-d-surendra-dilukshan-vsd-2022-yellow-tshirt-06.jpg','in a yellow t-shirt',675,1200),
('v-d-surendra-dilukshan-vsd-2022-childhood-outdoor.jpg','as a child outdoors',900,1200),
]
GAL_OLD=[
('v-d-surendra-dilukshan-vsd-01-black-hoodie.jpg','in a black hoodie and white t-shirt',640,853),
('v-d-surendra-dilukshan-vsd-02-beach-portrait.jpg','beach portrait with headphones',520,650),
('v-d-surendra-dilukshan-vsd-03-green-hoodie.jpg','in a green and black hoodie',520,693),
('v-d-surendra-dilukshan-vsd-04-white-varsity-jacket.jpg','in a white and green varsity jacket',520,693),
('v-d-surendra-dilukshan-vsd-05-x-hoodie.jpg','in a white hoodie with neon green pattern',520,693),
('v-d-surendra-dilukshan-vsd-06-green-bomber-jacket.jpg','in a green bomber jacket',520,693),
('v-d-surendra-dilukshan-vsd-07-brown-jacket-checked-shirt.jpg','in a brown jacket over a checked shirt',520,693),
('v-d-surendra-dilukshan-vsd-08-dragon-hoodie.jpg','in a dragon print hoodie',520,693),
('v-d-surendra-dilukshan-vsd-09-hills-black-hoodie.jpg','in a black hoodie with hills behind',520,693),
('v-d-surendra-dilukshan-vsd-10-vsd-logo-hoodie.jpg','in a black VSD logo hoodie',520,693),
('v-d-surendra-dilukshan-vsd-11-sunset-black-hoodie.jpg','in a black hoodie at sunset',520,693),
]
GAL_FAM=[
('v-d-surendra-dilukshan-vsd-with-his-mother.jpg','with his mother',900,1200),
('v-d-surendra-dilukshan-vsd-with-his-father.jpg','with his father',900,1200),
('v-d-surendra-dilukshan-vsd-with-his-father-and-brother.jpg','with his father and brother',900,1200),
('v-d-surendra-dilukshan-vsd-with-his-family-outdoors.jpg','with his family outdoors',900,1200),
('v-d-surendra-dilukshan-vsd-with-his-family.jpg','with his family',900,1200),
('v-d-surendra-dilukshan-vsd-with-his-father-2026.jpg','with his father',900,1200),
('v-d-surendra-dilukshan-vsd-with-his-brother.jpg','with his brother',675,1200),
('v-d-surendra-dilukshan-vsd-with-his-family-studio.jpg','with his family in a studio portrait',900,1200),
('v-d-surendra-dilukshan-vsd-jana-nayagan-theatre.jpg',"watching Thalapathy Vijay's Jana Nayagan in the theatre",1200,900),
('v-d-surendra-dilukshan-vsd-with-school-friends.jpg','with his school friends',640,640),
]
GAL_ALL=GAL_SOLO_NEW+GAL_OLD+GAL_FAM
CAP_THEATRE='தியேட்டரில் தளபதி விஜய்யின் ஜன நாயகன் படம் பார்க்கும்போது ('+N+" watching Thalapathy Vijay's Jana Nayagan in the theatre)"
def gimg(f,a,w,h,z=False):
    cap=CAP_THEATRE if 'jana-nayagan' in f else '%s %s'%(N,a)
    return '<figure class="gp"><img src="photos/%s" alt="%s %s" title="V.D. Surendra Dilukshan (VSD)" width="%d" height="%d" loading="lazy"%s><figcaption>%s</figcaption></figure>'%(f,N,a,w,h,' data-zoom' if z else '',cap)
def gallery_itemlist():
    import json
    elems=[{"@type":"ListItem","position":i+1,"item":{"@type":"ImageObject","url":SITE+"photos/"+f,"contentUrl":SITE+"photos/"+f,"name":N+" "+a,"caption":N+" "+a}} for i,(f,a,w,h) in enumerate(GAL_ALL)]
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"ItemList","name":"Photos of V.D. Surendra Dilukshan (VSD)","description":"Photo gallery of V.D. Surendra Dilukshan (VSD), a student and YouTube creator from Puttalam district, Sri Lanka.","itemListElement":elems},ensure_ascii=False,separators=(',',':'))+'</script>'
page('gallery','Photo gallery | V.D. Surendra Dilukshan (VSD)','Photos of V.D. Surendra Dilukshan (VSD). Click a photo to enlarge.',
head('Photo <span>gallery</span> / புகைப்படங்கள்','Photos of V.D. Surendra Dilukshan (VSD). Click a photo to see it larger.')
+'<section><div class="wrap"><h2 class="reveal">VSD – என் பயணம்</h2><div class="gal reveal" id="gallery">'
+''.join(gimg(f,a,w,h) for f,a,w,h in GAL_SOLO_NEW)
+''.join(gimg(f,a,w,h) for f,a,w,h in GAL_OLD)
+'</div></div></section><section><div class="wrap"><h2 class="reveal">என் குடும்பம்</h2><div class="gal reveal" id="family-gallery">'
+''.join(gimg(f,a,w,h,True) for f,a,w,h in GAL_FAM)
+'</div><p class="note" style="margin-top:14px">All photos show V.D. Surendra Dilukshan (VSD), a student and YouTube creator from Puttalam district, Sri Lanka, some with his family and friends.</p></div></section>'
+moments(),
gallery_itemlist())
# JOURNEY
page('journey','Journey | V.D. Surendra Dilukshan (VSD)','The journey of V.D. Surendra Dilukshan (VSD): from Grade 11 student to YouTube creator, with a plan to study Commerce.',
head('My <span>journey</span>','Only things that have really happened, plus the plan.')+'''<div class="wrap"><div class="tl">
<div class="it reveal"><small>NOW</small><h3>Grade 11 student and creator</h3><p>Studying in Tamil medium at Puttalam Kattaikadu Roman Catholic Tamil Maha Vidyalayam, and making videos in Tamil and English.</p></div>
<div class="it reveal"><small>17 OCTOBER 2026</small><h3>Short-film award</h3><p>Won second place in the short-film category of the Chilaw Hapasanka competition, with a cash prize and a certificate presented by the bishop.</p></div>
<div class="it reveal"><small>27 OCTOBER 2026</small><h3>Framebound starts</h3><p>My English channel for original stories begins, with short animated stories such as The Umbrella That Walked Home and The Spare Hand.</p></div>
<div class="it reveal"><small>24 NOVEMBER 2026</small><h3>Arulisai Catholic Tamil songs</h3><p>The song channel releases its first new lyric video, "வாழ்க வாழ்கவே புனிதர்", a song for St. Francis Xavier. Two Advent songs follow on 26 November and 1 December.</p></div>
<div class="it reveal"><small>26 TO 30 NOVEMBER 2026</small><h3>O/L Science lesson series</h3><p>New Tamil lessons on Physics, Chemistry and Biology are published on my main channel, numbered by question and part.</p></div>
<div class="it reveal"><small>NEXT</small><h3>Commerce, then business</h3><p>Study Commerce for the A/Levels, grow in the business field, and become successful and financially strong. I will keep telling stories and making videos along the way.</p></div>
</div><div class="quote reveal">Inspiration: Dr. A.P.J. Abdul Kalam.</div></div>''')
# AI TOOLS
def tool(n,u,w,h):
    return '<div class="card tool reveal"><h3>%s</h3><p><b>What it is:</b> %s</p><p><b>How I use it:</b> %s</p><a class="btn o" href="%s">Official site</a></div>'%(n,w,h,u)
page('ai-tools','AI tools I use | V.D. Surendra Dilukshan (VSD)','The AI tools V.D. Surendra Dilukshan (VSD) uses for study notes, images, video, voice and music, with official links.',
head('AI tools <span>I use</span>','Tools I use for study material, visuals, voice and music. Official links only. This page is not sponsored and has no affiliate links.')+'''<div class="wrap"><div class="grid g3">'''+
tool('NotebookLM','https://notebooklm.google.com','Google\'s AI notebook that answers from the sources you give it.','Study notebooks and question banks for the O/L subjects.')+
tool('ChatGPT','https://chatgpt.com','OpenAI\'s AI assistant for text and images.','Thumbnails and writing help.')+
tool('Gemini','https://gemini.google.com','Google\'s AI assistant.','Research and planning ideas.')+
tool('Claude','https://claude.ai','Anthropic\'s AI assistant, also good at code.','Code-made lesson animations and writing help.')+
tool('Google Flow','https://labs.google/flow/about','Google\'s AI studio for making video clips and images.','Video clips for my story projects.')+
tool('Suno','https://suno.com','An AI music maker that turns lyrics and a style into a song.','Songs for the Arulisai Catholic Tamil channel.')+
tool('MiniMax','https://www.minimax.io','An AI company with voice, video and chat tools.','Voice generation.')+
tool('HeyGen','https://www.heygen.com','An AI video tool that makes talking avatars.','Avatar-style video experiments.')+
tool('Higgsfield','https://higgsfield.ai','An AI video and effects studio.','Creative video effects tests.')+
'''</div><p class="note reveal" style="margin-top:20px">AI helps with research, visuals, voice and music. These tools change quickly, so features and free plans may differ from what is described. Links open each tool's own official website.</p></div>''')
# PRESS
page('press','Press kit | V.D. Surendra Dilukshan (VSD)','Press kit for V.D. Surendra Dilukshan (VSD): name spellings, short bio, official links and a photo for media and collaborators.',
head('Press <span>kit</span>','Correct name, bio and links for anyone writing about me or sharing my work.')+'''<div class="wrap"><div class="grid g2"><div>
<div class="card reveal"><h3>Name</h3><p style="color:var(--ink)">English: V.D. Surendra Dilukshan<br>Tamil: %s<br>Brand name: VSD<br>Also written as: V D Surendra Dilukshan, V.D.Surendra Dilukshan, Surendra Dilukshan</p></div>
<div class="card reveal" style="margin-top:16px"><h3>Short bio</h3><p id="bio" style="color:var(--ink)">V.D. Surendra Dilukshan (VSD) is a student and YouTube creator from Puttalam district, Sri Lanka. He makes Tamil O/L Science lessons, original English story videos and Tamil Catholic devotional songs. He plans to study Commerce and grow in business.</p><button class="btn o" data-copy="bio">Copy bio</button></div>
<div class="card reveal" style="margin-top:16px"><h3>Official links</h3><p style="color:var(--ink)">Website: %s<br>YouTube: youtube.com/@vsdofficial1, youtube.com/@FrameboundOfficial, youtube.com/@ArulisaiCatholicTamil<br>Facebook and Instagram: see the Follow page.</p></div></div>
<div class="reveal"><div class="ph"><img src="photos/v-d-surendra-dilukshan-vsd-01-black-hoodie.jpg" width="640" height="853" alt="V.D. Surendra Dilukshan (VSD) portrait in a black hoodie" title="V.D. Surendra Dilukshan (VSD)"></div><div class="row"><a class="btn" id="dl" href="photos/v-d-surendra-dilukshan-vsd-01-black-hoodie.jpg" download="V-D-Surendra-Dilukshan-VSD.jpg">Download photo</a></div><p class="note">Please credit the photo to V.D. Surendra Dilukshan (VSD) and link to this website.</p></div></div></div>'''%(TA,SITE))
# FOLLOW
def soc(t,u,d):
    return '<a class="card reveal" href="%s"><h3>%s</h3><p>%s</p></a>'%(u,t,d)
page('follow','Follow V.D. Surendra Dilukshan (VSD)','Follow V.D. Surendra Dilukshan (VSD) on YouTube, Facebook, Instagram and X, and share this website.',
head('Follow <span>me</span> / இணையத்தில்','All my official channels and profiles in one place.')+'''<div class="wrap"><div class="grid g3">'''+
soc('YouTube: Kalvi Thuli','https://www.youtube.com/@vsdofficial1','Tamil education lessons')+soc('YouTube: Framebound','https://www.youtube.com/@FrameboundOfficial','English original stories')+soc('YouTube: Arulisai','https://www.youtube.com/@ArulisaiCatholicTamil','Tamil Catholic songs')+
soc('Facebook profile','https://www.facebook.com/profile.php?id=61596966186483','V.D. Surendra Dilukshan')+soc('Facebook Page','https://www.facebook.com/profile.php?id=61596716507243','Kalvi Thuli')+soc('Instagram','https://www.instagram.com/v.surendradilukshan','@v.surendradilukshan')+soc('X (Twitter)','https://x.com/vsdDilukshan51','@vsdDilukshan51')+
'''</div><section><h2 class="reveal">Share this <span>website</span></h2><div class="share reveal"><a class="btn o" data-share="wa">WhatsApp</a><a class="btn o" data-share="fb">Facebook</a><button class="btn o" data-share="copy">Copy link</button><button class="btn o" data-share="native">Share&hellip;</button></div><p class="note">To get in touch, leave a comment on a video or send a message on the Facebook Page. This site has no contact form and does not collect anyone's details.</p></section></div>''')
# FAQ
def q(a,b): return '<details class="reveal"><summary>%s</summary><p>%s</p></details>'%(a,b)
page('faq','FAQ | V.D. Surendra Dilukshan (VSD)','Frequently asked questions about V.D. Surendra Dilukshan (VSD), his channels and this website.',
head('Frequently asked <span>questions</span>','Quick answers.')+'<div class="wrap" style="max-width:820px">'+
q('Who is VSD?','VSD is the brand name of V.D. Surendra Dilukshan, a student and YouTube creator from Puttalam district, Sri Lanka.')+
q('Is this the official website?','Yes. It is the official personal website. Every channel and profile linked here belongs to him.')+
q('What channels does he have?','Three YouTube channels: Naalaiya Theerpu VSD Kalvi Thuli (Tamil lessons), Framebound (English stories) and Arulisai Catholic Tamil (devotional songs).')+
q('Which languages does he use?','Tamil, Sinhala and English.')+
q('Are the lessons free?','Yes. All lessons are free to watch on YouTube.')+
q('Are the videos made with AI?','AI tools help with research, visuals, voice and music. The tools are listed on the AI Tools page. Please check lesson answers with your teacher and textbook.')+
q('What does VSD stand for?','VSD is the brand name of V.D. Surendra Dilukshan. He uses it on all his channels and profiles.')+
q('How old is VSD?','He is <span data-age>16</span> years old.')+
q('Where is he from?','Puttalam district, Sri Lanka.')+
q('What is his plan for the future?','To study Commerce for the A/Levels, grow in business, and keep making videos and stories.')+
q('How do I contact him?','Leave a comment on a video or message the Facebook Page. This website has no contact form.')+
q('Can I use his photo or bio?','Yes, from the Press Kit page. Please credit V.D. Surendra Dilukshan (VSD) and link to this website.')+
'</div>')
# 404
page('404','Page not found | V.D. Surendra Dilukshan (VSD)','Page not found.','<div class="wrap page-head"><h1>Page not found</h1><p>That page does not exist. <a href="index.html">Go to the home page</a>.</p></div>')
# sitemap
pages=['','about','channels','videos','lessons','gallery','journey','ai-tools','press','follow','faq']
def ximg(u,t): return '<image:image><image:loc>%s%s</image:loc><image:title>%s</image:title></image:image>'%(SITE,u,t)
imgs={'':[('photos/'+GAL_OLD[0][0],'V.D. Surendra Dilukshan (VSD)')],'about':[('v-d-surendra-dilukshan-vsd.jpg','V.D. Surendra Dilukshan (VSD) portrait')],'gallery':[('photos/'+f,N+' '+a) for f,a,w,h in GAL_ALL]}
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">'+''.join('<url><loc>%s%s</loc>%s</url>'%(SITE,(p+'.html') if p else '', ''.join(ximg(u,t) for u,t in imgs.get(p,[]))) for p in pages)+'</urlset>\n')
