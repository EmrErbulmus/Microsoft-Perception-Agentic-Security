from pathlib import Path
from html import escape
import cairosvg

ROOT = Path(__file__).resolve().parent
AS = ROOT/'assets'; AS.mkdir(exist_ok=True)
FONT='DejaVu Sans'

def text(x,y,s,size=26,color='#EAF3FF',weight='400',anchor=None,opacity=1):
    a=f' text-anchor="{anchor}"' if anchor else ''
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{color}" opacity="{opacity}"{a}>{escape(s)}</text>'

def rect(x,y,w,h,fill,rx=22,stroke=None,sw=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="{sw}"' if stroke else '') + '/>'

def line(x1,y1,x2,y2,color='#8399BB',width=3,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"{d}/>'

def circle(x,y,r,fill,stroke=None):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"' +(f' stroke="{stroke}" stroke-width="2"' if stroke else '')+'/>'

def base(width,height,title,desc):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{escape(desc)}">
<title>{escape(title)}</title><desc>{escape(desc)}</desc>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#071327"/><stop offset=".58" stop-color="#0D1C34"/><stop offset="1" stop-color="#132441"/></linearGradient>
<linearGradient id="panel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#182A48"/><stop offset="1" stop-color="#101E36"/></linearGradient>
<linearGradient id="light" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ED6277"/><stop offset=".52" stop-color="#4DA8FF"/><stop offset="1" stop-color="#50D6A0"/></linearGradient>
<marker id="arrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0 0 L9 4.5 L0 9 Z" fill="#8EABCA"/></marker>
<marker id="blueArrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0 0 L9 4.5 L0 9 Z" fill="#67B7FC"/></marker>
</defs>
{rect(0,0,width,height,'url(#bg)',0)}
<rect x="0" y="0" width="{width}" height="7" fill="url(#light)"/>
'''

def finish(content,filename,w,h):
    svg=content+'</svg>'
    (AS/(filename+'.svg')).write_text(svg,encoding='utf-8')
    cairosvg.svg2png(bytestring=svg.encode('utf-8'),write_to=str(AS/(filename+'.png')),output_width=w,output_height=h)

# HERO: compact visual, not a crowded technical chart.
w,h=1600,790
s=base(w,h,'Microsoft Perception — Agentic SOC','Red, Blue and Green Team agents share context through governed playbooks and feedback.')
s+=text(85,90,'MICROSOFT PERCEPTION',24,'#79A7D8','700')
s+=text(85,164,'Agentic SOC',76,'#F0F6FF','700')
s+=text(85,217,'Saldırıyı gör  •  Tehdidi anla  •  Riski azalt',27,'#B3C7DD')
s+=rect(82,270,1436,350,'#0C1930',30,'#314765',2)
cols=[(119,'#F27683','01','RED TEAM','Saldırı yolları ve maruziyet','Recon Agent'),(609,'#67B7FC','02','BLUE TEAM','Tespit ve araştırma','Triage  •  Threat Intelligence'),(1098,'#68DBAE','03','GREEN TEAM','Önceliklendirme ve koruma','Posture  •  Identity Risk')]
for x,c,n,label,subtitle,names in cols:
 s+=rect(x,310,432,264,'url(#panel)',24,c,2)
 s+=circle(x+48,355,22,c)
 s+=text(x+48,363,n,21,'#09172B','700','middle')
 s+=text(x+88,367,label,27,c,'700')
 s+=text(x+29,422,subtitle,24,'#F1F7FF','700')
 s+=line(x+29,449,x+393,449,'#354C6B',2)
 s+=text(x+29,493,'Örnek ajanlar',19,'#91A8C5')
 s+=text(x+29,527,names,19,'#D5E4F4')
for x in [566,1056]:
 s+=circle(x,441,23,'#1B3553','#7B9ABB')
 s+=line(x-11,441,x+9,441,'#C6DEEE',3)
 s+=f'<path d="M{x+2} 433 L{x+12} 441 L{x+2} 449" fill="none" stroke="#C6DEEE" stroke-width="3" stroke-linecap="round"/>'
s+=rect(235,652,1130,78,'#182C49',21,'#4B6586',1.5)
s+=text(800,685,'ORTAK BAĞLAM  +  PLAYBOOK / SESSION  +  İNSAN GÖZETİMİ',23,'#DFEFFF','700','middle')
s+=text(800,712,'Bulgular sonraki güvenlik kararlarına aktarılır; yüksek etkili eylemler kontrol edilir.',17,'#A6BFDA','400','middle')
s+=text(1494,765,'Kavramsal mimari  •  Ölçekli görsel 1600 × 790',15,'#6E89AD',anchor='end')
finish(s,'perception-hero',w,h)

# TOPOLOGY: actual documented protect-against-threat order, with controls and feedback.
w,h=1600,1000
s=base(w,h,'Red Blue Green Agent Topology','Threat Intelligence (blue) to Recon (red) to Posture Prioritization (green) to Detection Authoring (blue), under human oversight.')
s+=text(72,83,'AJAN ÇALIŞMA TOPOLOJİSİ',44,'#F2F7FF','700')
s+=text(73,124,'Örnek iş akışı: Protect against a threat playbook',24,'#ABBDD6')
s+=rect(70,168,1460,93,'#18314F',23,'#56739A',1.5)
s+=text(104,205,'GİRDİLER',18,'#98BADE','700')
s+=text(103,235,'Tehdit istihbaratı / kampanya raporu  •  Yetkili Azure ve Entra bağlamı  •  Güvenlik telemetrisi',23,'#E8F3FF')
s+=line(800,262,800,303,'#7B99B8',3)
s+=circle(800,283,7,'#7BAFD6')
# playbook lane header
s+=rect(70,302,1460,67,'#203756',18,'#4B678A',1)
s+=text(105,345,'PLAYBOOK ORCHESTRATION',22,'#DCEBFB','700')
s+=text(1496,345,'Session: iş akışı, kanıt, çıktı ve onay geçmişi',19,'#AEC5DC',anchor='end')
steps=[
 (74,'#67B7FC','BLUE TEAM','Threat Intelligence Agent','Tehdit davranışları, IOC, TTP','ve ilgili istihbarat çıkarılır'),
 (449,'#F27683','RED TEAM','Recon Agent','Azure / Entra saldırı yolları','ve kritik erişim zinciri incelenir'),
 (824,'#68DBAE','GREEN TEAM','Posture Prioritization','Maruziyet, istismar olasılığı','ve varlık kritikliğine göre sıralar'),
 (1199,'#67B7FC','BLUE TEAM','Detection Authoring','KQL tabanlı tespit önerileri','ve kapsam boşlukları üretir')]
for i,(x,c,team,agent,l1,l2) in enumerate(steps):
 s+=rect(x,403,327,254,'url(#panel)',23,c,2)
 s+=rect(x+19,421,131,35,c,16)
 s+=text(x+84,445,team,17,'#0A1829','700','middle')
 s+=circle(x+287,439,18,'#28435F',c)
 s+=text(x+287,445,str(i+1),18,'#FFFFFF','700','middle')
 s+=text(x+20,509,agent,20 if len(agent)>20 else 22,'#F0F6FF','700')
 s+=line(x+20,528,x+302,528,'#345070',2)
 s+=text(x+20,574,l1,17,'#BFCEE1')
 s+=text(x+20,604,l2,17,'#BFCEE1')
for x in (408,783,1158):
 s+=f'<path d="M{x} 528 H{x+32}" stroke="#91AFC9" stroke-width="3" fill="none" marker-end="url(#arrow)"/>'
s+=rect(70,694,1460,94,'#172C48',19,'#4D6D8C',1.5)
s+=text(101,733,'HUMAN-IN-THE-LOOP  /  YETKİ VE ONAY KONTROLÜ',22,'#F4DE9A','700')
s+=text(102,765,'Agent identity + Defender unified RBAC  •  Review / Approve / Reject / Redirect  •  Değişiklik yönetimi',20,'#D8E6F3')
for x in (239,614,988,1363):
 s+=line(x,657,x,693,'#9EB6CD',2,'4,7')
s+=rect(70,820,1460,97,'#102B39',20,'#428A80',1.5)
s+=text(104,859,'ÇIKTI  +  GERİ BESLEME',21,'#84EAC4','700')
s+=text(104,891,'Tespit önerisi  •  Risk azaltma planı  •  İlgili ekiplerin uygulaması  •  Yeniden değerlendirme',21,'#E2F7F1')
s+=f'<path d="M1530 865 C1563 865 1563 348 1535 339" stroke="#5BBFAE" stroke-width="3" stroke-dasharray="10 8" fill="none"/>'
s+=text(1496,964,'Not: Düzeltme ve kural etkinleştirme otomatik olarak gerçekleşmez; yetki ve ürüne bağlıdır.',16,'#98B0C9',anchor='end')
finish(s,'red-blue-green-topology',w,h)
print('Created',[(p.name,p.stat().st_size) for p in AS.iterdir()])
