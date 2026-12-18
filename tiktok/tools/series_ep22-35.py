"""Episodes 22-35 of «يوميات دوّار وظيفة» (week of 18-25 Dec 2026).
Retention system: hook opens a loop (numbered list, best item last), beats <=2.2s,
weekly discount code SEERA22 shown ONLY on the end card."""
from gen import end_card

CODE, VALID = "SEERA22", "25 ديسمبر"
PROMISE = "كود خصم 20% في آخر المقطع"

def st(inner, style=""):
    return f'<div class="stage" style="{style}">{inner}</div>'

def iso(x):
    return f'<span style="unicode-bidi:isolate;direction:ltr;display:inline-block">{x}</span>'

NOTE_EX = '<div class="note">* أمثلة توضيحية</div>'
def SRC(t):
    return f'<div class="src">المصدر: {t}</div>'

def hook(l1, l2, l3=""):
    x = f'<div class="h2">{l1}</div><div class="h1 gold" style="margin-top:16px">{l2}</div>'
    if l3: x += f'<div class="chip" style="margin-top:36px">{l3}</div>'
    return st(x)

def B(dur, html, sfx="pop", anim=True):
    return {"dur": dur, "sfx": [(0.05, sfx)], "html": html, "anim": anim}

def H(html):  # first beat: fully visible on frame 1 (no fade-in)
    return {"dur": 2.2, "sfx": [(0.0, "whoosh")], "html": html, "anim": False}

FOLLOW = '<div class="h3" style="font-size:34px;margin-top:26px;color:rgba(255,255,255,.75)">كل جمعة كود خصم جديد — تابع عشان ما يفوتك</div>'
def E(next_title, ep):
    html = end_card(next_title, ep, code=CODE, valid=VALID)
    html = html.rstrip()
    assert html.endswith("</div>")
    html = html[:-6] + FOLLOW + "</div>"
    return {"dur": 3.2, "sfx": [(0.05, "ding")], "html": html, "promise": None}

def ep(n, file_no, beats):
    return {"name": f"seera-hr-{file_no}", "badge": f"يوميات دوّار وظيفة · الحلقة {n}",
            "promise": PROMISE, "beats": beats}

# numbered build-up list: items[:k] shown, newest one highlighted
def lst(title, items, k, size=50, last_tag=""):
    rows = ""
    for i, t in enumerate(items[:k]):
        cur = i == k - 1
        tag = f' <span style="font-size:34px;opacity:.8">{last_tag}</span>' if (cur and last_tag and k == len(items)) else ""
        rows += (f'<div class="card {"gold pop" if cur else ""}" style="padding:24px 40px;margin-bottom:20px">'
                 f'<div class="txt" style="font-size:{size}px">{i+1}. {t}{tag}</div></div>')
    return st(f'<div class="h3 gold" style="margin-bottom:26px">{title}</div><div style="width:100%">{rows}</div>')

def tr(head, said, meant, n=None, lab1="يقولون:", lab2="الترجمة:"):
    num = f'<span class="chip" style="font-size:34px;padding:6px 22px;margin:0 0 18px">{n}</span>' if n else ""
    return st(f'''{num}<div class="h3 dim" style="margin-bottom:20px">{head}</div>
      <div class="card"><div class="lab" style="color:#8a7f95">{lab1}</div><div class="txt" style="font-size:56px">«{said}»</div></div>
      <div class="h2 gold" style="margin:20px 0">↓</div>
      <div class="card gold pop"><div class="lab">{lab2}</div><div class="txt" style="font-size:56px">{meant}</div></div>''')

def close(a, b, sfx="ding"):
    return B(2.2, st(f'<div class="h2 pop">{a}</div><div class="h1 gold pop" style="margin-top:16px;font-size:96px">{b}</div>'), sfx)

def person(n, who, line, total):
    return st(f'''<div class="chip" style="font-size:34px;padding:6px 22px">{n} من {total}</div>
      <div class="h2 gold" style="margin:26px 0 30px">{who}</div>
      <div class="bubble">{line}</div>''')

def tf(n, q, ans, why):
    ok = ans == "صح"
    col = "#3f7d4e" if ok else "#a3423a"
    return st(f'''<div class="chip" style="font-size:34px;padding:6px 22px">سؤال {n} من 4</div>
      <div class="card" style="margin-top:26px"><div class="txt" style="font-size:54px">{q}</div></div>
      <div class="pop" style="margin-top:30px;background:{col};color:#fff;font-size:72px;font-weight:900;padding:14px 60px;border-radius:30px">{ans}</div>
      <div class="h3 pop" style="margin-top:24px;font-size:46px">{why}</div>''')

def ba(n, before, after):
    return st(f'''<div class="chip" style="font-size:34px;padding:6px 22px">لقطة {n} من 4</div>
      <div class="card" style="margin-top:24px;opacity:.85"><div class="lab" style="color:#8a7f95">قبل:</div><div class="txt" style="font-size:50px">{before}</div></div>
      <div class="h2 gold" style="margin:16px 0">↓</div>
      <div class="card gold pop"><div class="lab">بعد:</div><div class="txt" style="font-size:50px">{after}</div></div>''') + NOTE_EX

def stage_(n, name, line, total=5):
    pct = int(100 * n / total)
    return st(f'''<div class="h3 dim">المرحلة {n} من {total}</div>
      <div class="h1 gold pop" style="margin-top:20px">{name}</div>
      <div class="h3 pop" style="margin-top:30px">{line}</div>
      <div class="bar"><i style="width:{pct}%"></i></div>''')

# ---------- Ep22: rejection emails, translated ----------
EP22 = ep(22, 31, [
    H(hook("رسايل الرفض", "بعد الترجمة الرسمية", "4 رسايل… الأخيرة توجع")),
    B(2.1, tr("رسايل الرفض", "نشكرك على اهتمامك", "لا", "1")),
    B(2.1, tr("رسايل الرفض", "سنحتفظ بسيرتك في قاعدة بياناتنا", "مع السلامة", "2")),
    B(2.1, tr("رسايل الرفض", "تمت مراجعة طلبك بعناية", "الفرز الآلي رفضه", "3")),
    B(2.2, tr("رسايل الرفض", "وجدنا مرشحاً أنسب", "خبرة 10 سنين وراتب خريج", "4"), "buzz"),
    close("ضحكنا… بس جد", "خلّ سيرتك تعدّي الفرز"),
    E("قرار توطين جديد: 3 أرقام لازم تعرفها", 22),
])

# ---------- Ep23: transport & logistics localization (news) ----------
SRC_T = "وزارة الموارد البشرية والتنمية الاجتماعية · صحيفة عكاظ، 17 ديسمبر 2026"
def num(n, big, line):
    return st(f'''<div class="chip" style="font-size:34px;padding:6px 22px">رقم {n} من 3</div>
      <div class="count" style="margin-top:30px">{big}</div>
      <div class="h2" style="margin-top:26px;font-size:66px">{line}</div>''' + SRC(SRC_T))
EP23 = ep(23, 32, [
    H(st('''<div class="h2">قرار توطين جديد</div>
        <div class="h1 gold" style="margin-top:16px">3 أرقام لازم تعرفها</div>
        <div class="chip" style="margin-top:36px">الثالث أكبرها</div>''' + SRC(SRC_T))),
    B(2.2, num(1, "16", "مهنة في النقل والخدمات اللوجستية")),
    B(2.2, num(2, "50%", "مدير ميناء ومدير عمليات موانئ")),
    B(2.2, num(3, "70%", "سائق حافلة نقل تعليمي حكومي"), "ding"),
    B(2.2, st('''<div class="h3 dim pop">يبدأ التطبيق</div>
        <div class="h1 gold pop" style="margin-top:16px">17 يونيو 2027</div>''' + SRC(SRC_T))),
    close("تخصصك لوجستي أو بحري؟", "جهّز سيرتك من الحين"),
    E("قروب العائلة لما تقول: أدوّر وظيفة", 23),
])

# ---------- Ep24: family group chat when you say you're job hunting ----------
EP24 = ep(24, 33, [
    H(hook("قلت في قروب العائلة:", "«أدوّر وظيفة»", "4 ردود… الأخير في كل عائلة")),
    B(2.1, person(1, "العم", "أبشر… بكلم لك واحد 📞", 4)),
    B(2.1, person(2, "الخالة", "ليش ما تتوظف في أرامكو؟", 4)),
    B(2.1, person(3, "الأخ الصغير", "سوّ تيك توك وارتاح", 4)),
    B(2.2, person(4, "الجدة", "توكّل على الله… والله يرزقك ❤️", 4), "ding"),
    close("الدعاء معك…", "والسيرة علينا"),
    E("4 أشياء احذفها من سيرتك الليلة", 24),
])

# ---------- Ep25: delete these from your CV ----------
DEL = ["«المراجع متوفرة عند الطلب»", "إيميل قديم مثل " + iso("prince_2009@…"), "صورة سيلفي بدل صورة رسمية", "هدف وظيفي يصلح لأي أحد"]
EP25 = ep(25, 34, [
    H(hook("احذفها من سيرتك", "الليلة", "4 أشياء… الرابعة كلنا كاتبينها")),
    B(2.0, lst("احذف من سيرتك 🗑️", DEL, 1)),
    B(2.0, lst("احذف من سيرتك 🗑️", DEL, 2)),
    B(2.0, lst("احذف من سيرتك 🗑️", DEL, 3)),
    B(2.2, lst("احذف من سيرتك 🗑️", DEL, 4), "ding"),
    close("وحط بدالها", "إنجاز واحد فيه رقم"),
    E("5 مراحل بعد ما تقدّم على 50 وظيفة", 25),
])

# ---------- Ep26: 5 stages after applying to 50 jobs ----------
EP26 = ep(26, 35, [
    H(hook("قدّمت على 50 وظيفة؟", "تمر بـ 5 مراحل", "الخامسة كلنا وصلناها")),
    B(1.8, stage_(1, "الأمل", "تحدّث الإيميل كل دقيقة")),
    B(1.8, stage_(2, "الشك", "«يمكن راح للسبام؟»")),
    B(1.8, stage_(3, "الإنكار", "«أصلاً ما كنت أبيها»")),
    B(1.8, stage_(4, "الخطة البديلة", "«بفتح مشروع قهوة»")),
    B(2.2, stage_(5, "القبول", "تقدّم على 50 ثانية 😅"), "ding"),
    close("بس قبل الـ 50 الجاية", "راجع سيرتك"),
    E("صح ولا خطأ: 4 أسئلة عن سيرتك", 26),
])

# ---------- Ep27: true/false quiz ----------
EP27 = ep(27, 36, [
    H(hook("صح ولا خطأ؟", "4 أسئلة عن سيرتك", "الرابع يغلط فيه كثير")),
    B(2.2, tf(1, "سيرة الخريج لازم تكون صفحتين", "خطأ", "صفحة وحدة مرتبة تكفي")),
    B(2.2, tf(2, "نفس السيرة تنفع لكل الوظائف", "خطأ", "فصّلها على كل إعلان")),
    B(2.2, tf(3, "الأرقام في الإنجازات تفرق", "صح", "«وفّرت 20%» أقوى من «ساهمت»")),
    B(2.2, tf(4, "الجداول والأيقونات تساعدك مع " + iso("ATS"), "خطأ", "ممكن تلخبط القراءة الآلية"), "ding"),
    close("كم جبت من 4؟", "اكتب درجتك تحت"),
    E("أسوأ 4 ردود على «عرّفنا عن نفسك»", 27),
])

# ---------- Ep28: worst answers to "tell us about yourself" ----------
BAD = ["يقرأ بياناته من الهوية", "«كل شي مكتوب في السيرة»", "«أنا شخص طموح ومجتهد» وبس", "«صراحة أدوّر أي وظيفة»"]
EP28 = ep(28, 37, [
    H(hook("«عرّفنا عن نفسك»", "أسوأ 4 ردود", "الرابع أخطرها")),
    B(2.0, lst("أسوأ الردود ❌", BAD, 1)),
    B(2.0, lst("أسوأ الردود ❌", BAD, 2)),
    B(2.0, lst("أسوأ الردود ❌", BAD, 3)),
    B(2.2, lst("أسوأ الردود ❌", BAD, 4), "buzz"),
    B(2.2, st('''<div class="h3 dim pop">الصح؟ 3 جمل بس</div>
        <div class="card gold pop" style="margin-top:26px"><div class="txt" style="font-size:52px">مين أنت ← وش سويت ← ليش هالوظيفة</div></div>'''), "ding"),
    E("أول أسبوع دوام: 4 أشياء محد قالك عنها", 28),
])

# ---------- Ep29: first week at work ----------
WK = ["مين المدير الحقيقي في القسم", "قروبات الواتساب أكثر من المهام", "وين مكينة القهوة… أهم سؤال", "اكتب كل إنجاز من أول يوم"]
EP29 = ep(29, 38, [
    H(hook("أول أسبوع دوام", "4 أشياء محد قالك عنها", "الأخيرة أهمها")),
    B(2.0, lst("أول أسبوع 👔", WK, 1)),
    B(2.0, lst("أول أسبوع 👔", WK, 2)),
    B(2.0, lst("أول أسبوع 👔", WK, 3)),
    B(2.2, lst("أول أسبوع 👔", WK, 4), "ding"),
    close("ليش؟", "عشان سيرتك الجاية جاهزة"),
    E("نفس الخبرة… 4 لقطات قبل وبعد", 29),
])

# ---------- Ep30: before/after lines ----------
EP30 = ep(30, 39, [
    H(hook("نفس الخبرة", "4 لقطات قبل وبعد", "الأخيرة للخريجين")),
    B(2.2, ba(1, "مسؤول عن حساب الشركة", "رفعت متابعين الحساب من 2 ألف إلى 9 آلاف في 6 شهور")),
    B(2.2, ba(2, "عملت في خدمة العملاء", "أنهيت 40 طلب يوميًا بتقييم رضا 4.8 من 5")),
    B(2.2, ba(3, "متطوع في فعاليات", "نظّمت فعالية حضرها 300 شخص")),
    B(2.2, ba(4, "خريج بدون خبرة", "مشروع تخرج: نظام حجز استخدمه 120 طالب"), "ding"),
    close("الفرق؟", "رقم + نتيجة"),
    E("قبل 2027: 4 أشياء سوّها في سيرتك", 30),
])

# ---------- Ep31: before 2027 ----------
NY = ["حدّث رقمك وإيميلك", "أضف دورات وشهادات 2026", "احذف خبرة قديمة ما لها علاقة", "سمّ الملف " + iso("Name-CV-2027.pdf")]
EP31 = ep(31, 40, [
    H(hook("2027 بعد أيام", "4 أشياء سوّها في سيرتك", "الرابعة 10 ثواني بس")),
    B(2.0, lst("قبل 2027 ✅", NY, 1)),
    B(2.0, lst("قبل 2027 ✅", NY, 2)),
    B(2.0, lst("قبل 2027 ✅", NY, 3)),
    B(2.2, lst("قبل 2027 ✅", NY, 4), "ding"),
    close("احفظ المقطع 📌", "وسوّها الليلة"),
    E("قاموس الدوام: 5 كلمات تسمعها أول أسبوع", 31),
])

# ---------- Ep32: office dictionary ----------
EP32 = ep(32, 41, [
    H(hook("قاموس الدوام", "5 كلمات تسمعها أول أسبوع", "الخامسة أخطرها")),
    B(2.0, tr("قاموس الدوام · 1 من 5", iso("ASAP"), "أمس", None, "يقولون:", "يعني:")),
    B(2.0, tr("قاموس الدوام · 2 من 5", "اجتماع سريع", "ساعة ونص", None, "يقولون:", "يعني:")),
    B(2.0, tr("قاموس الدوام · 3 من 5", "خلّنا نتواصل بالإيميل", "مو الحين", None, "يقولون:", "يعني:")),
    B(2.0, tr("قاموس الدوام · 4 من 5", "بنشوف", "لا", None, "يقولون:", "يعني:")),
    B(2.2, tr("قاموس الدوام · 5 من 5", "أنت ماسك هالملف", "صار شغلك للأبد", None, "يقولون:", "يعني:"), "buzz"),
    E("4 أسئلة تسألها أنت في آخر المقابلة", 32),
])

# ---------- Ep33: questions to ask at the end of the interview ----------
QS = ["كيف شكل يوم عادي في الوظيفة؟", "وش أكبر تحدي يواجه الفريق؟", "وش يعني النجاح هنا بعد 3 شهور؟", "فيه شي في سيرتي تبون توضيحه؟"]
EP33 = ep(33, 42, [
    H(hook("«عندك سؤال لنا؟»", "لا تقول: لا", "4 أسئلة… الرابع يخليهم يتذكرونك")),
    B(2.0, lst("اسألهم أنت ❓", QS, 1, 46)),
    B(2.0, lst("اسألهم أنت ❓", QS, 2, 46)),
    B(2.0, lst("اسألهم أنت ❓", QS, 3, 46)),
    B(2.2, lst("اسألهم أنت ❓", QS, 4, 46), "ding"),
    close("احفظ المقطع 📌", "قبل مقابلتك الجاية"),
    E("المقابلة أونلاين: 4 مواقف صارت لنا كلنا", 33),
])

# ---------- Ep34: online interview moments ----------
ON = ["النت يقطع وقت سؤال الراتب", "تشرح 3 دقايق والمايك مقفل", "أحد يفتح الباب: «الغدا جاهز!»", "تنسى إنك مشارك الشاشة 😳"]
EP34 = ep(34, 43, [
    H(hook("المقابلة أونلاين", "4 مواقف صارت لنا كلنا", "الأخير الأسوأ")),
    B(2.0, lst("مقابلة أونلاين 💻", ON, 1)),
    B(2.0, lst("مقابلة أونلاين 💻", ON, 2)),
    B(2.0, lst("مقابلة أونلاين 💻", ON, 3)),
    B(2.2, lst("مقابلة أونلاين 💻", ON, 4), "buzz"),
    close("المواقف تصير…", "بس السيرة لازم تكون جاهزة"),
    E("3 أسئلة قبل ما تقدّم على أي وظيفة", 34),
])

# ---------- Ep35: Friday checklist before applying ----------
CK = ["قريت الإعلان كامل؟", "كلمات الإعلان موجودة في سيرتك؟", "سيرتك " + iso("PDF") + " وتنقرأ آليًا؟"]
EP35 = ep(35, 44, [
    H(hook("قبل ما تضغط «تقديم»", "3 أسئلة", "الثالث يوفّر عليك رفض")),
    B(2.2, lst("قبل التقديم ✅", CK, 1)),
    B(2.2, lst("قبل التقديم ✅", CK, 2)),
    B(2.2, lst("قبل التقديم ✅", CK, 3), "ding"),
    close("3 «إيه»؟", "قدّم وأنت مرتاح"),
    E("أسبوع جديد + كود جديد", 35),
])

VIDEOS = [EP22, EP23, EP24, EP25, EP26, EP27, EP28, EP29, EP30, EP31, EP32, EP33, EP34, EP35]
for v in VIDEOS:
    tot = sum(b["dur"] for b in v["beats"])
    assert 13 <= tot <= 17, (v["name"], tot)
