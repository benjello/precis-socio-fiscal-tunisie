#!/usr/bin/env python3
"""Trois maquettes de « vue pour la juriste », sur un dispositif réel : les pensions civiles et militaires.

    uv run python scripts/maquettes_juriste.py [--sortie DOSSIER]

Données : `precis/fr/references.json` (titres, dates, liens pist.tn), `correspondance-instruments.csv`
(fondateur, modificatifs, application, statut), titres des textes qui visent la loi n° 85-12. Les
RELATIONS sont déduites du titre ou du tableau et marquées comme telles : la juriste les confirme.
Chaque maquette est un HTML autonome ; l'impression (PDF) déplie tout et montre trois états du droit.
Sortie par défaut : precis/fr/_dev/juriste/ (index.html, m1-frise.html, m2-genealogie.html, m3-tableau.html).
"""
from __future__ import annotations

import csv
import glob
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
FR = RACINE / "precis" / "fr"
EXCLUS = {"decret85-1236-rnta"}   # vise la loi 85-12 sans la modifier (organisation de la régie des tabacs)


def charger_refs() -> dict:
    refs = {}
    for g in glob.glob(str(FR / "**" / "references.json"), recursive=True):
        for x in json.load(open(g, encoding="utf-8"))["items"]:
            refs[x["id"]] = x
    return refs


def date_iso(x: dict) -> str:
    p = x["issued"]["date-parts"][0]
    return f"{p[0]:04d}-{p[1]:02d}-{p[2]:02d}"


def nature_numero(titre: str) -> tuple[str, str]:
    m = re.match(r"(Loi organique|Loi|Décret-loi|Décret|Arrêté)\s+n°\s*([\d\-]+)", titre)
    return (m.group(1), m.group(2)) if m else ("Texte", "")


def objet(titre: str) -> str:
    t = re.sub(r"^.*?du \d+(?:er)? \w+ \d{4},?\s*", "", titre)
    return t[:1].upper() + t[1:] if t else titre


def construire() -> dict:
    refs = charger_refs()
    ligne = next(l for l in csv.DictReader((FR / "correspondance-instruments.csv").open(encoding="utf-8"))
                 if l["instrument"] == "Pensions civiles et militaires")
    fond = [k for k in ligne["fondateur"].split(";") if k]
    modif59 = [k for k in ligne["modificatifs"].split(";") if k and k != "loi85-12"]
    appli = [k for k in ligne["application"].split(";") if k]
    # textes qui visent la loi n° 85-12 dans leur titre et la modifient
    modif85 = sorted([x["id"] for x in refs.values() if x.get("type") == "legislation"
                      and "85-12" in x.get("title", "") and x["id"] not in EXCLUS and x["id"] != "loi85-12"
                      and re.search(r"modif|amend|compl", x["title"], re.I)], key=lambda k: date_iso(refs[k]))
    textes = []

    def ajouter(k, role, relation, cible, source_rel, statut_note=""):
        x = refs[k]
        nat, num = nature_numero(x["title"])
        textes.append({"id": k, "nature": nat, "numero": num, "date": date_iso(x), "titre": x["title"],
                       "objet": objet(x["title"]), "url": x.get("URL", ""), "role": role, "relation": relation,
                       "cible": cible, "source_relation": source_rel, "note": statut_note,
                       "a_confirmer": bool(relation) and source_rel.startswith("titre")})

    ajouter("loi59-18", "fondateur (ancien)", "", "", "tableau de correspondance",
            "Abrogée par la loi n° 85-12, sauf certaines dispositions (art. 76), d'après le tableau de correspondance.")
    for k in modif59:
        rel = "complète" if "complét" in refs[k]["title"] else "modifie"
        ajouter(k, "modificatif", rel, "loi59-18", "titre du texte")
    ajouter("loi85-12", "fondateur (en vigueur)", "remplace", "loi59-18", "tableau de correspondance (art. 76)",
            "Remplace la loi de 1959, sauf certaines dispositions.")
    for k in appli:
        ajouter(k, "application", "applique", "loi85-12", "tableau de correspondance (colonne application)")
    for k in modif85:
        rel = "complète" if re.search(r"compl", refs[k]["title"], re.I) and not re.search(r"modif", refs[k]["title"], re.I) else "modifie"
        ajouter(k, "modificatif", rel, "loi85-12", "titre du texte")
    textes.sort(key=lambda t: t["date"])
    chap = ligne["chapitres"].split("|")
    return {"dispositif": "Pensions civiles et militaires", "institution": ligne["institution"], "textes": textes,
            "chapitre": {"titre": chap[0], "lien": "../../" + chap[1] if len(chap) > 1 else ""},
            "statut_tableau": re.sub(r"\[@[^\]]*\]", "", ligne["statut"]).strip()}


CSS = """
:root{--fg:#1d2327;--bg:#fff;--mut:#5b6670;--line:#cfd6dc;--card:#f5f7f9;--acc:#0b5cad;--f:#7a3db8;--m:#0b7a5b;--a:#b25e00;--ab:#9a9a9a;--call:#d4262e}
@media (prefers-color-scheme:dark){:root{--fg:#e6e9ec;--bg:#14181c;--mut:#9aa5ae;--line:#2c343b;--card:#1b2127;--acc:#6db3f2;--f:#c79bf2;--m:#5fcf92;--a:#f0a64a;--ab:#6a737a;--call:#ff6b73}}
*{box-sizing:border-box}body{margin:0;font:16px/1.5 system-ui,sans-serif;color:var(--fg);background:var(--bg)}
main{max-width:1100px;margin:0 auto;padding:1rem}h1{font-size:1.35rem;margin:.2rem 0}h2{font-size:1.05rem;margin:1.2rem 0 .3rem}
.banner{border:2px dashed var(--call);border-radius:8px;padding:.5rem .8rem;margin:.6rem 0;background:var(--card)}
.sub{color:var(--mut);margin:0}.chip,button,select,input{font:inherit}
button.chip,label.chip{border:1px solid var(--line);background:var(--card);color:var(--fg);border-radius:999px;padding:.2rem .75rem;cursor:pointer;display:inline-block}
button.chip[aria-pressed=true],label.chip.on{background:var(--acc);color:#fff;border-color:var(--acc)}
.row{display:flex;flex-wrap:wrap;gap:.5rem;align-items:center;margin:.4rem 0}
.n{display:inline-flex;align-items:center;justify-content:center;width:1.35rem;height:1.35rem;border-radius:50%;background:var(--call);color:#fff;font-size:.8rem;font-weight:700;margin-right:.3rem}
body.sans-reperes .n,body.sans-reperes .legende{display:none}
.legende{border:1px solid var(--call);border-radius:8px;padding:.5rem .8rem;margin:.6rem 0}.legende li{margin:.15rem 0;list-style:none}
.zone{outline:2px dashed var(--call);outline-offset:3px;border-radius:6px;padding:.3rem}body.sans-reperes .zone{outline:none;padding:0}
.rf{color:var(--f)}.rm{color:var(--m)}.ra{color:var(--a)}.src{font-size:.82rem;color:var(--mut)}
details{border:1px solid var(--line);border-radius:8px;margin:.35rem 0;background:var(--card)}summary{cursor:pointer;padding:.45rem .7rem}
.corps{padding:.1rem .9rem .7rem;border-top:1px solid var(--line)}
.abroge{text-decoration:line-through;color:var(--ab)}.futur{opacity:.35}
.badge{border:1px solid var(--line);border-radius:999px;padding:0 .5rem;font-size:.78rem;color:var(--mut)}
.badge.conf{border-style:dashed;color:var(--a);border-color:var(--a)}
.questions li{margin:.3rem 0}.notes{border:1px solid var(--line);min-height:5rem;border-radius:6px;margin:.4rem 0}
.snap{display:none}
@media print{body{background:#fff;color:#000;font-size:11pt}main{max-width:none;padding:0}.noprint{display:none!important}
 details{break-inside:avoid}details>*{display:block}.snap{display:block;break-inside:avoid}.zone{outline:1.5px dashed #d4262e}
 a{color:#000;text-decoration:none}a[href^=http]::after{content:" ("attr(href)")";font-size:8pt;color:#444}}
"""

COMMUN_JS = """
const D=__DATA__;const T=D.textes;const $=s=>document.querySelector(s);const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const fdate=d=>{const [y,m,j]=d.split('-');return (+j)+' '+['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'][+m-1]+' '+y};
const byId=Object.fromEntries(T.map(t=>[t.id,t]));
function statut(t,date){ // état du droit au jour `date` ; la date retenue est celle du texte, non celle de l'entrée en vigueur
 if(t.date>date) return ['futur','pas encore adopté'];
 const rempl=T.find(u=>u.relation==='remplace'&&u.cible===t.id&&u.date<=date);
 if(rempl) return ['abroge','abrogé en grande partie par la loi n° '+rempl.numero+' ('+rempl.date.slice(0,4)+')'];
 return ['ok','en vigueur'];}
const roleCl=t=>t.role.startsWith('fondateur')?'rf':t.role==='modificatif'?'rm':'ra';
const lien=t=>t.url?`<a href="${t.url}" target="_blank" rel="noopener">pist.tn</a>`:'<span class="src">lien à trouver</span>';
function legende(items){return `<div class="legende noprint-no"><b>Ce qui est interactif sur cette maquette</b><ul>${items.map((x,i)=>`<li><span class="n">${i+1}</span>${x}</li>`).join('')}</ul></div>`}
function bascule(){const b=$('#reperes');b.onclick=()=>{document.body.classList.toggle('sans-reperes');b.setAttribute('aria-pressed',String(!document.body.classList.contains('sans-reperes')))}}
const DATES_SNAP=['1984-12-31','2000-01-01','2026-01-01'];
"""

ENTETE = """<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre}</title><style>{css}</style><body><main>
<h1>{titre}</h1><p class="sub">{sous}</p>
<div class="banner"><b>Maquette pour relecture, non publiée.</b> Dispositif d'essai : <b>{dispositif}</b> ({institution}).
Textes, dates et liens <code>pist.tn</code> : tirés des références du précis. Les <b>relations</b> entre textes (modifie, complète, remplace, applique)
sont déduites du titre ou du tableau de correspondance et signalées : à confirmer ou corriger. La date retenue est celle du texte,
non celle de son entrée en vigueur.</div>
<div class="row noprint"><button class="chip" id="reperes" aria-pressed="true">Repères d'interaction</button><span class="src">Les cercles rouges numérotés marquent ce sur quoi l'on peut cliquer ; sur le PDF, tout est déplié.</span></div>
"""
PIED = """<h2>Ce que nous voudrions savoir de vous</h2><ol class="questions">
<li>Cette vue répond-elle à la question que vous vous posez devant un dispositif ? Quelle autre question voudriez-vous lui poser ?</li>
<li>Les relations marquées « à confirmer » sont-elles justes ? Lesquelles manquent (abrogations partielles, articles visés, renvois) ?</li>
<li>Faut-il l'entrée en vigueur en plus de la date du texte (publication, application différée) ?</li>
<li>Quel est, pour vous, le bon dispositif de départ : celui-ci ou un autre régime de protection sociale ?</li>
<li>Que faut-il retirer pour que la vue reste lisible ?</li></ol><h2>Vos remarques</h2><div class="notes"></div>
<p class="src">Maquette engendrée par scripts/maquettes_juriste.py ; données du précis, lecture à la date du 29 novembre 2026.</p></main>"""


def page(titre, sous, corps_html, js, data):
    h = ENTETE.format(titre=titre, sous=sous, css=CSS, dispositif=data["dispositif"], institution=data["institution"])
    dj = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return h + corps_html + PIED + "<script>" + COMMUN_JS.replace("__DATA__", dj) + js + "</script></body></html>"


# ---------------------------------------------------------------- M1 : la frise
M1_CORPS = """
<div id="leg"></div>
<h2>État du droit au <span id="dlab"></span></h2>
<div class="row zone"><span class="n">1</span><label>Date : <input type="range" id="curseur" min="1955" max="2026" step="1" value="2026" style="width:26rem"> <b id="an">2026</b></label>
 <span class="src">les textes postérieurs se grisent, un texte remplacé se barre</span></div>
<div class="row zone"><span class="n">2</span> Rôles :
 <button class="chip" data-r="fondateur" aria-pressed="true">Fondateurs</button>
 <button class="chip" data-r="modificatif" aria-pressed="true">Modificatifs</button>
 <button class="chip" data-r="application" aria-pressed="true">Textes d'application</button></div>
<div class="zone"><span class="n">3</span><span class="src">Cliquer un repère de la frise ou une ligne de la liste : le détail s'ouvre</span><div id="frise"></div></div>
<h2>Les textes, dans l'ordre du temps</h2><div id="liste"></div>
<div class="snap"><h2>Trois états du droit, côte à côte (ce que fait le curseur)</h2><div id="snaps"></div></div>
"""
M1_JS = """
$('#leg').innerHTML=legende(['<b>Curseur de date</b> : déplacer pour lire l\\'état du droit à une autre date (textes futurs grisés, textes remplacés barrés)','<b>Boutons de rôle</b> : masquer ou montrer fondateurs, modificatifs, textes d\\'application','<b>Repères de la frise et lignes de la liste</b> : cliquer pour déplier le détail (titre complet, relation et sa source, lien pist.tn, chapitre du précis)']);
bascule();let actifs=new Set(['fondateur','modificatif','application']);
const rk=t=>t.role.startsWith('fondateur')?'fondateur':t.role;
function friseSVG(date,w=1000,h=150,idsel){const a0=1955,a1=2026,x=y=>40+(w-80)*(y-a0)/(a1-a0);let s=`<svg viewBox="0 0 ${w} ${h}" width="100%" role="img" aria-label="frise des textes">`;
 for(let y=1960;y<=2020;y+=10)s+=`<line x1="${x(y)}" x2="${x(y)}" y1="92" y2="100" stroke="#888"/><text x="${x(y)}" y="116" font-size="11" text-anchor="middle" fill="currentColor">${y}</text>`;
 s+=`<line x1="40" x2="${w-40}" y1="92" y2="92" stroke="#888" stroke-width="2"/>`;
 T.filter(t=>actifs.has(rk(t))).forEach((t,i)=>{const [cl]=statut(t,date);const yy=+t.date.slice(0,4)+(+t.date.slice(5,7)-1)/12;const col=t.role.startsWith('fondateur')?'var(--f)':t.role==='modificatif'?'var(--m)':'var(--a)';
  const dy=(i%3)*14,op=cl==='futur'?.25:1;const big=t.role.startsWith('fondateur')?9:6;
  s+=`<g data-id="${t.id}" style="cursor:pointer" opacity="${op}"><line x1="${x(yy)}" x2="${x(yy)}" y1="92" y2="${66-dy}" stroke="${col}"/><circle cx="${x(yy)}" cy="92" r="${big}" fill="${col}" ${cl==='abroge'?'stroke="#000" stroke-dasharray="2"':''}/><text x="${x(yy)}" y="${60-dy}" font-size="11" text-anchor="middle" fill="currentColor">${t.numero}</text></g>`});
 const d=+date.slice(0,4)+(+date.slice(5,7)-1)/12;s+=`<line x1="${x(d)}" x2="${x(d)}" y1="14" y2="124" stroke="var(--call)" stroke-width="2" stroke-dasharray="4"/></svg>`;return s}
function ligne(t,date,ouvert){const [cl,lab]=statut(t,date);const conf=t.a_confirmer;
 return `<details id="d-${t.id}" ${ouvert?'open':''} class="${cl==='futur'?'futur':''}"><summary><b class="${roleCl(t)} ${cl==='abroge'?'abroge':''}">${esc(t.nature)} n° ${esc(t.numero)}</b> du ${fdate(t.date)} <span class="badge">${esc(t.role)}</span> <span class="badge">${lab}</span>${t.relation?` <span class="badge ${conf?'conf':''}">${esc(t.relation)} ${t.cible?'la '+esc(byId[t.cible]?.nature.toLowerCase()||'')+' n° '+esc(byId[t.cible]?.numero||''):''}</span>`:''}</summary>
 <div class="corps"><p>${esc(t.titre)}</p><p class="src">Relation : ${esc(t.relation||'—')} · source : ${esc(t.source_relation)}${conf?' · <b>à confirmer</b>':''}</p>${t.note?`<p class="src">${esc(t.note)}</p>`:''}<p>${lien(t)} · <a href="${D.chapitre.lien}">${esc(D.chapitre.titre)}</a></p></div></details>`}
function rendre(){const date=$('#curseur').value+'-12-31';$('#an').textContent=$('#curseur').value;$('#dlab').textContent=fdate(date.slice(0,4)+'-12-31').replace(/^31 décembre/,'31 décembre');
 $('#frise').innerHTML=friseSVG(date);$('#frise').querySelectorAll('g[data-id]').forEach(g=>g.onclick=()=>{const d=$('#d-'+g.dataset.id);d.open=true;d.scrollIntoView({behavior:'smooth',block:'center'})});
 $('#liste').innerHTML=T.filter(t=>actifs.has(rk(t))).map(t=>ligne(t,date,false)).join('')}
document.querySelectorAll('button[data-r]').forEach(b=>b.onclick=()=>{const r=b.dataset.r;actifs.has(r)?actifs.delete(r):actifs.add(r);b.setAttribute('aria-pressed',String(actifs.has(r)));rendre()});
$('#curseur').oninput=rendre;rendre();
$('#snaps').innerHTML=DATES_SNAP.map(d=>`<h3>État du droit au ${fdate(d)}</h3>${friseSVG(d,1000,150)}<ul>${T.map(t=>{const [cl,lab]=statut(t,d);return `<li class="${cl==='futur'?'futur':cl==='abroge'?'abroge':''}">${t.nature} n° ${t.numero} (${t.date.slice(0,4)}) — ${lab}</li>`}).join('')}</ul>`).join('');
window.addEventListener('beforeprint',()=>document.querySelectorAll('#liste details').forEach(d=>d.open=true));
"""

# ---------------------------------------------------------------- M2 : la généalogie
M2_CORPS = """<div id="leg"></div>
<div class="row zone"><span class="n">1</span> <button class="chip" id="seul" aria-pressed="false">Masquer les textes abrogés</button>
 <span class="n">2</span><button class="chip" id="conf" aria-pressed="false">Montrer seulement les relations à confirmer</button></div>
<div class="zone"><span class="n">3</span><span class="src">Cliquer une carte : ses relations se mettent en évidence, les autres s'estompent ; recliquer pour annuler</span>
<div id="gen" style="position:relative"></div></div>
<h2>Relations, une par une</h2><div id="rels"></div>
<div class="snap"><h2>Lecture à plat (version imprimée)</h2><div id="plat"></div></div>
"""
M2_JS = """
$('#leg').innerHTML=legende(['<b>Masquer les textes abrogés</b> : ne garder que le droit en vigueur','<b>Relations à confirmer</b> : isoler ce que la juriste doit vérifier (traits pointillés)','<b>Cartes</b> : cliquer pour suivre les liens d\\'un texte (modifie, complète, remplace, applique) ; chaque lien dit sa source']);
bascule();let sel=null,seul=false,conf=false;
const gen=t=>t.date<'1985-01-01'?0:t.role==='application'?3:t.role.startsWith('fondateur')?1:t.role==='modificatif'&&t.cible==='loi85-12'?2:0;
function rendre(){const vis=T.filter(t=>!(seul&&statut(t,'2026-01-01')[0]==='abroge'));const cols=[[],[],[]];
 vis.forEach(t=>{const g=t.id==='loi85-12'||t.role==='application'?1:(t.id==='loi59-18'||t.cible==='loi59-18')?0:2;cols[g].push(t)});cols[1].sort((a,b)=>(a.id==='loi85-12'?-1:b.id==='loi85-12'?1:0));
 const noms=['Régime de 1959 et ses modifications','Texte fondateur actuel et textes d\\'application','Modificatifs de la loi de 1985'];
 $('#gen').innerHTML=`<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:5rem">${cols.map((c,i)=>`<div><div class="src"><b>${noms[i]}</b></div>${c.map(t=>`<div class="card" data-id="${t.id}" style="border:1px solid var(--line);background:var(--card);border-left:5px solid var(--${t.role.startsWith('fondateur')?'f':t.role==='modificatif'?'m':'a'});border-radius:6px;padding:.4rem .5rem;margin:.4rem 0;cursor:pointer"><b class="${statut(t,'2026-01-01')[0]==='abroge'?'abroge':''}">${esc(t.nature)} n° ${esc(t.numero)}</b><br><span class="src">${fdate(t.date)}</span></div>`).join('')}</div>`).join('')}</div><svg id="fl" style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none"></svg>`;
 const box=$('#gen').getBoundingClientRect();const svg=$('#fl');let s='<defs><marker id="p" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0L8,4L0,8z" fill="currentColor"/></marker></defs>';
 const entr={},vu={};vis.filter(t=>t.cible&&byId[t.cible]).forEach(t=>{entr[t.cible]=(entr[t.cible]||0)+1});
 vis.filter(t=>t.cible&&byId[t.cible]).forEach(t=>{const a=$(`.card[data-id="${t.id}"]`),b=$(`.card[data-id="${t.cible}"]`);if(!a||!b)return;
  const A=a.getBoundingClientRect(),B=b.getBoundingClientRect();const same=Math.abs(A.left-B.left)<5;const up=A.left<B.left;
  const k=T.indexOf(t)%5*6;let x1,y1,x2,y2;
  if(same){x1=x2=A.left-box.left+14+k;const bas=A.top>B.top;y1=(bas?A.top:A.bottom)-box.top;y2=(bas?B.bottom:B.top)-box.top;}
  else{const n=entr[t.cible],i=vu[t.cible]=(vu[t.cible]??-1)+1;x1=(up?A.right:A.left)-box.left;y1=A.top+A.height/2-box.top;x2=(up?B.left:B.right)-box.left;y2=B.top-box.top+10+(n>1?i*(B.height-20)/(n-1):(B.height-20)/2);}
  const isConf=t.a_confirmer;const on=!sel||sel===t.id||sel===t.cible;
  if(conf&&!isConf)return;
  s+=`<path d="${same?`M${x1},${y1} L${x2},${y2}`:`M${x1},${y1} C${(x1+x2)/2},${y1} ${(x1+x2)/2},${y2} ${x2},${y2}`}" fill="none" stroke="currentColor" stroke-width="1.6" ${isConf?'stroke-dasharray="5 4"':''} opacity="${on?.85:.1}" marker-end="url(#p)"/><text x="${same?x1+6:(x1+x2)/2}" y="${(y1+y2)/2}" font-size="11" text-anchor="${same?'start':'middle'}" fill="currentColor" paint-order="stroke" stroke="var(--bg)" stroke-width="3" opacity="${on?1:.1}">${esc(t.relation)}</text>`});
 svg.innerHTML=s;document.querySelectorAll('.card').forEach(c=>{c.style.opacity=!sel||c.dataset.id===sel||T.some(t=>(t.id===sel&&t.cible===c.dataset.id)||(t.cible===sel&&t.id===c.dataset.id))?1:.3;c.onclick=()=>{sel=sel===c.dataset.id?null:c.dataset.id;rendre()}});
 $('#rels').innerHTML=T.filter(t=>t.cible&&!(conf&&!t.a_confirmer)).map(t=>{const c=byId[t.cible];return `<details><summary><b>${esc(t.nature)} n° ${esc(t.numero)}</b> <span class="badge">${esc(t.relation)}</span> ${esc(c.nature.toLowerCase())} n° ${esc(c.numero)} <span class="badge ${t.a_confirmer?'conf':''}">${esc(t.source_relation)}${t.a_confirmer?' · à confirmer':''}</span></summary><div class="corps"><p>${esc(t.titre)}</p><p>${lien(t)} · ${fdate(t.date)}</p></div></details>`}).join('')}
$('#seul').onclick=e=>{seul=!seul;e.target.setAttribute('aria-pressed',String(seul));rendre()};$('#conf').onclick=e=>{conf=!conf;e.target.setAttribute('aria-pressed',String(conf));rendre()};
rendre();window.addEventListener('resize',rendre);
$('#plat').innerHTML='<ul>'+T.map(t=>`<li>${fdate(t.date)} — <b>${esc(t.nature)} n° ${esc(t.numero)}</b> ${t.relation?`<i>${esc(t.relation)}</i> ${esc(byId[t.cible]?.nature.toLowerCase())} n° ${esc(byId[t.cible]?.numero)}`:''} <span class="src">(source : ${esc(t.source_relation)})</span></li>`).join('')+'</ul>';
window.addEventListener('beforeprint',()=>{document.querySelectorAll('#rels details').forEach(d=>d.open=true);rendre()});
"""

# ---------------------------------------------------------------- M3 : le tableau enrichi
M3_CORPS = """<div id="leg"></div>
<div class="row zone"><span class="n">1</span><label>Recherche : <input type="search" id="q" placeholder="loi, décret, 1997, péréquation…"></label>
 <span class="n">2</span><label>État du droit au : <input type="date" id="dt" value="2026-01-01" min="1955-01-01" max="2026-12-31"></label>
 <span class="n">3</span><select id="rl"><option value="">Tous les rôles</option><option>fondateur (ancien)</option><option>fondateur (en vigueur)</option><option>modificatif</option><option>application</option></select></div>
<div class="zone"><span class="n">4</span><span class="src">Cliquer un en-tête de colonne pour trier ; cliquer une ligne pour la déplier</span>
<table id="tb" style="border-collapse:collapse;width:100%;font-size:.92rem"><thead><tr id="th"></tr></thead><tbody></tbody></table></div>
<div class="snap"><h2>Colonne « état du droit » à trois dates</h2><div id="snaps"></div></div>
"""
M3_JS = """
$('#leg').innerHTML=legende(['<b>Recherche</b> : filtre les lignes à mesure que l\\'on tape','<b>Date « état du droit au »</b> : change la colonne « Statut à la date » (futur grisé, remplacé barré)','<b>Filtre de rôle</b> : fondateurs, modificatifs, application','<b>En-têtes et lignes</b> : trier par colonne ; déplier une ligne pour le titre complet, la relation, sa source et les liens']);
bascule();const cols=[['date','Date'],['texte','Texte'],['role','Rôle'],['relation','Relation'],['statut','Statut à la date'],['lien','Lien']];let tri=['date',1];
$('#th').innerHTML=cols.map(([k,l])=>`<th data-k="${k}" style="text-align:left;border-bottom:2px solid var(--line);padding:.35rem;cursor:pointer;white-space:nowrap">${l} <span class="src">⇅</span></th>`).join('');
const val=(t,k,d)=>k==='date'?t.date:k==='texte'?t.nature+' '+t.numero:k==='role'?t.role:k==='relation'?(t.relation||''):k==='statut'?statut(t,d)[1]:t.url;
function rendre(){const q=$('#q').value.toLowerCase(),d=$('#dt').value||'2026-01-01',r=$('#rl').value;let L=T.filter(t=>(!r||t.role===r)&&(!q||JSON.stringify(t).toLowerCase().includes(q)));
 L.sort((a,b)=>(val(a,tri[0],d)>val(b,tri[0],d)?1:-1)*tri[1]);
 $('#tb tbody').innerHTML=L.map(t=>{const [cl,lab]=statut(t,d);const conf=t.a_confirmer;return `<tr class="lg" style="border-bottom:1px solid var(--line);cursor:pointer;${cl==='futur'?'opacity:.35':''}"><td style="padding:.3rem;white-space:nowrap">${fdate(t.date)}</td><td class="${roleCl(t)} ${cl==='abroge'?'abroge':''}"><b>${esc(t.nature)} n° ${esc(t.numero)}</b></td><td>${esc(t.role)}</td><td>${esc(t.relation||'—')}${t.cible?' '+esc(byId[t.cible]?.numero||''):''} ${conf?'<span class="badge conf">à confirmer</span>':''}</td><td>${lab}</td><td>${lien(t)}</td></tr>
  <tr class="dt"><td></td><td colspan="5" style="padding:.2rem .3rem .6rem"><div class="corps" style="border:0">${esc(t.titre)}<br><span class="src">Relation : ${esc(t.relation||'—')} · source : ${esc(t.source_relation)}</span>${t.note?`<br><span class="src">${esc(t.note)}</span>`:''}<br><a href="${D.chapitre.lien}">${esc(D.chapitre.titre)}</a></div></td></tr>`}).join('');
 document.querySelectorAll('tr.dt').forEach(x=>x.style.display='none');document.querySelectorAll('tr.lg').forEach(tr=>tr.onclick=()=>{const n=tr.nextElementSibling;n.style.display=n.style.display==='none'?'':'none'})}
document.querySelectorAll('#th th').forEach(h=>h.onclick=()=>{tri=[h.dataset.k,tri[0]===h.dataset.k?-tri[1]:1];rendre()});
['q','dt','rl'].forEach(i=>$('#'+i).oninput=rendre);rendre();
$('#snaps').innerHTML=DATES_SNAP.map(d=>`<h3>État du droit au ${fdate(d)}</h3><ul>${T.map(t=>{const [cl,lab]=statut(t,d);return `<li class="${cl==='futur'?'futur':cl==='abroge'?'abroge':''}">${t.nature} n° ${t.numero} (${t.date.slice(0,4)}) — ${lab}</li>`}).join('')}</ul>`).join('');
window.addEventListener('beforeprint',()=>document.querySelectorAll('tr.dt').forEach(x=>x.style.display=''));
"""

INDEX = """<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Trois maquettes de vue pour la juriste</title><style>{css}</style><body><main>
<h1>Une vue pour la juriste : trois maquettes</h1>
<p class="sub">Sur un dispositif réel : <b>{dispositif}</b>, {n} textes de 1959 à 2019.</p>
<div class="banner"><b>Maquettes pour relecture.</b> Elles répondent à une même question : <i>quel texte s'applique à ce dispositif, à telle date, d'où vient-il, qu'a-t-il modifié ?</i> Elles diffèrent par la manière de la poser. Les repères rouges numérotés marquent ce qui est interactif ; la version PDF déplie tout.</div>
<h2>1. La frise</h2><p>Une ligne du temps, un curseur de date : on voit le droit changer. <a href="m1-frise.html">Ouvrir</a> · <a href="m1-frise.pdf">PDF</a></p>
<h2>2. La généalogie</h2><p>Qui modifie, complète, remplace quoi : les textes en cartes reliées par des flèches nommées. <a href="m2-genealogie.html">Ouvrir</a> · <a href="m2-genealogie.pdf">PDF</a></p>
<h2>3. Le tableau enrichi</h2><p>Le tableau de correspondance existant, devenu triable, filtrable, avec un statut à la date choisie. <a href="m3-tableau.html">Ouvrir</a> · <a href="m3-tableau.pdf">PDF</a></p>
<h2>Pour choisir</h2><table style="border-collapse:collapse"><tr><th></th><th>Frise</th><th>Généalogie</th><th>Tableau</th></tr>
<tr><td>Voir l'ordre dans le temps</td><td>++</td><td>+</td><td>+ (tri par date)</td></tr><tr><td>Voir qui modifie quoi</td><td>+</td><td>++</td><td>+ (colonne relation)</td></tr>
<tr><td>État du droit à une date</td><td>++ (curseur)</td><td>— (non interactif)</td><td>+ (date + colonne)</td></tr><tr><td>Parcourir beaucoup de dispositifs</td><td>—</td><td>—</td><td>++</td></tr>
<tr><td>Proche de ce qui existe</td><td>—</td><td>—</td><td>++</td></tr></table>
<p class="src">Maquette engendrée par scripts/maquettes_juriste.py.</p></main></body></html>"""


def main() -> int:
    sortie = FR / "_dev" / "juriste"
    if "--sortie" in sys.argv:
        sortie = Path(sys.argv[sys.argv.index("--sortie") + 1])
    sortie.mkdir(parents=True, exist_ok=True)
    data = construire()
    (sortie / "m1-frise.html").write_text(page("Maquette 1 : la frise", "L'arc des textes dans le temps, avec un curseur « état du droit au… ».", M1_CORPS, M1_JS, data), encoding="utf-8")
    (sortie / "m2-genealogie.html").write_text(page("Maquette 2 : la généalogie", "Qui modifie, complète, remplace ou applique quoi.", M2_CORPS, M2_JS, data), encoding="utf-8")
    (sortie / "m3-tableau.html").write_text(page("Maquette 3 : le tableau enrichi", "Le tableau de correspondance, devenu triable, filtrable, daté.", M3_CORPS, M3_JS, data), encoding="utf-8")
    (sortie / "index.html").write_text(INDEX.format(css=CSS, dispositif=data["dispositif"], n=len(data["textes"])), encoding="utf-8")
    (sortie / "textes.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(data['textes'])} textes → {sortie}")
    for t in data["textes"]:
        print(f"  {t['date']} {t['nature']} n° {t['numero']:8s} {t['role']:24s} {t['relation']:9s} → {t['cible']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
