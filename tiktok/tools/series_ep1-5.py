from gen import end_card

def st(inner, style=""):
    return f'<div class="stage" style="{style}">{inner}</div>'

NOTE_EX = '<div class="note">* أمثلة توضيحية</div>'

def vs(top_txt, bot_txt, bot_state):
    # bot_state: 'ghost' (hidden) or 'gold'
    bot_inner = bot_txt if bot_state == "gold" else "..."
    cls = "pop" if bot_state == "gold" else ""
    return st(f'''
      <div class="h3 dim" style="margin-bottom:30px">نفس الخبرة… بس شوف الفرق</div>
      <div class="card"><div class="lab" style="color:#8a7f95">كاتبها</div><div class="txt">«{top_txt}»</div></div>
      <div class="h2 gold" style="margin:34px 0">↓</div>
      <div class="card {'gold' if bot_state=='gold' else 'ghost'} {cls}"><div class="lab">مصيغها</div><div class="txt">{bot_inner}</div></div>
    ''') + NOTE_EX

EP1 = {"name": "seera-hr-10", "badge": "يوميات دوّار وظيفة · الحلقة 1", "beats": [
    {"dur": 2.4, "sfx": [(0.05, "whoosh")], "html": st('''
        <div style="height:120px"></div>
        <div class="h1 pop">نفس الخبرة…</div>
        <div class="h1 gold pop">بس شوف الفرق</div>
        <div style="display:flex;gap:30px;width:100%;margin-top:90px">
          <div class="card pop" style="flex:1;text-align:center"><div class="txt" style="color:#8a7f95">كاتبها</div></div>
          <div class="card gold pop" style="flex:1;text-align:center"><div class="txt">مصيغها</div></div>
        </div>''')},
    {"dur": 2.2, "sfx": [(0.05, "pop")], "html": vs("مسؤول عن خدمة العملاء", "", "ghost"), "anim": True},
    {"dur": 3.0, "sfx": [(0.0, "whoosh"), (0.25, "ding")], "html": vs("مسؤول عن خدمة العملاء", "«أرد على +40 استفسار يوميًا وأحل أغلب الشكاوى من أول تواصل»", "gold")},
    {"dur": 2.0, "sfx": [(0.05, "pop")], "html": vs("أجيد العمل الجماعي", "", "ghost")},
    {"dur": 3.0, "sfx": [(0.0, "whoosh"), (0.25, "ding")], "html": vs("أجيد العمل الجماعي", "«نسّقت مع 3 أقسام وسلّمنا المشروع في موعده»", "gold")},
    {"dur": 2.6, "sfx": [(0.05, "pop")], "html": st('''
        <div style="height:260px"></div>
        <div class="h2 pop">الفرق مو في خبرتك</div>
        <div class="h1 gold pop" style="margin-top:20px">الفرق في طريقة كتابتها</div>''')},
    {"dur": 3.2, "sfx": [(0.05, "ding")], "html": end_card("«سنتواصل معك»… وش يقصدون فعلًا؟", 1, 5)},
]}

def reading(n, phrase_html, label):
    return st(f'''
      <div class="who">مسؤول التوظيف</div>
      <div class="bubble">{phrase_html}</div>
      <div style="height:110px"></div>
      <div class="chip pop">القراءة {n}</div>
      <div class="h2 gold pop" style="margin-top:20px">{label}</div>''')

EP2 = {"name": "seera-hr-11", "badge": "يوميات دوّار وظيفة · الحلقة 2", "beats": [
    {"dur": 2.4, "sfx": [(0.05, "pop")], "html": st('''
        <div class="who">مسؤول التوظيف</div>
        <div class="bubble pop">شكرًا على وقتك… سنتواصل معك</div>
        <div style="height:120px"></div>
        <div class="h1 pop">وش يقصد؟</div>
        <div class="h3 gold pop" style="margin-top:10px">تحليل مبالغ فيه</div>''')},
    {"dur": 2.2, "sfx": [(0.05, "tick")], "html": reading(1, '<span class="gold" style="color:#b08a3e">سنتواصل</span> معك', "متفائل: خلاص توظفت")},
    {"dur": 2.2, "sfx": [(0.05, "tick")], "html": reading(2, 'سنتواصل <span style="color:#b08a3e">معك</span>', "يعني أنا بالذات؟")},
    {"dur": 2.2, "sfx": [(0.05, "tick")], "html": reading(3, 'سنتواصل معك…', "الصمت الثقيل")},
    {"dur": 2.4, "sfx": [(0.05, "buzz")], "html": st('''
        <div style="height:120px"></div>
        <div class="count pop">اليوم 23</div>
        <div class="h2 pop" style="margin-top:30px">وأنا أحدّث الإيميل</div>
        <div class="h2 gold pop">كل 5 دقايق</div>''')},
    {"dur": 3.4, "sfx": [(0.05, "ding")], "html": st('''
        <div style="height:120px"></div>
        <div class="chip pop">من جهة الموارد البشرية</div>
        <div class="h2 pop" style="margin-top:30px">أحيانًا ما يتواصلون</div>
        <div class="h2 gold pop">لأن السيرة ما عدّت فرز ATS أصلًا</div>''')},
    {"dur": 3.2, "sfx": [(0.05, "ding")], "html": end_card("الناس في موسم الرياض… وأنا؟", 2, 5)},
]}

def kbd(on):
    keys = "".join(f'<b class="{"on" if i in on else ""}"></b>' for i in range(30))
    return f'<div class="kbd">{keys}</div>'

def doing(txt, n, on):
    return st(f'''
      <div class="h3 dim">الناس في موسم الرياض… وأنا:</div>
      <div style="height:80px"></div>
      <div class="doc pop"><i class="t"></i><i></i><i style="width:80%"></i><i></i><i style="width:70%"></i><i></i><i style="width:55%"></i></div>
      <div class="h2 gold pop" style="margin-top:60px">{txt}</div>
      {kbd(on)}''')

EP3 = {"name": "seera-hr-12", "badge": "يوميات دوّار وظيفة · الحلقة 3", "beats": [
    {"dur": 2.2, "sfx": [(0.05, "whoosh")], "html": st('''
        <div style="height:200px"></div>
        <div class="h1 pop">الناس في<br><span class="gold">موسم الرياض</span></div>
        <div class="h1 pop" style="margin-top:60px">وأنا…</div>''')},
    {"dur": 2.0, "sfx": [(0.0, "type")], "html": doing("أعدّل سيرتي للمرة 14", 1, {3, 7, 12, 18})},
    {"dur": 1.8, "sfx": [(0.0, "type")], "html": doing("أغيّر الخط", 2, {1, 9, 15, 22})},
    {"dur": 1.8, "sfx": [(0.0, "type")], "html": doing("أرجّعه زي ما كان", 3, {5, 11, 20, 26})},
    {"dur": 2.4, "sfx": [(0.0, "type"), (0.9, "type")], "html": doing("أقدّم على 30 وظيفة… بنفس السيرة", 4, {2, 8, 13, 24, 28})},
    {"dur": 3.0, "sfx": [(0.05, "ding")], "html": st('''
        <div style="height:220px"></div>
        <div class="h2 pop">أو…</div>
        <div class="h1 gold pop" style="margin-top:20px">خلّ أحد يكتبها لك صح</div>
        <div class="h2 pop" style="margin-top:20px">وروح الموسم</div>''')},
    {"dur": 3.2, "sfx": [(0.05, "ding")], "html": end_card("خبر توطين جديد يهم أهل المالية", 3, 5)},
]}

SRC = '<div class="src">المصدر: وزارة الموارد البشرية والتنمية الاجتماعية<br>(صحيفة سبق، 22 نوفمبر 2026)</div>'

EP4 = {"name": "seera-hr-13", "badge": "يوميات دوّار وظيفة · الحلقة 4", "beats": [
    {"dur": 2.4, "sfx": [(0.05, "buzz"), (0.5, "buzz")], "html": st('''
        <div style="height:150px"></div>
        <div class="chip pop">خبر رسمي</div>
        <div class="h1 pop" style="margin-top:30px">محاسب؟<br>محلل مالي؟</div>
        <div class="h1 gold pop" style="margin-top:20px">هذا الخبر لك</div>''')},
    {"dur": 3.0, "sfx": [(0.05, "pop")], "html": st('''
        <div style="height:150px"></div>
        <div class="h2 pop">توطين</div>
        <div class="count pop" style="margin:10px 0">17 مهنة مالية</div>
        <div class="h2 gold pop">بنسبة 50% في القطاع الخاص</div>''') + SRC},
    {"dur": 3.2, "sfx": [(0.05, "pop")], "html": st('''
        <div class="h3 dim" style="margin-bottom:30px">من المهن المشمولة:</div>
        <div style="text-align:center" class="pop">
          <span class="chip">محلل مالي</span><span class="chip">مستشار مالي</span>
          <span class="chip">مدير استثمار</span><span class="chip">أخصائي خزينة</span>
          <span class="chip">مدير ائتمان</span><span class="chip">مستشار استثمار</span>
          <span class="chip">أخصائي تخطيط مالي</span><span class="chip">أخصائي رقابة مالية</span>
        </div>
        <div class="h2 gold pop" style="margin-top:30px">+ 9 مهن ثانية</div>''') + SRC},
    {"dur": 3.0, "sfx": [(0.05, "tick")], "html": st('''
        <div style="height:150px"></div>
        <div class="h3 pop">يبدأ التطبيق</div>
        <div class="count pop" style="font-size:120px;margin:20px 0">23 مايو 2027</div>
        <div class="h3 dim pop">للمنشآت اللي عندها عاملين أو أكثر في هالمهن</div>''') + SRC},
    {"dur": 2.8, "sfx": [(0.0, "tick"), (0.4, "tick"), (0.8, "tick"), (1.2, "ding")], "html": st('''
        <div style="height:200px"></div>
        <div class="h2 pop">الوقت يمشي…</div>
        <div class="h1 gold pop" style="margin-top:20px">سيرتك جاهزة؟</div>
        <div class="h1 pop" style="margin-top:40px">يلا يلا يلا</div>''')},
    {"dur": 3.2, "sfx": [(0.05, "ding")], "html": end_card("سنتي 2026 في البحث عن وظيفة… شهر بشهر", 4, 5)},
]}

MONTHS = [
    ("يناير", "قدّمت على 20 وظيفة"), ("فبراير", "ولا رد"), ("مارس", "مقابلة وحدة!"),
    ("أبريل", "«سنتواصل معك»"), ("مايو", "ما تواصلوا"), ("يونيو", "غيّرت خط السيرة"),
    ("يوليو", "الصيف… الكل مسافر"), ("أغسطس", "قدّمت على 20 ثانية"), ("سبتمبر", "ولا رد (مرة ثانية)"),
    ("أكتوبر", "سألت واحد شغله HR"), ("نوفمبر", "عرفت إن المشكلة ممكن تكون في السيرة"), ("ديسمبر", "قررت: 2027 غير"),
]

def month_beat(i):
    m, txt = MONTHS[i]
    pct = int((i + 1) / 12 * 100)
    return {"dur": 1.05 if i < 11 else 1.8, "sfx": [(0.02, "tick" if i < 11 else "ding")], "html": st(f'''
        <div class="h3 dim">سنتي 2026 في البحث عن وظيفة</div>
        <div style="height:240px"></div>
        <div class="month pop">{m}</div>
        <div class="h1 pop" style="margin-top:20px;font-size:{86 if len(txt) < 22 else 72}px">{txt}</div>
        <div class="bar" style="margin-top:120px"><i style="width:{pct}%"></i></div>''')}

EP5 = {"name": "seera-hr-14", "badge": "يوميات دوّار وظيفة · الحلقة 5", "beats": [
    {"dur": 2.2, "sfx": [(0.05, "whoosh")], "html": st('''
        <div style="height:200px"></div>
        <div class="h1 pop">سنتي 2026</div>
        <div class="h2 gold pop" style="margin-top:20px">في البحث عن وظيفة</div>
        <div class="h2 pop" style="margin-top:20px">في 15 ثانية</div>''')},
] + [month_beat(i) for i in range(12)] + [
    {"dur": 3.4, "sfx": [(0.05, "ding")], "html": st('''
        <div style="height:120px"></div>
        <div class="h2 pop">وش كان شهرك الأصعب؟</div>
        <div class="h3 gold pop" style="margin-top:10px">اكتبه بالتعليقات</div>''') .replace('</div>\n', '</div>\n', 1, 5)},
    {"dur": 3.0, "sfx": [(0.05, "ding")], "html": end_card("", 5, 5).replace(
        '<div class="price">', '<div class="next slide"><div class="txt">مقاطع جديدة كل يوم</div></div><div class="price">')},
]}

VIDEOS = [EP1, EP2, EP3, EP4, EP5]
