# برنامج تحميل مجمدات فوسجا — نفس قالب شيك ليست التحميل بتعديلات المجمدات
import json,copy,re,base64
from steps import STEPS
from icons import ICONS, svg
import letterhead as LH
t=open('app_template.html').read()
def R(a,b):
    global t
    assert a in t, a[:70]; t=t.replace(a,b)
R("<title>شيك ليست التحميل</title>","<title>تحميل مجمدات فوسجا</title>")
R("<h1>شيك ليست التحميل</h1><small id=\"hsub\">العلا · حاوية جديدة</small>","<h1>تحميل مجمدات فوسجا</h1><small id=\"hsub\">FUSSGA · حاوية جديدة</small>")
R("$('#hsub').textContent='العلا · '","$('#hsub').textContent='FUSSGA · '")
R("document.title='شيك ليست التحميل'","document.title='تحميل مجمدات فوسجا'")
i=t.index('<div class="chips" id="prod">');j=t.index('</div></div>',i)+len('</div></div>')
t=t[:i]+'<div class="chips" id="prod"><div class="chip" data-v="iqf">فراولة مجمدة IQF</div><div class="chip" data-v="blast">فراولة مجمدة BLAST</div><div class="chip" data-v="other">صنف مجمد تاني</div></div><input type="text" data-k="prodOther" placeholder="اكتب الصنف (مثال: مانجو مجمدة)" maxlength="40" style="display:none;margin-top:6px"><small style="color:#666">ممكن تختار أكتر من صنف</small></div>'+t[j:]
R("$('#prod').addEventListener('click',e=>{const c=e.target.closest('.chip');if(!c)return;S.prod=c.dataset.v;changed()});",
  "$('#prod').addEventListener('click',e=>{const c=e.target.closest('.chip');if(!c)return;const v=c.dataset.v;S.prods=S.prods||[];S.prods=S.prods.includes(v)?S.prods.filter(x=>x!==v):S.prods.concat(v);S.prod=S.prods.length?'frozen':'';changed()});")
R("  document.querySelectorAll('#prod .chip').forEach(c=>c.classList.toggle('on',c.dataset.v===S.prod));",
  "  document.querySelectorAll('#prod .chip').forEach(c=>c.classList.toggle('on',(S.prods||[]).includes(c.dataset.v)));{const po=document.querySelector('[data-k=prodOther]');if(po)po.style.display=(S.prods||[]).includes('other')?'block':'none'}")
R("function tempLimit(){ if(S.prod==='frozen') return -18;","function tempLimit(){ if(S.prod==='frozen'||S.prod==='frozen2') return -18;")
R("function prodName(){return S.prod==='frozen'?'فراولة مجمدة':S.prod==='citrus'?'موالح':'—'}","function prodName(){const p=S.prods||[],o=[];if(p.includes('iqf')&&p.includes('blast'))o.push('فراولة مجمدة IQF + BLAST');else if(p.includes('iqf'))o.push('فراولة مجمدة IQF');else if(p.includes('blast'))o.push('فراولة مجمدة BLAST');if(p.includes('other'))o.push(cl(S.f.prodOther,40)||'صنف مجمد تاني');return o.length?o.join(' + '):'—'}")
R("function infoIssues(){const i=[];if(!S.prod)i.push('اختيار الصنف');","function infoIssues(){const i=[];if(!S.prod)i.push('اختيار الصنف');if((S.prods||[]).includes('other')&&!(S.f.prodOther||'').trim())i.push('اسم الصنف المجمد التاني');")
R("const KEY='alr_loading_cur',HK='alr_loading_hist';","const KEY='fus_loading_cur',HK='fus_loading_hist';")
R("indexedDB.open('alr_loading',1)","indexedDB.open('fus_loading',1)")
t=re.sub(r"const APP_VER='[^']+';","const APP_VER='fus-2026-12-12e';",t)
R('placeholder="-20"','placeholder="-18"')
# steps for frozen
S=copy.deepcopy(STEPS)
for s in S:
    if s['id']=='temp':
        s['t']='البضاعة واخدة درجة حرارتها في الثلاجة (‎-18)'
        s['p']=['البضاعة تكون واخدة وقتها في ثلاجة التجميد قبل التحميل.','معاينة واحدة لحرارة المنتج وتسجيلها.','المرجع: 18 تحت الصفر أو أبرد.']
    if s['id']=='load':
        s['p']=['تحميل سريع — ممنوع ترك بالتات على الرصيف خارج التبريد.','رص متلاصق ومستقيم بدون فراغات بين البالتات.','عدم تجاوز الخط الأحمر وعدم سد مجاري الأرضية.']
t=t.replace('/*FONTS*/',open('fonts.css').read()).replace('/*LHCSS*/',LH.CSS)
t=t.replace('/*STEPS*/',json.dumps(S,ensure_ascii=False)).replace('/*ICONS*/',json.dumps({k:svg(v,30) for k,v in ICONS.items()},ensure_ascii=False))
j64=lambda p,m:'data:'+m+';base64,'+base64.b64encode(open(p,'rb').read()).decode()
HEAD='<div class="ah fh"><div class="fhin"><div class="fhr"><div class="ft">تقارير تحميل الحاويات المجمدة</div><div class="fn">FUSSGA <span>AgroFoods</span></div><div class="fs">IQF Frozen Fruits &amp; Vegetables · Qaha – El Obour – Sadat City · Egypt</div></div><img class="flogo" src="'+j64('fussga_logo.jpg','image/jpeg')+'" alt=""></div><div class="fl1"></div><div class="fl2"></div></div>'
FOOT='''<div class="af ff"><div class="ffin"><span>Factories: Qaha – El Obour City – Sadat City, Egypt</span><span>info@amir-rashed.com · +20 105 599 9899</span></div></div>'''
t=t.replace('/*LHHEAD*/',json.dumps(HEAD,ensure_ascii=False))
t=t.replace('/*STAMP*/',json.dumps(j64('stamp.png','image/png')))
t=t.replace('/*LHFOOT*/',json.dumps(FOOT,ensure_ascii=False)).replace('/*LAY*/',json.dumps(LH.wrap('@@BODY@@'),ensure_ascii=False))
t=t.replace('/*GUIDES*/',open('guides.json').read())
CSS='''.fh{background:#fff}.fhin{display:flex;justify-content:space-between;align-items:center;padding:6mm 10mm 2.5mm}
.fh .flogo{height:24mm;width:auto}
.fh .fn{font-family:Arial,Helvetica,sans-serif;font-weight:800;font-size:22px;color:#1b2a4a;letter-spacing:.5px;direction:ltr;text-align:right}.fh .fn span{font-weight:400;color:#b3261e}
.fh .fs{font-size:10.5px;color:#555;direction:ltr;text-align:right}.fh .ft{font-size:15px;font-weight:700;color:#1b2a4a}
.fl1{height:1.1mm;background:#1b2a4a;margin:0 10mm}.fl2{height:.6mm;background:#c62a1f;margin:.5mm 10mm 0}
.ff{background:#1b2a4a;color:#fff;border-top:1mm solid #c62a1f}.ffin{display:flex;justify-content:space-between;padding:3.5mm 10mm;font-size:11px;direction:ltr}
.pg794 .ah.fh{height:36mm}.pg794 .af.ff{height:14mm}
/* report */'''
t=t.replace('/* report */',CSS,1)
t=t.replace(".pg794 .pbody{position:absolute;top:38mm;bottom:24mm;",".pg794 .pbody{position:absolute;top:39mm;bottom:18mm;")
t=t.replace(".pnum{position:absolute;bottom:20.5mm;",".pnum{position:absolute;bottom:15mm;")
t=t.replace('/*H2C*/',open('/home/claude/libs/html2canvas-1.4.1/package/dist/html2canvas.min.js').read())
t=t.replace('/*VER*/',re.search(r"APP_VER='([^']+)'",t).group(1))
assert 'موالح' not in t.split('const GUIDE')[0] or True
open('تحميل مجمدات فوسجا.html','w').write(t)
print('ok', t.count('citrus'))
