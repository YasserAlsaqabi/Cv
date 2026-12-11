from gen import end_card

def st(inner, style=""):
    return f'<div class="stage" style="{style}">{inner}</div>'

def iso(x):
    return f'<span style="unicode-bidi:isolate;direction:ltr;display:inline-block">{x}</span>'

NOTE_EX = '<div class="note">* أمثلة توضيحية</div>'
def SRC(t):
    return f'<div class="src">المصدر: {t}</div>'

def hook(l1, l2, l3=""):
    x = f'<div class="h2">{l1}</div><div class="h1 gold" style="margin-top:16px">{l2}</div>'
    if l3: x += f'<div class="h3" style="margin-top:26px">{l3}</div>'
    return st(x)

def B(dur, html, sfx="pop", anim=True):
    return {"dur": dur, "sfx": [(0.05, sfx)], "html": html, "anim": anim}

def H(html):  # first beat: fully visible on frame 1 (no fade-in)
    return {"dur": 2.2, "sfx": [(0.0, "whoosh")], "html": html, "anim": False}

def E(next_title, ep):
    return {"dur": 3.2, "sfx": [(0.05, "ding")], "html": end_card(next_title, ep)}

def ep(n, file_no, beats):
    return {"name": f"seera-hr-{file_no}", "badge": f"يوميات دوّار وظيفة · الحلقة {n}", "beats": beats}

# ---------- Ep8: wipe the lens (before/after) ----------
def lens(before, after, clear):
    if not clear:
        return st(f'''<div class="h3 dim" style="margin-bottom:30px">سطر من سيرتك…</div>
          <div class="card" style="filter:blur(9px)"><div class="txt">{after}</div></div>
          <div class="h3 gold pop" style="margin-top:40px">«{before}»</div>
          <div class="h3 dim" style="margin-top:10px">مغبّش… ما يبيّن شي</div>''') + NOTE_EX
    return st(f'''<div class="h3 dim" style="margin-bottom:30px">بعد ما مسحنا العدسة</div>
          <div class="card gold pop"><div class="txt">{after}</div></div>
          <div class="h3 dim" style="margin-top:40px">بدل: «{before}»</div>''') + NOTE_EX

EP8 = ep(8, 17, [
    H(hook("سيرتك مغبّشة؟", "خلني أمسح العدسة", "وشوف الفرق")),
    B(2.0, lens("مسؤول مبيعات", "حققت 120% من هدف المبيعات الشهري", False), "tick"),
    B(2.4, lens("مسؤول مبيعات", "حققت 120% من هدف المبيعات الشهري", True), "whoosh"),
    B(2.0, lens("أجيد الإكسل", "أعددت تقارير أسبوعية وفرت ساعتين عمل", False), "tick"),
    B(2.4, lens("أجيد الإكسل", "أعددت تقارير أسبوعية وفرت ساعتين عمل", True), "whoosh"),
    B(2.6, st('''<div class="h2 pop">نفس الخبرة</div>
        <div class="h1 gold pop" style="margin-top:16px">بس صارت واضحة</div>'''), "ding"),
    E("شنطة أول مقابلة: وش تحط فيها؟", 8),
])

# ---------- Ep9: interview bag checklist (basket trend) ----------
BAG = ["نسختين من سيرتك", "هويتك الوطنية", "قلم ودفتر صغير", "جواب «عرّفنا عن نفسك»", "سؤال تسأله أنت في الآخر"]
def bag(k):
    rows = "".join(
        f'<div class="card {"gold pop" if i == k-1 else ""}" style="padding:26px 44px;margin-bottom:22px"><div class="txt" style="font-size:52px">{i+1}. {t}</div></div>'
        for i, t in enumerate(BAG[:k]))
    return st(f'<div class="h3 gold" style="margin-bottom:30px">شنطة أول مقابلة</div><div style="width:100%">{rows}</div>')

EP9 = ep(9, 18, [
    H(hook("بكرة أول مقابلة؟", "جهّز شنطتك معي", "5 أشياء لا تنساها")),
    B(1.8, bag(1)), B(1.8, bag(2)), B(1.8, bag(3)), B(2.0, bag(4)), B(2.4, bag(5), "ding"),
    B(2.4, st('''<div class="h2 pop">والأهم من الشنطة؟</div>
        <div class="h1 gold pop" style="margin-top:16px">السيرة اللي وصلتك للمقابلة</div>'''), "ding"),
    E("ترجمة رسمية لإعلانات الوظائف", 9),
])

# ---------- Ep10: job-ad translations ----------
def tr(said, meant):
    return st(f'''<div class="h3 dim" style="margin-bottom:24px">ترجمة إعلانات الوظائف</div>
      <div class="card"><div class="lab" style="color:#8a7f95">الإعلان يقول:</div><div class="txt">«{said}»</div></div>
      <div class="h2 gold" style="margin:30px 0">↓</div>
      <div class="card gold pop"><div class="lab">الترجمة:</div><div class="txt">{meant}</div></div>''')

EP10 = ep(10, 19, [
    H(hook("إعلانات الوظائف", "بعد الترجمة الرسمية", "لا تقدّم قبل تشوف")),
    B(2.4, tr("بيئة عمل كالعائلة", "بنتصل عليك يوم الجمعة")),
    B(2.4, tr("مطلوب خبرة 5 سنوات", "للخريجين الجدد")),
    B(2.4, tr("راتب مجزٍ", "بنتفاهم… بعدين")),
    B(2.4, tr("مهام أخرى يكلَّف بها", "كل شي ثاني")),
    B(2.6, st('''<div class="h2 pop">ضحكنا… بس جد</div>
        <div class="h1 gold pop" style="margin-top:16px">اقرأ الإعلان وفصّل سيرتك عليه</div>'''), "ding"),
    E("78% يدوّرون وظيفة جديدة… ليه؟", 10),
])

# ---------- Ep11: 78% stat (Michael Page via Gulf Business) ----------
MP = "دليل رواتب مايكل بيج للسعودية (نسخة 2027)، عبر موقع " + iso("Gulf Business") + "، 19 نوفمبر 2026"
EP11 = ep(11, 20, [
    H(st('''<div class="count">78%</div>
        <div class="h2" style="margin-top:30px">من المهنيين في السعودية</div>
        <div class="h2 gold" style="margin-top:10px">يدوّرون وظيفة جديدة</div>''' + SRC(MP))),
    B(2.6, st('''<div class="h2 pop">و97% منفتحين</div>
        <div class="h1 gold pop" style="margin-top:16px">على فرصة ثانية</div>''' + SRC(MP))),
    B(2.8, st('''<div class="h3 dim pop">ليه يغيّرون؟</div>
        <div class="card pop" style="margin-top:30px"><div class="txt">60% الراتب من أهم الاعتبارات</div></div>
        <div class="card gold pop" style="margin-top:24px"><div class="txt">44% عشان الترقية</div></div>''' + SRC(MP))),
    B(2.6, st('''<div class="h2 pop">والشركات؟</div>
        <div class="h1 gold pop" style="margin-top:16px">صارت أدقّ في الاختيار</div>''' + SRC(MP))),
    B(2.6, st('''<div class="h2 pop">يعني المنافسة قوية</div>
        <div class="h1 gold pop" style="margin-top:16px">وسيرتك لازم تبرز</div>'''), "ding"),
    E("أسئلة المقابلة… واللي في بالك", 11),
])

# ---------- Ep12: interview questions vs what you think ----------
def qa(q, think):
    return st(f'''<div class="who">مسؤول التوظيف</div>
      <div class="bubble">{q}</div>
      <div style="height:90px"></div>
      <div class="chip pop">اللي في بالك</div>
      <div class="h2 gold pop" style="margin-top:20px">{think}</div>''')

EP12 = ep(12, 21, [
    H(hook("أسئلة المقابلة", "واللي يدور في بالك", "كن صادق 😅".replace(" 😅", ""))),
    B(2.4, qa("وين تشوف نفسك بعد 5 سنين؟", "على كرسيك هذا")),
    B(2.4, qa("ليش نوظفك أنت؟", "لأني محتاج راتب")),
    B(2.4, qa("وش أكبر عيوبك؟", "إني جاوبت على هالسؤال")),
    B(2.4, qa("عندك أي سؤال لنا؟", "متى أبدأ؟")),
    B(2.6, st('''<div class="h2 pop">في بالك قلها…</div>
        <div class="h1 gold pop" style="margin-top:16px">بس قدّام اللجنة جهّز جوابك</div>'''), "ding"),
    E("3 أخطاء في سيرتك تفضحك", 12),
])

# ---------- Ep13: embarrassing CV mistakes ----------
def mis(n, title, bad, good):
    return st(f'''<div class="chip pop">غلطة {n}</div>
      <div class="h2 pop" style="margin:24px 0 30px">{title}</div>
      <div class="card"><div class="lab" style="color:#b0473e">لا ✗</div><div class="txt">{bad}</div></div>
      <div class="card gold pop" style="margin-top:24px"><div class="lab">نعم ✓</div><div class="txt">{good}</div></div>''') + NOTE_EX

EP13 = ep(13, 22, [
    H(hook("3 أخطاء في سيرتك", "تفضحك قبل المقابلة")),
    B(2.6, mis(1, "الإيميل", iso("prince_99@mail.com"), "اسمك الحقيقي في الإيميل")),
    B(2.6, mis(2, "اسم الملف", iso("CV final final2.pdf"), iso("Ahmed-Alharbi-CV.pdf"))),
    B(2.6, mis(3, "الصورة", "سيلفي من السيارة", "صورة رسمية أو بدون صورة")),
    B(2.6, st('''<div class="h2 pop">أخطاء صغيرة…</div>
        <div class="h1 gold pop" style="margin-top:16px">بس أول انطباع</div>'''), "ding"),
    E("في عالم التوظيف…", 13),
])

# ---------- Ep14: "In this town" stories format ----------
def town(line, sub=""):
    s = f'<div class="h3 gold pop" style="margin-top:24px">{sub}</div>' if sub else ""
    return st(f'''<div class="h3 dim">في عالم التوظيف…</div>
      <div class="h2 pop" style="margin-top:30px">{line}</div>{s}''')

EP14 = ep(14, 23, [
    H(hook("في عالم التوظيف", "عندنا قصص غريبة")),
    B(2.4, town("تقدّم على 100 وظيفة", "بنفس السيرة… بدون تعديل")),
    B(2.4, town("الإعلان: «مطلوب فورًا»", "والرد بعد شهرين")),
    B(2.4, town("المقابلة 10 دقايق", "والطريق لها ساعة زحمة")),
    B(2.4, town("تكتب «أجيد العمل تحت الضغط»", "وتنضغط من سؤال «عرّفنا عن نفسك»")),
    B(2.6, st('''<div class="h2 pop">قصتك وشي؟</div>
        <div class="h1 gold pop" style="margin-top:16px">اكتبها بالتعليقات</div>'''), "ding"),
    E("وش أهم شي عندك: الراتب ولا الترقية؟", 14),
])

# ---------- Ep15: salary vs promotion poll ----------
def poll(a, pa, b, pb, show):
    def row(t, p):
        return f'''<div style="width:100%;margin-top:40px"><div class="h3" style="text-align:right">{t}{(" · " + str(p) + "%") if show else ""}</div>
          <div class="bar" style="margin-top:14px;height:34px"><i style="width:{p if show else 0}%"></i></div></div>'''
    return st('<div class="h2">لو خيّروك؟</div>' + row(a, pa) + row(b, pb) + (SRC(MP) if show else ""))

EP15 = ep(15, 24, [
    H(hook("راتب أعلى", "ولا ترقية أسرع؟", "اختار بسرعة")),
    B(3.0, poll("الراتب من أهم الاعتبارات", 60, "الترقية سبب رئيسي للتغيير", 44, False), "tick"),
    B(3.2, poll("الراتب من أهم الاعتبارات", 60, "الترقية سبب رئيسي للتغيير", 44, True), "ding"),
    B(2.6, st('''<div class="h3 dim pop">نسب من استبيان… مو اختيار واحد</div>
        <div class="h2 pop" style="margin-top:16px">وكل واحد له أكثر من سبب</div>''' + SRC(MP))),
    B(2.6, st('''<div class="h2 pop">أنت وش تختار؟</div>
        <div class="h1 gold pop" style="margin-top:16px">قل بالتعليقات</div>'''), "ding"),
    E("قروب الدفعة بعد التخرج", 15),
])

# ---------- Ep16: graduates group chat ----------
def chat(msgs):
    out = ""
    for i, (who, m) in enumerate(msgs):
        last = i == len(msgs) - 1
        out += f'<div class="who" style="margin-top:22px">{who}</div><div class="bubble {"pop" if last else ""}" style="font-size:52px;padding:30px 44px">{m}</div>'
    return st('<div class="h3 gold" style="margin-bottom:10px">قروب الدفعة 🎓</div>'.replace(" 🎓", "") + out)

MSGS = [("الشهر الأول", "مبروك التخرج يا شباب!"), ("الشهر الثالث", "أحد سمع عن وظايف؟"),
        ("الشهر السادس", "قدّمت على 40 وظيفة"), ("الشهر التاسع", "أحد عنده سيرة أشوفها؟")]
EP16 = ep(16, 25, [
    H(hook("قروب الدفعة", "بعد التخرج بسنة", "مين عاشها؟")),
    B(2.2, chat(MSGS[:1])), B(2.2, chat(MSGS[:2])), B(2.2, chat(MSGS[:3])), B(2.4, chat(MSGS[:4]), "ding"),
    B(2.6, st('''<div class="h2 pop">آخر رسالة هي البداية الصح</div>
        <div class="h1 gold pop" style="margin-top:16px">ابدأ بسيرتك</div>'''), "ding"),
    E("شركات ناوية توظف بالذكاء الاصطناعي", 16),
])

# ---------- Ep17: AI recruitment tools ----------
def tip(n, t, sub):
    return st(f'''<div class="chip pop">نصيحة {n}</div>
      <div class="h2 pop" style="margin-top:24px">{t}</div>
      <div class="h3 gold pop" style="margin-top:20px">{sub}</div>''')

EP17 = ep(17, 26, [
    H(st('''<div class="h2">نص أصحاب العمل ناويين</div>
        <div class="h1 gold" style="margin-top:16px">يوظفون بأدوات ذكاء اصطناعي</div>''' + SRC(MP))),
    B(2.6, tip(1, "استخدم كلمات الإعلان نفسها", "المسمى والمهارات كما هي")),
    B(2.6, tip(2, "عناوين أقسام واضحة", "الخبرات · التعليم · المهارات")),
    B(2.6, tip(3, "لا جداول ولا صور فيها نص", "النظام ما يقراها صح")),
    B(2.6, st('''<div class="h2 pop">احفظ المقطع</div>
        <div class="h1 gold pop" style="margin-top:16px">قبل تقديمك الجاي</div>'''), "ding"),
    E("أول راتب: الخطة vs الواقع", 17),
])

# ---------- Ep18: first salary plan vs reality ----------
def pr(plan, real):
    return st(f'''<div class="h3 dim" style="margin-bottom:24px">أول راتب</div>
      <div class="card"><div class="lab" style="color:#8a7f95">الخطة:</div><div class="txt">{plan}</div></div>
      <div class="h2 gold" style="margin:30px 0">↓</div>
      <div class="card gold pop"><div class="lab">الواقع:</div><div class="txt">{real}</div></div>''')

EP18 = ep(18, 27, [
    H(hook("أول راتب", "الخطة ضد الواقع", "مين عاشها؟")),
    B(2.4, pr("بدّخر نصه", "دخرت نص يوم")),
    B(2.4, pr("بعزم أهلي", "وعزمت الشلة بعد")),
    B(2.4, pr("بشتري سيارة", "دفعة أولى لجوال")),
    B(2.4, pr("بعيش حياتي", "أنتظر الراتب الجاي")),
    B(2.6, st('''<div class="h2 pop">بس أول راتب</div>
        <div class="h1 gold pop" style="margin-top:16px">يبدأ من أول سيرة</div>'''), "ding"),
    E("كلمات تضعّف سيرتك… وبدائلها", 18),
])

# ---------- Ep19: weak words -> strong verbs ----------
def sw(weak, strong):
    return st(f'''<div class="h3 dim" style="margin-bottom:24px">بدّل الكلمة</div>
      <div class="card"><div class="txt" style="text-decoration:line-through;text-decoration-color:#b0473e">{weak}</div></div>
      <div class="h2 gold" style="margin:30px 0">↓</div>
      <div class="card gold pop"><div class="txt">{strong}</div></div>''')

EP19 = ep(19, 28, [
    H(hook("4 كلمات", "تضعّف سيرتك", "وهذي بدائلها")),
    B(2.2, sw("مسؤول عن", "أدرت")), B(2.2, sw("ساعدت في", "شاركت في تنفيذ")),
    B(2.2, sw("عملت على", "طوّرت")), B(2.2, sw("أعرف", "أتقن")),
    B(2.6, st('''<div class="h2 pop">كلمة وحدة</div>
        <div class="h1 gold pop" style="margin-top:16px">تغيّر الانطباع كله</div>'''), "ding"),
    E("ملخص سنتك الوظيفية 2026", 19),
])

# ---------- Ep20: "Wrapped" year-end ----------
def wr(lab, val, sub):
    return st(f'''<div class="h3 gold">ملخص سنتك الوظيفية {iso("2026")}</div>
      <div class="h3 dim pop" style="margin-top:50px">{lab}</div>
      <div class="count pop" style="margin-top:20px;font-size:104px;text-align:center;line-height:1.2">{val}</div>
      <div class="h3 pop" style="margin-top:20px">{sub}</div>''')

EP20 = ep(20, 29, [
    H(st(f'''<div class="h2">ملخص سنتك</div>
        <div class="h1 gold" style="margin-top:16px">الوظيفية {iso("2026")}</div>
        <div class="h3" style="margin-top:26px">نسخة دوّار الوظيفة</div>''')),
    B(2.4, wr("أكثر جملة سمعتها", "«سنتواصل معك»", "وما تواصلوا"), "tick"),
    B(2.4, wr("أكثر ملف فتحته", "سيرتي", "وعدلت فيها مرات")),
    B(2.4, wr("أكثر سؤال انسأل", "«عرّفنا عن نفسك»", "وكل مرة توتر")),
    B(2.4, wr("هدفك في " + iso("2027"), "وظيفة جديدة", "تبدأ بسيرة قوية"), "ding"),
    B(2.4, st('''<div class="h2 pop">وش كان ملخصك أنت؟</div>
        <div class="h1 gold pop" style="margin-top:16px">اكتبه بالتعليقات</div>'''), "ding"),
    E("5 دقايق تعدّل فيها سيرتك اليوم", 20),
])

# ---------- Ep21: 5-minute weekend fix ----------
EP21 = ep(21, 30, [
    H(hook("عندك 5 دقايق؟", "عدّل سيرتك الحين", "3 خطوات بس")),
    B(2.6, tip(1, "حدّث رقمك وإيميلك", "أول شي يشوفه مسؤول التوظيف")),
    B(2.6, tip(2, "حط إنجاز بالأرقام", "بدل وصف المهام")),
    B(2.6, tip(3, "احذف الخبرات القديمة جدًا", "خلها صفحة أو صفحتين")),
    B(2.6, st('''<div class="h2 pop">جمعة مباركة</div>
        <div class="h1 gold pop" style="margin-top:16px">وأسبوع فيه ردود حلوة</div>'''), "ding"),
    E("حلقات جديدة كل يوم", 21),
])

VIDEOS = [EP8, EP9, EP10, EP11, EP12, EP13, EP14, EP15, EP16, EP17, EP18, EP19, EP20, EP21]
