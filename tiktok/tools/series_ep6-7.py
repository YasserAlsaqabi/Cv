from gen import end_card

def st(inner, style=""):
    return f'<div class="stage" style="{style}">{inner}</div>'

def wish(n, txt, sub, pct):
    return st(f'''
      <div class="chip pop">الأمنية {n}</div>
      <div class="h1 pop" style="margin-top:30px;font-size:{100 if len(txt) < 18 else 84}px">{txt}</div>
      <div class="h3 gold pop" style="margin-top:20px">{sub}</div>
      <div class="bar" style="margin-top:90px"><i style="width:{pct}%"></i></div>''')

EP6 = {"name": "seera-hr-15", "badge": "يوميات دوّار وظيفة · الحلقة 6", "beats": [
    {"dur": 2.4, "sfx": [(0.05, "whoosh"), (0.4, "ding")], "html": st('''
        <div class="h2 pop">الجني طلع وقال:</div>
        <div class="h1 gold pop" style="margin-top:20px">«عندك 4 أمنيات»</div>
        <div class="h2 pop" style="margin-top:30px">والدوّار وظيفة قال…</div>''')},
    {"dur": 2.2, "sfx": [(0.05, "pop")], "html": wish(1, "يردّون على إيميلي", "ولو بـ«نعتذر»", 25)},
    {"dur": 2.2, "sfx": [(0.05, "pop")], "html": wish(2, "مقابلة بدون «عرّفنا عن نفسك»", "مرة وحدة بس", 50)},
    {"dur": 2.2, "sfx": [(0.05, "pop")], "html": wish(3, "الراتب مكتوب في الإعلان", "من البداية", 75)},
    {"dur": 2.6, "sfx": [(0.05, "pop")], "html": wish(4, "سيرة تعدّي فرز ATS", "وتوصل لعين بشر", 100)},
    {"dur": 3.0, "sfx": [(0.05, "ding")], "html": st('''
        <div class="h2 pop">الجني: الثلاث الأولى صعبة…</div>
        <div class="h1 gold pop" style="margin-top:30px">بس الرابعة بيدك</div>''')},
    {"dur": 3.2, "sfx": [(0.05, "ding")], "html": end_card("كذبات بيضاء نقولها كلنا في المقابلة", 6)},
]}

def fib(said, meant):
    return st(f'''
      <div class="h3 dim" style="margin-bottom:24px">كذبات بيضاء في المقابلة</div>
      <div class="card"><div class="lab" style="color:#8a7f95">نقول:</div><div class="txt">«{said}»</div></div>
      <div class="h2 gold" style="margin:30px 0">↓</div>
      <div class="card gold pop"><div class="lab">الحقيقة:</div><div class="txt">{meant}</div></div>''')

EP7 = {"name": "seera-hr-16", "badge": "يوميات دوّار وظيفة · الحلقة 7", "beats": [
    {"dur": 2.4, "sfx": [(0.05, "whoosh")], "html": st('''
        <div class="h1 pop">كذبات بيضاء</div>
        <div class="h1 gold pop">نقولها كلنا</div>
        <div class="h2 pop" style="margin-top:30px">في المقابلة</div>''')},
    {"dur": 2.6, "sfx": [(0.05, "pop")], "html": fib("أحب ضغط العمل", "أتحمّله… مو أحبه")},
    {"dur": 2.6, "sfx": [(0.05, "pop")], "html": fib("عيبي إني أدقق زيادة", "ما عندي جواب جاهز")},
    {"dur": 2.6, "sfx": [(0.05, "pop")], "html": fib("الراتب مو مهم", "الراتب أهم شي")},
    {"dur": 2.6, "sfx": [(0.05, "pop")], "html": fib("كنت قريب", "طالع من البيت الحين")},
    {"dur": 3.0, "sfx": [(0.05, "ding")], "html": st('''
        <div class="h2 pop">المقابلة تمشي…</div>
        <div class="h1 gold pop" style="margin-top:20px">بس سيرتك لا تكذب فيها</div>
        <div class="h3 dim pop" style="margin-top:20px">الصياغة الصح تكفي</div>''')},
    {"dur": 3.2, "sfx": [(0.05, "ding")], "html": end_card("حلقات جديدة كل يوم", 7)},
]}

VIDEOS = [EP6, EP7]
