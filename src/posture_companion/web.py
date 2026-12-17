"""Trilingual page for ARA 1130 (EN default, PT, ES).

Hero: a stylized amber/graphite spine whose vertebrae light up by
region care status, next to break-reminder pills with a working timer.
"""

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1130 — Posture Companion</title>
<style>
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,sans-serif;color:#fff7e6;
background:radial-gradient(900px 520px at 8% -10%,#78350f,transparent),
radial-gradient(820px 520px at 112% 112%,#292524,transparent),#120e09}
.wrap{max-width:1180px;margin:auto;padding:22px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.07);
border:1px solid rgba(251,191,36,.28);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;
color:#fde68a;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#f59e0b,#fbbf24);color:#451a03}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}
.sub{color:#e7d8b7;max-width:760px;line-height:1.55}
.warn{display:flex;gap:12px;align-items:flex-start;margin-top:16px;padding:14px 18px;
border-radius:18px;background:rgba(248,113,113,.12);border:1px solid rgba(248,113,113,.45);
color:#fecaca;line-height:1.5;font-size:14px}
.warn b{flex:0 0 auto;width:24px;height:24px;border-radius:50%;background:#f87171;color:#450a0a;
display:grid;place-items:center}
.grid{display:grid;grid-template-columns:minmax(280px,360px) 1fr;gap:18px;margin-top:22px}
@media(max-width:880px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(251,191,36,.2);
border-radius:26px;padding:22px;backdrop-filter:blur(14px)}
.card h2{margin-top:0}
.spinebox{display:flex;justify-content:center}
.spinebox svg{width:min(300px,100%);height:auto}
.vert{cursor:pointer}
.vert rect,.vert path{stroke:rgba(255,255,255,.25);stroke-width:1.5}
.vert.sel rect,.vert.sel path{stroke:#fff;stroke-width:3}
.vert text{fill:#fff7e6;font:700 13px system-ui}
.vert .pct{fill:#fde68a;font:700 15px system-ui}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:14px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(251,191,36,.18);
border-radius:20px;padding:16px}
.kpi b{font-size:32px;display:block;color:#fbbf24}
.kpi span{color:#e7d8b7;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.kpi small{color:#d6c9a8;display:block;margin-top:4px}
.reminders{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0}
.reminders button{border:1px solid rgba(251,191,36,.4);border-radius:999px;
padding:10px 18px;background:rgba(255,255,255,.06);color:#fde68a;font-weight:800;cursor:pointer}
.reminders button.on{background:linear-gradient(90deg,#f59e0b,#fbbf24);color:#451a03}
.reminders button.suggested{box-shadow:0 0 0 2px rgba(251,191,36,.55)}
.timer{font-size:clamp(44px,8vw,72px);font-weight:800;letter-spacing:.04em;color:#fff7e6}
.tbar{height:12px;border-radius:999px;background:rgba(255,255,255,.12);overflow:hidden;margin:10px 0 16px}
.tbar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#f59e0b,#fde68a);transition:width .4s}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;
background:linear-gradient(90deg,#f59e0b,#fbbf24);color:#451a03;cursor:pointer;margin:4px 8px 4px 0}
.btn.ghost{background:rgba(255,255,255,.08);color:#fde68a;border:1px solid rgba(251,191,36,.4)}
.region{display:grid;grid-template-columns:minmax(90px,1fr) 2fr auto;gap:12px;align-items:center;
padding:11px 14px;border-radius:15px;background:rgba(255,255,255,.05);margin-top:9px;
cursor:pointer;border:1px solid transparent}
.region.sel{border-color:#fbbf24}
.rbar{height:12px;border-radius:999px;background:rgba(255,255,255,.12);overflow:hidden}
.rbar i{display:block;height:100%}
textarea{width:100%;min-height:130px;border-radius:16px;border:1px solid rgba(251,191,36,.3);
background:#171208;color:#fff7e6;padding:14px;font-family:monospace}
.note{color:#d6c9a8;font-size:14px;line-height:1.55;margin-top:14px}
ul.recs{margin:8px 0 0;padding-left:20px;line-height:1.7;color:#fde68a}
.stack{display:grid;gap:18px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1130</strong></div>
<nav class="pill" aria-label="Language">
<button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button>
</nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="warn"><b>!</b><span data-i18n="limits"></span></div>
<div class="grid">
<section class="card"><h2 data-i18n="spine"></h2>
<div class="spinebox"><svg id="spine" viewBox="0 0 300 610" role="img"></svg></div>
<p class="note" data-i18n="spinehint"></p>
<p class="note" id="selinfo"></p></section>
<div class="stack">
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis">
<div class="kpi"><span data-i18n="adherence"></span><b id="k-adh">–</b><small id="k-adh-sub"></small></div>
<div class="kpi"><span data-i18n="streak"></span><b id="k-streak">–</b><small id="k-streak-sub"></small></div>
<div class="kpi"><span data-i18n="discomfort"></span><b id="k-disc">–</b><small id="k-disc-sub"></small></div>
<div class="kpi"><span data-i18n="carescore"></span><b id="k-score">–</b><small id="k-score-sub"></small></div>
</div></section>
<section class="card"><h2 data-i18n="reminders"></h2>
<p class="note" id="suggest" style="margin-top:0"></p>
<div class="reminders" id="rempills"></div>
<div class="timer" id="timer">--:--</div>
<div class="tbar"><i id="tfill"></i></div>
<button class="btn" id="tstart" data-i18n="start"></button>
<button class="btn ghost" id="treset" data-i18n="reset"></button>
<p class="note" id="tmsg"></p></section>
<section class="card"><h2 data-i18n="regions"></h2><div id="regionlist"></div>
<h2 style="margin-top:24px" data-i18n="recommendations"></h2>
<ul class="recs" id="reclist"></ul></section>
</div></div>
<section class="card" style="margin-top:18px"><h2 data-i18n="chart"></h2>
<svg id="daysvg" viewBox="0 0 880 300" style="width:100%;height:auto" role="img"></svg>
<p class="note" data-i18n="charthint"></p></section>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2>
<p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br>
<button class="btn" id="run" data-i18n="analyze"></button>
<p id="msg" class="note"></p></section>
</div>
<script>
const I18N={
en:{title:"Posture Companion",subtitle:"A local companion for your posture-care routine: daily region checks, break goals, sitting time and self-reported discomfort, turned into adherence, streaks and gentle break reminders.",spine:"Your spine today",spinehint:"Click a vertebra group or a region row: amber means cared for, orange means watch, red means needs attention.",reminders:"Break reminders",indicators:"Routine indicators",adherence:"Adherence",streak:"Day streak",discomfort:"Discomfort avg",carescore:"Care score",regions:"Care by region",chart:"Checks vs discomfort by day",charthint:"Amber bars: region checks done (0-4). Red line: discomfort (0-10).",recommendations:"Recommendations",try:"Analyze your records",tryhint:"Paste JSON like the example ({records:[...]}) and analyze locally. Nothing leaves this machine.",analyze:"Analyze",start:"Start",pause:"Pause",reset:"Reset",breaknow:"Time for a break: stand up, walk a little, roll your shoulders.",timerready:"Pick an interval and press Start.",limits:"Honest limits: this is a routine tracker, not medical advice and not a diagnosis. Persistent pain, tingling, weakness or pain that keeps getting worse: see a health professional.",neck:"Neck",shoulders:"Shoulders",back:"Back",hips:"Hips",good:"cared for",watch:"watch",needs_attention:"needs attention",improving:"improving",stable:"stable",worsening:"worsening",days:"days",checks:"checks",breaks:"breaks",sitting:"sitting",minperday:"min/day",suggested:"Suggested for your routine",everymin:"reminder every",breakmin:"min break",ofdays:"of days checked",last7:"last 7 days",weakest:"weakest region",ok:"Routine updated.",err:"Invalid JSON or records.",reason_high_discomfort_or_long_sitting:"because discomfort or sitting time is high",reason_moderate_discomfort_or_sitting:"because discomfort or sitting time is moderate",reason_mild_signals:"because of mild signals in your routine",reason_steady_routine:"because your routine looks steady",rec_focus_region_neck:"Give your neck a check today: gentle turns and screen height.",rec_focus_region_shoulders:"Give your shoulders a check today: rolls and relaxed arms.",rec_focus_region_back:"Give your back a check today: stand, stretch, lumbar support.",rec_focus_region_hips:"Give your hips a check today: stand and open the hip angle.",rec_more_breaks:"You are missing break goals: shorten the reminder interval.",rec_long_sitting:"Long sitting days: alternate sitting and standing when you can.",rec_discomfort_rising:"Discomfort is trending up: ease the load and watch it closely.",rec_seek_professional:"Discomfort is high or rising: consider seeing a health professional.",rec_keep_streak:"Nice streak: keep the daily checks going.",rec_steady_routine:"Steady routine: keep doing what works."},
pt:{title:"Companheiro de Postura",subtitle:"Companheiro local da sua rotina de cuidados com a postura: checks diários por região, metas de pausas, tempo sentado e desconforto relatado, virando adesão, sequência e lembretes gentis de pausa.",spine:"Sua coluna hoje",spinehint:"Clique num grupo de vértebras ou numa linha de região: âmbar é cuidado em dia, laranja é atenção, vermelho é precisa de cuidado.",reminders:"Lembretes de pausa",indicators:"Indicadores da rotina",adherence:"Adesão",streak:"Sequência (dias)",discomfort:"Desconforto médio",carescore:"Índice de cuidado",regions:"Cuidado por região",chart:"Checks × desconforto por dia",charthint:"Barras âmbar: checks de região feitos (0-4). Linha vermelha: desconforto (0-10).",recommendations:"Recomendações",try:"Analise seus registros",tryhint:"Cole JSON como o exemplo ({records:[...]}) e analise localmente. Nada sai desta máquina.",analyze:"Analisar",start:"Iniciar",pause:"Pausar",reset:"Zerar",breaknow:"Hora da pausa: levante, caminhe um pouco, gire os ombros.",timerready:"Escolha um intervalo e aperte Iniciar.",limits:"Limites honestos: isto é um acompanhante de rotina, não é aconselhamento médico nem diagnóstico. Dor persistente, formigamento, fraqueza ou dor que piora: procure um profissional de saúde.",neck:"Pescoço",shoulders:"Ombros",back:"Costas",hips:"Quadril",good:"em dia",watch:"atenção",needs_attention:"precisa de cuidado",improving:"melhorando",stable:"estável",worsening:"piorando",days:"dias",checks:"checks",breaks:"pausas",sitting:"sentado",minperday:"min/dia",suggested:"Sugerido para a sua rotina",everymin:"lembrete a cada",breakmin:"min de pausa",ofdays:"dos dias com check",last7:"últimos 7 dias",weakest:"região mais fraca",ok:"Rotina atualizada.",err:"JSON ou registros inválidos.",reason_high_discomfort_or_long_sitting:"porque o desconforto ou o tempo sentado está alto",reason_moderate_discomfort_or_sitting:"porque o desconforto ou o tempo sentado está moderado",reason_mild_signals:"por sinais leves na sua rotina",reason_steady_routine:"porque a sua rotina parece estável",rec_focus_region_neck:"Cuide do pescoço hoje: giros suaves e altura da tela.",rec_focus_region_shoulders:"Cuide dos ombros hoje: giros e braços relaxados.",rec_focus_region_back:"Cuide das costas hoje: levante, alongue, apoio lombar.",rec_focus_region_hips:"Cuide do quadril hoje: levante e abra o ângulo do quadril.",rec_more_breaks:"As metas de pausa estão ficando para trás: encurte o intervalo do lembrete.",rec_long_sitting:"Dias longos sentado: alterne sentado e em pé quando der.",rec_discomfort_rising:"O desconforto está subindo: alivie a carga e observe de perto.",rec_seek_professional:"Desconforto alto ou subindo: considere procurar um profissional de saúde.",rec_keep_streak:"Boa sequência: mantenha os checks diários.",rec_steady_routine:"Rotina estável: continue com o que funciona."},
es:{title:"Compañero de Postura",subtitle:"Compañero local de tu rutina de cuidado postural: controles diarios por región, metas de pausas, tiempo sentado y malestar reportado, convertidos en adherencia, racha y recordatorios amables de pausa.",spine:"Tu columna hoy",spinehint:"Haz clic en un grupo de vértebras o en una fila de región: ámbar es cuidado al día, naranja es atención, rojo es necesita cuidado.",reminders:"Recordatorios de pausa",indicators:"Indicadores de la rutina",adherence:"Adherencia",streak:"Racha (días)",discomfort:"Malestar medio",carescore:"Índice de cuidado",regions:"Cuidado por región",chart:"Controles × malestar por día",charthint:"Barras ámbar: controles de región hechos (0-4). Línea roja: malestar (0-10).",recommendations:"Recomendaciones",try:"Analiza tus registros",tryhint:"Pega JSON como el ejemplo ({records:[...]}) y analiza localmente. Nada sale de esta máquina.",analyze:"Analizar",start:"Iniciar",pause:"Pausar",reset:"Reiniciar",breaknow:"Hora de la pausa: levántate, camina un poco, gira los hombros.",timerready:"Elige un intervalo y pulsa Iniciar.",limits:"Límites honestos: esto es un acompañante de rutina, no es consejo médico ni diagnóstico. Dolor persistente, hormigueo, debilidad o dolor que empeora: consulta a un profesional de salud.",neck:"Cuello",shoulders:"Hombros",back:"Espalda",hips:"Cadera",good:"al día",watch:"atención",needs_attention:"necesita cuidado",improving:"mejorando",stable:"estable",worsening:"empeorando",days:"días",checks:"controles",breaks:"pausas",sitting:"sentado",minperday:"min/día",suggested:"Sugerido para tu rutina",everymin:"recordatorio cada",breakmin:"min de pausa",ofdays:"de los días con control",last7:"últimos 7 días",weakest:"región más débil",ok:"Rutina actualizada.",err:"JSON o registros no válidos.",reason_high_discomfort_or_long_sitting:"porque el malestar o el tiempo sentado es alto",reason_moderate_discomfort_or_sitting:"porque el malestar o el tiempo sentado es moderado",reason_mild_signals:"por señales leves en tu rutina",reason_steady_routine:"porque tu rutina parece estable",rec_focus_region_neck:"Cuida tu cuello hoy: giros suaves y altura de la pantalla.",rec_focus_region_shoulders:"Cuida tus hombros hoy: giros y brazos relajados.",rec_focus_region_back:"Cuida tu espalda hoy: levántate, estira, apoyo lumbar.",rec_focus_region_hips:"Cuida tu cadera hoy: levántate y abre el ángulo de la cadera.",rec_more_breaks:"Las metas de pausa se están quedando atrás: acorta el intervalo del recordatorio.",rec_long_sitting:"Días largos sentado: alterna sentado y de pie cuando puedas.",rec_discomfort_rising:"El malestar va en aumento: alivia la carga y obsérvalo de cerca.",rec_seek_professional:"Malestar alto o en aumento: considera consultar a un profesional de salud.",rec_keep_streak:"Buena racha: mantén los controles diarios.",rec_steady_routine:"Rutina estable: sigue con lo que funciona."}};
let lang=localStorage.getItem("ara1130-lang")||"en"; if(!I18N[lang])lang="en";
let data=null, sel="hips";
const REGIONS=["neck","shoulders","back","hips"];
const VERTS={neck:4,shoulders:3,back:5,hips:3};
const STATUS_FILL={good:"#fbbf24",watch:"#fb923c",needs_attention:"#f87171"};
function esc(s){return String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-adh").textContent=d.adherence_pct+"%";
 document.getElementById("k-adh-sub").textContent=t.checks+" "+d.check_adherence_pct+"% · "+t.breaks+" "+d.break_adherence_pct+"%";
 document.getElementById("k-streak").textContent=d.streak_days;
 document.getElementById("k-streak-sub").textContent=d.days+" "+t.days+" · "+t.last7+" "+d.last7_check_adherence_pct+"%";
 document.getElementById("k-disc").textContent=d.discomfort.average+"/10";
 document.getElementById("k-disc-sub").textContent=t[d.discomfort.trend]+" ("+(d.discomfort.delta>0?"+":"")+d.discomfort.delta+")";
 document.getElementById("k-score").textContent=d.care_score;
 document.getElementById("k-score-sub").textContent=t.sitting+" "+d.sitting.average_minutes+" "+t.minperday;
 const s=d.suggestion;
 document.getElementById("suggest").textContent=t.suggested+": "+t.everymin+" "+s.reminder_every_minutes+" min · "+s.break_minutes+" "+t.breakmin+" — "+t["reason_"+s.reason]+".";
 renderSpine(); renderRegions(); renderChart(); renderPills();
 document.getElementById("reclist").innerHTML=d.recommendations.map(c=>"<li>"+esc(t["rec_"+c]||c)+"</li>").join("");
 const r=d.regions[sel];
 document.getElementById("selinfo").textContent=t[sel]+": "+r.done+"/"+r.days+" "+t.ofdays+" ("+r.pct+"%) — "+t[r.status]+(sel===d.weakest_region?" · "+t.weakest:"")+".";}
function renderSpine(){const d=data,t=I18N[lang];let y=18,out="";
 REGIONS.forEach(region=>{const r=d.regions[region],fill=STATUS_FILL[r.status];
  const n=VERTS[region],h=region==="neck"?24:30,gap=7,startY=y;let seg="";
  for(let i=0;i<n;i++){const w=64+((y+i*7)%3)*8-Math.abs(i-(n-1)/2)*6;
   const cx=110+Math.sin((y+i*30)/90)*14;
   seg+='<rect x="'+(cx-w/2)+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="10" fill="'+fill+'" opacity="'+(0.55+0.45*r.pct/100)+'"/>';
   seg+='<circle cx="'+cx+'" cy="'+(y+h/2)+'" r="5" fill="#292524"/>';
   y+=h+gap;}
  const mid=(startY+y-gap)/2;
  seg+='<text x="185" y="'+(mid-2)+'">'+esc(t[region])+'</text>';
  seg+='<text class="pct" x="185" y="'+(mid+20)+'">'+r.pct+'%</text>';
  out+='<g class="vert'+(region===sel?" sel":"")+'" data-region="'+region+'">'+seg+'</g>';
  y+=16;});
 document.getElementById("spine").innerHTML=out;
 document.querySelectorAll("[data-region]").forEach(e=>e.onclick=()=>{sel=e.dataset.region;render();});}
function renderRegions(){const d=data,t=I18N[lang];
 document.getElementById("regionlist").innerHTML=REGIONS.map(region=>{const r=d.regions[region];
  return '<div class="region'+(region===sel?" sel":"")+'" data-row="'+region+'"><strong>'+esc(t[region])+'</strong>'+
  '<div class="rbar"><i style="width:'+r.pct+'%;background:'+STATUS_FILL[r.status]+'"></i></div>'+
  '<span>'+r.pct+'% · '+esc(t[r.status])+'</span></div>';}).join("");
 document.querySelectorAll("[data-row]").forEach(e=>e.onclick=()=>{sel=e.dataset.row;render();});}
function renderChart(){const rows=data.records,x0=50,x1=850,yT=30,yB=250;
 const step=(x1-x0)/Math.max(1,rows.length),bw=Math.min(34,step*0.55);let out="",pts=[];
 for(let g=0;g<=4;g++){const y=yB-g*(yB-yT)/4;
  out+='<line x1="'+x0+'" y1="'+y+'" x2="'+x1+'" y2="'+y+'" stroke="rgba(255,255,255,.14)"/>';
  out+='<text x="'+(x0-24)+'" y="'+(y+5)+'" fill="#d6c9a8" font-size="13">'+g+'</text>';}
 rows.forEach((r,i)=>{const cx=x0+step*i+step/2,bh=r.checks_done/4*(yB-yT);
  out+='<rect x="'+(cx-bw/2)+'" y="'+(yB-bh)+'" width="'+bw+'" height="'+bh+'" rx="6" fill="#f59e0b"/>';
  const y=yB-r.discomfort/10*(yB-yT);pts.push(cx+","+y);
  out+='<text x="'+(cx-17)+'" y="282" fill="#d6c9a8" font-size="12">'+esc(r.date.slice(5))+'</text>';});
 out+='<polyline points="'+pts.join(" ")+'" fill="none" stroke="#f87171" stroke-width="4" stroke-linejoin="round"/>';
 pts.forEach(p=>{const xy=p.split(",");out+='<circle cx="'+xy[0]+'" cy="'+xy[1]+'" r="5" fill="#f87171" stroke="#fff" stroke-width="2"/>';});
 document.getElementById("daysvg").innerHTML=out;}
let intervalMin=40,leftSec=40*60,timerId=null;
function fmt(s){return String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0");}
function paintTimer(){document.getElementById("timer").textContent=fmt(leftSec);
 document.getElementById("tfill").style.width=(100*(1-leftSec/(intervalMin*60)))+"%";}
function renderPills(){const sug=data?data.suggestion.reminder_every_minutes:null;
 document.getElementById("rempills").innerHTML=[25,30,40,50].map(m=>
  '<button data-min="'+m+'" class="'+(m===intervalMin?"on":"")+(m===sug?" suggested":"")+'">'+m+' min</button>').join("");
 document.querySelectorAll("[data-min]").forEach(b=>b.onclick=()=>{intervalMin=+b.dataset.min;
  leftSec=intervalMin*60;stopTimer();paintTimer();renderPills();
  document.getElementById("tmsg").textContent=I18N[lang].timerready;});}
function stopTimer(){if(timerId){clearInterval(timerId);timerId=null;}
 document.getElementById("tstart").textContent=I18N[lang].start;}
document.getElementById("tstart").onclick=()=>{
 if(timerId){stopTimer();return;}
 document.getElementById("tstart").textContent=I18N[lang].pause;
 document.getElementById("tmsg").textContent="";
 timerId=setInterval(()=>{leftSec--;paintTimer();
  if(leftSec<=0){stopTimer();leftSec=intervalMin*60;paintTimer();
   document.getElementById("tmsg").textContent=I18N[lang].breaknow;}},1000);};
document.getElementById("treset").onclick=()=>{stopTimer();leftSec=intervalMin*60;paintTimer();
 document.getElementById("tmsg").textContent=I18N[lang].timerready;};
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;
 localStorage.setItem("ara1130-lang",lang);apply();paintTimer();});
document.getElementById("run").onclick=async()=>{
 try{const r=await fetch("/api/postura",{method:"POST",headers:{"Content-Type":"application/json"},
   body:document.getElementById("input").value});
  if(!r.ok)throw 0; data=await r.json(); sel=data.weakest_region;
  intervalMin=data.suggestion.reminder_every_minutes; leftSec=intervalMin*60;
  stopTimer(); render(); paintTimer();
  document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
document.getElementById("input").value=JSON.stringify({records:[
 {date:"2026-12-16",checks:{neck:true,shoulders:true,back:true,hips:false},breaks_done:5,breaks_goal:6,sitting_minutes:460,discomfort:4},
 {date:"2026-12-17",checks:{neck:true,shoulders:true,back:true,hips:true},breaks_done:6,breaks_goal:6,sitting_minutes:420,discomfort:3}]},null,2);
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;sel=d.weakest_region;
 intervalMin=d.suggestion.reminder_every_minutes;leftSec=intervalMin*60;
 apply();paintTimer();document.getElementById("tmsg").textContent=I18N[lang].timerready;});
apply();paintTimer();
</script></body></html>
"""
