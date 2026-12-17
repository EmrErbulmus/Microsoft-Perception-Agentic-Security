# Microsoft Perception: Agentic SOC Mimarisi ve Sürekli Siber Savunma

**Red, Blue ve Green Team ajanlarının ortak güvenlik bağlamında nasıl çalıştığına dair teknik bir inceleme**

![Microsoft Perception Agentic SOC — Red, Blue ve Green Team](assets/perception-hero.png)

*Şekil 1 — Microsoft Perception'ın üç ajan kategorisini, ortak bağlamı ve insan gözetimini özetleyen kavramsal mimari. [Yüksek çözünürlüklü SVG](assets/perception-hero.svg).*

**Yazar:** Emre Erbulmuş · Siber Güvenlik Alan Uzmanı  
**Kapsam:** Agentic AI · Microsoft Defender · Threat Intelligence · Attack Path Analysis · Detection Engineering · Exposure Management · Human-in-the-Loop  
**Kaynak kontrol tarihi:** 17 Aralık 2026

> Güvenlik operasyonlarında kritik değişim, bir alarmı daha hızlı özetlemekten çok, alarmın işaret ettiği saldırı yolunu görmek, tehdidi kurumun gerçek maruziyetiyle ilişkilendirmek ve sonucu doğrulanabilir bir iyileştirme sürecine dönüştürmektir. Microsoft Perception, bu döngüyü uzmanlaşmış ajanlar ve kontrollü iş akışları üzerinden kurmayı amaçlıyor.

## Neden yeni bir SOC yaklaşımına ihtiyaç var?

Bir kimlik avı alarmı, ilk bakışta tek bir kullanıcıya ait şüpheli oturum açma gibi görünebilir. Ancak aynı olay, çalınmış bir oturum belirtecine, aşırı yetkilendirilmiş bir servis kimliğine veya kritik bulut kaynağına uzanan bir saldırı yolunun yalnızca ilk halkası olabilir. Alarmı inceleyen analist, kimlik ekibi ve bulut güvenlik mühendisi farklı araçlarda çalıştığında bu halkaları aynı hızda birleştirmek kolay değildir.

Geleneksel bir operasyonda alarm değerlendirmesi, olay araştırması, tehdit istihbaratı, maruziyet analizi ve düzeltme planı çoğu zaman ayrı iş kuyruklarında ilerler. Her kuyruk kendi işini tamamlayabilir; buna rağmen önemli bir soru cevapsız kalabilir: **Tespit edilen tehdit gerçekten hangi kritik varlığa ulaşabilir ve hangi müdahale bu yolu keser?**

Agentic SOC fikri tam burada anlam kazanıyor. Farklı uzmanlık görevleri, tek bir yapay zekâ sohbetinin yerine, kendi girdisi, yetkisi, çıktısı ve denetimi olan ajanlara dağıtılıyor. Microsoft Perception bu yaklaşımı **Red Team, Blue Team ve Green Team** kategorileriyle ele alıyor. Microsoft'un tanımında platform; güvenlik sinyalleri, bağlam, modeller ve uzman ajanları insan denetimini koruyan çok ajanlı bir savunma sistemi içinde bir araya getiriyor. [1]

## Üç takım, tek savunma döngüsü

Üç renk, üç ayrı ürün değil; aynı savunma problemi üzerinde çalışan farklı uzmanlık alanlarını temsil ediyor.

| Takım | Temel soru | Belgelenmiş ajanlar | Tipik çıktı |
|---|---|---|---|
| 🔴 **Red Team** | Saldırgan hangi yoldan ilerleyebilir? | Recon Agent | Azure/Entra saldırı yolları, yetki ilişkileri, choke point ve kritik varlık bulguları |
| 🔵 **Blue Team** | Hangi sinyal gerçek tehdidi gösteriyor; mevcut tespit yeterli mi? | Triage Agent, Threat Intelligence Agent, Attack Investigation Agent, Detection Authoring Agent | Alarm kararı, saldırı zaman çizelgesi, IOC/TTP özeti, KQL tespit önerisi |
| 🟢 **Green Team** | Hangi güvenlik düzeltmesi riski en fazla azaltır? | Posture Prioritization Agent, Identity Risk Reduction Agent | Risk önceliği, maruziyet değerlendirmesi, kimlik koruma önerisi |

Bu ayrımın güçlü tarafı, bir bulgunun bir sonraki ekibin girdisine dönüşebilmesi. Örneğin tehdit istihbaratı belirli bir saldırı tekniğini öne çıkarır; saldırı yolu analizi tekniğin kurum ortamındaki olası karşılığını araştırır; risk önceliklendirmesi iş açısından kritik maruziyetleri sıralar; tespit geliştirme de görülen boşluklar için öneriler hazırlar. Microsoft belgelerinde bu çapraz takım örneği **Protect against a threat** playbook'u ile açıklanıyor. [2][3]

## Ajanların çalışma topolojisi

![Microsoft Perception Red-Blue-Green ajan çalışma topolojisi](assets/red-blue-green-topology.png)

*Şekil 2 — Belgelenmiş **Protect against a threat** playbook'undaki ajan sırası esas alınarak hazırlanmış teknik topoloji: Blue → Red → Green → Blue. Alt katman, kurumların uygulaması gereken onay ve geri besleme denetimini gösterir. Görsel bir ağ trafiği diyagramı değil, mantıksal iş akışı şemasıdır. [SVG sürümü](assets/red-blue-green-topology.svg).*

### Topolojinin adım adım okunması

**1. Threat Intelligence Agent (Blue):** Başlangıç girdisi, incelenecek tehdit istihbaratı içeriğidir. Ajan saldırı davranışlarını, göstergeleri ve taktik/teknik/prosedürleri (TTP) yapılandırır. Bu çıktı, yalnızca bir rapor özeti değildir; sonraki analiz için bağlam taşır.

**2. Recon Agent (Red):** İlgili Azure kaynakları, Microsoft Entra kimlikleri ve izin ilişkileri üzerinden olası saldırı yollarını değerlendirir. Hangi varlıkların “crown jewel” olarak ele alınacağı, yetkilendirmeler ve erişim sınırları burada önem kazanır. Recon Agent'ın değerlendirmesi **salt okunurdur**: açık istismar etmez, payload çalıştırmaz ve kaynakları değiştirmez. [4]

**3. Posture Prioritization Agent (Green):** Bulgunun değerini yalnızca zafiyet puanından çıkarmak yerine maruziyet, istismar edilebilirlik ve varlık kritikliğini birlikte tartar. Amaç, geniş bir iyileştirme listesini operasyonel olarak savunulabilir bir öncelik sırasına dönüştürmektir.

**4. Detection Authoring Agent (Blue):** Yeni tehdit davranışlarına karşı Kusto Query Language (KQL) tabanlı tespit önerileri üretir; kapsama ve olası gürültüye ilişkin bilgiler sağlar. **Ajan kuralı doğrudan oluşturmaz veya etkinleştirmez.** Analist, öneriyi özel tespit oluşturma arayüzünde değerlendirip kaydeder. [5]

Döngü burada bitmez: düzeltilen erişim yolları yeniden ölçülür, üretilen tespitler gözden geçirilir, yeni istihbarat geldikçe analiz tekrarlanır. Bu **geri besleme yaklaşımı mimari yorumdur**; her playbook'un kendi kendine sonsuz döngüde çalıştığı veya bütün düzeltmeleri otomatik uyguladığı anlamına gelmez.

## Mimari katmanlar: veri, bağlam, ajan ve denetim

Perception'ı teknik olarak anlamak için dört katman ayırt edilebilir:

**Sinyaller ve kaynak sistemler.** Microsoft Defender ekosistemindeki incident, alert ve güvenlik telemetrisi; Entra kimlik/rol ilişkileri; Azure kaynakları ve desteklenen diğer güvenlik iş yükleri, ajanların kullanabileceği bağlamı oluşturur. Ancak bir ürünün Microsoft güvenlik portföyünde bulunması, her Perception ajanının o üründe okuma veya yazma yapabildiğini kanıtlamaz. Kullanılabilir veri ve eylemler ajan bazında kontrol edilmelidir. [6]

**Bağlamsal muhakeme.** Aynı CVE iki varlıkta farklı öneme sahip olabilir. İnternete erişilebilirlik, servis kimliği izinleri, yatay hareket olasılığı ve uygulamanın iş kritiklik seviyesi bir araya geldiğinde teknik şiddet puanı iş riskine dönüştürülebilir. Ajanın yorumu ancak görünür veri kadar güvenilirdir.

**Playbook ve session.** Bir *agent*, belirli güvenlik görevini yerine getiren yazılım bileşenidir. *Playbook*, güvenlik amacına yönelik önceden tanımlanmış adımları ve görev alan ajanları koordine eder. *Session* ise girdileri, ajan çalışmalarını, çıktıları, kararları ve insan müdahalelerini izlemeyi sağlayan çalışma kaydıdır. Mevcut belgelerde playbook'lar Microsoft tarafından yönetilir; kullanıcıların özel playbook oluşturma, düzenleme veya silme imkânı belirtilmemiştir. [7]

**Kimlik, yetki ve gözetim.** Ajanlar kendilerine ait Microsoft Entra ajan kimlikleriyle çalışır. Defender unified RBAC, hangi iş yükü verilerine erişebilecekleri konusunda belirleyicidir. Kullanıcıların **view** ve **run** erişimleri de ayrıca sınırlandırılır. Red Team ajanlarının hedef kapsamı ayrıca yapılandırılır. Önemli eylemlerde session beklemeye alınabilir; yetkili kişi öneriyi onaylayabilir, reddedebilir, alternatif talimat verebilir veya çalışmayı durdurabilir. [6][8]

### Veri akışındaki önemli ayrım

Bir **analiz çıktısı** ile bir **üretim ortamı değişikliği** aynı şey değildir. “KQL kuralı önerildi” ifadesi “kural etkinleştirildi” anlamına gelmez. “Kimlik riski azaltma önerildi” ifadesi de her durumda bir Conditional Access politikasının otomatik devreye alındığını göstermez. Bu ayrım özellikle müşteri sunumlarında ve SOC otomasyon tasarımlarında net korunmalıdır.

## Ajanların görevleri: hangi problem, hangi uzmanlık?

### Red Team — saldırı yüzeyinin ilişkisel analizi

**Recon Agent**, sıradan bir güvenlik açığı tarayıcısı gibi yalnızca host ve CVE listesi çıkarmaz. Azure kaynaklarının, Entra kimliklerinin ve erişim izinlerinin birlikte oluşturabileceği saldırı yollarını yorumlar. Kritik role sahip bir managed identity ile erişilebilir bir kaynak arasındaki ilişki, bu analizin örnek odağıdır. Raporun **belirli bir andaki görüntü** olduğu ve bulgu çıkmamasının ortamın güvenli olduğunu kanıtlamadığı unutulmamalıdır. [4]

Açık istismarı veya otomatik penetrasyon testini Recon Agent'a atfetmek teknik olarak yanlıştır. Web uygulaması testleri gibi başka güvenlik pratikleri mimariyi tamamlayabilir; ancak bu makalede Microsoft'un güncel kategori listesinde doğrulanmayan bir “Web App Pen Test Agent” mevcut Perception ajanı olarak sunulmamaktadır.

### Blue Team — telemetriden anlamlı güvenlik kararına

**Triage Agent**, alarmların gerçek/yanlış pozitif değerlendirmesini ve gerekçesini üretir. Böylece analist tekrarlayan inceleme adımlarına daha az zaman ayırabilir; yine de kritik vakalarda insan doğrulaması gereklidir.

**Attack Investigation Agent**, farklı sinyalleri saldırı hikâyesine dönüştürmeyi amaçlar: zaman çizelgesi, etkilenen varlıklar, teknikler ve destekleyici göstergeler aynı olay bağlamında ele alınır. Örneğin kimlik avından başlayıp olağan dışı oturum açmaya ve erişim girişimlerine uzanan zincir tek bir soruşturmanın konusu olabilir.

**Threat Intelligence Agent**, IOC, CVE ve TTP gibi nesneleri yapılandırarak istihbaratı mevcut savunma bağlamına bağlar.

**Detection Authoring Agent** ise bu istihbarattan tespit kuralı önerisi çıkarır. Belgelenmiş işleyişinde KQL taslağı, benzer mevcut kurallar, geçmiş tenant verisine dayalı simülasyon ve alarm gürültüsü tahmini bulunur. Simülasyon çıktısı, ajanın yetkili olduğu verilerle sınırlıdır; sıfır sonuç tek başına güvenli ortam kanıtı değildir. [5]

### Green Team — bulgudan ölçülebilir risk azaltımına

**Posture Prioritization Agent**, düzeltme sırasını maruziyet ve iş kritikliğine göre kurmaya yardımcı olur. Aynı zafiyete sahip iki sunucudan internete açık ve ayrıcalıklı sistemlerle ilişkili olanı, izole bir test sisteminden daha yüksek operasyonel önem taşıyabilir; bu karşılaştırma örnek senaryodur, otomatik bir ürün kararı değildir.

**Identity Risk Reduction Agent**, özellikle kimlik koruma açıklarını ve Conditional Access kapsamını değerlendirerek idarecilerin incelemesine yönelik değişiklik önerileri sunar. Örneğin phishing-resistant authentication'a geçiş veya device-code phishing / adversary-in-the-middle (AiTM) saldırılarına karşı kapsama eksikleri incelenebilir. [2][3]

## Teknik senaryo: tehdit raporundan uygulanabilir savunmaya

Bir kurumun yeni yayımlanmış bir tehdit istihbaratı raporunda, yetki yükseltme ve kimlik erişimi tekniklerinin öne çıktığını varsayalım. Bu senaryo **temsili** olup gerçek müşteri ortamından alınmış telemetri veya doğrulanmış bir saldırı sonucu değildir.

1. **İstihbaratın ayrıştırılması:** Threat Intelligence Agent rapordan ilgili teknikleri ve göstergeleri çıkarır. Sahip olunan ürün ve veri kapsamı ile eşleşmeyen göstergeler ayrıca işaretlenir.
2. **Saldırı yolu değerlendirmesi:** Recon Agent yetkilendirilmiş Azure abonelikleri ve Entra ilişkilerini analiz eder. Örneğin servis kimliğinin bir kritik kaynağa erişim zincirine katkısı araştırılır; sistemde istismar denemesi yapılmaz.
3. **Riskin ağırlıklandırılması:** Posture Prioritization Agent, bulguları maruziyet, varlık etkisi ve istismar edilebilirlik bağlamında önceliklendirir. Çıktı, varlık sahipleriyle doğrulanacak bir düzeltme listesine dönüşür.
4. **Tespit boşluğunun kapatılması:** Detection Authoring Agent, tekniklere yönelik KQL önerileri üretir. Analist geçmiş telemetri, beklenen alarm hacmi, tablo/şema uygunluğu, MITRE ATT&CK eşleştirmesi ve mevcut benzer kuralları kontrol eder. Kuralı ancak bu inceleme sonunda etkinleştirir.
5. **Değişiklik ve doğrulama:** IAM/bulut sahipleri kabul edilen düzeltmeleri kendi yetkileri ve değişiklik yönetimi kapsamında uygular. Sonrasında aynı saldırı yolu yeniden değerlendirilir, tespit telemetrisi kontrol edilir ve kalan risk kayıt altına alınır.

Bu senaryoda **Playbook çıktısı ≠ tamamlanmış remediation** eşitliği temel güvenlik ilkesidir. Ajanların ürettiği analiz, ilgili ekiplerin uygulama ve doğrulama adımlarını gereksiz kılmaz.

## Human-in-the-loop neden mimarinin merkezinde?

Güvenlik otomasyonu, yanlış kararın etkisini de büyütebilir. Bir hesap devre dışı bırakma ya da cihaz izolasyonu kararı hizmet sürekliliğini etkileyebilir; bir tespit kuralı ise hatalı eşleştirmeyle büyük bir alarm yükü yaratabilir. Bu yüzden yetkinin kapsamı ve insan müdahalesinin nereye yerleştirildiği en az modelin analiz yeteneği kadar önemlidir.

Microsoft Perception'da session bir ajanın onay veya yönlendirme beklediğini gösterebilir. Kullanıcı **Approve**, **Reject**, alternatif talimat ve **Stop** seçenekleriyle müdahale edebilir. Bununla birlikte bütün adımların her durumda zorunlu manuel onayla çalıştığı varsayılmamalıdır: gerçek davranış iş akışına ve yapılandırmaya bağlıdır. [8]

Kurumsal uygulama için şu ayrım yararlıdır:

| İş sınıfı | Örnek | Önerilen kontrol |
|---|---|---|
| Salt okunur değerlendirme | IOC ayrıştırma, saldırı yolu raporu | Kapsamlı kayıt, veri erişim sınırı, analist doğrulaması |
| Öneri üretimi | KQL veya Conditional Access önerisi | Teknik gözden geçirme, etki ve geri alma analizi |
| Ortamı değiştiren aksiyon | Hesap kapatma, izolasyon, politika değişimi | Açık yetkilendirme, uygun insan onayı, change/CAB ve geri dönüş planı |

Bu tablo **kurumsal tasarım önerisidir**; her satırın bütün ajanlar tarafından yerel olarak desteklendiğini iddia etmez.

## Microsoft Security Copilot ile ilişki

Microsoft Security Copilot, güvenlik profesyonellerinin AI ile soru sorabildiği ve işlerini hızlandırabildiği daha geniş bir güvenlik deneyimi olarak değerlendirilebilir. Perception'ın burada öne çıkan tarafı, belirli güvenlik sonuçları için **ajan kimliği, playbook, session ve gözetim** modelini aynı deneyimde bir araya getirmesidir. İki sistemi “biri yalnızca sohbet, diğeri yalnızca otomasyon” şeklinde kesin çizgilerle ayırmak doğru olmaz; ajan ve otomasyon yetenekleri bu alanlarda kesişebilir.

Temel değerlendirme ekseni ürün adından ziyade şudur: **Hangi görev otomatik yapılabilir, hangi veriyle yapılabilir, sonucu kim onaylar ve hangi kanıtla denetlenir?**

## Kurumda uygulama: kontrollü pilot tasarımı

Perception'ı başlangıçta her alarm için yaygınlaştırmak yerine, düşük etkili ve ölçülebilir bir iş akışıyla değerlendirmek daha savunulabilir bir yöntemdir.

| Faz | Çalışma | Çıkış koşulu |
|---|---|---|
| Hazırlık | Tenant uygunluğu, lisans, pay-as-you-go, Defender unified RBAC, agent identity, veri bölgesi ve kapsam | En az bir iş yükünde RBAC etkin; sorumlular ve maliyet sahibi belli |
| Baseline | Belirli alarm kategorisinde mevcut triage süresi, karar kalitesi ve analist eforu ölçümü | Karşılaştırma veri kümesi ve değerlendirme yöntemi belirli |
| Kontrollü ajan çalışması | Triage Agent ve/veya Threat Intelligence Agent ile sınırlı örneklem | Oturumlar ve ajan kararları analistlerce gözden geçirilmiş |
| Çapraz ajan denemesi | Protect against a threat iş akışı ve ajan bağımlılıkları | Çıktılar; mevcut erişim, maruziyet ve kural kalitesiyle karşılaştırılmış |
| Yaygınlaştırma kararı | Yetki, yüksek etkili aksiyon, maliyet, veri kalitesi, geri alma ve operasyon sorumluluğu incelemesi | Kabul kriterleri belgelenmiş; karar sahibi belli |

**Ön koşullar:** Microsoft belgeleri, uygun tenant'larda Microsoft 365 E5 veya E7 lisansı, kurulum için Security Administrator rolü ve Perception'ın kullandığı **pay-as-you-go** faturalama kurulumunu belirtiyor. Maliyet bütçesi **sert harcama limiti değil**, bildirim hedefidir. Bu nedenle “E5/E7 var, kullanım ücretsiz ve otomatik aktiftir” çıkarımı yapılmamalıdır. Red Team ajanlarının ayrıca yapılandırılması gerekebilir. [9][10]

**İzlenmesi gereken ölçütler:**

- **Mean time to triage:** Alarm alımından ilk analist/ajan kararına kadar geçen süre; medyan ve p90 birlikte izlenir.
- **Triage uyuşma oranı:** Analist tarafından etiketlenmiş doğrulama kümesinde ajan kararının uzman kararıyla eşleşme oranı; yanlış negatifler ayrıca raporlanır.
- **Gürültü etkisi:** Önerilen KQL kuralının geçmiş veride beklenen alarm hacmi ve sonradan görülen gerçek pozitif oranı.
- **Kritik maruziyetin kapanma süresi:** Bulgunun doğrulanmasından uygulanmış ve yeniden ölçülmüş düzeltmeye kadar geçen süre.
- **Birim çıktı maliyeti:** Toplam Perception maliyeti / doğrulanmış inceleme veya kabul edilmiş çıktı sayısı; maliyet kaynağı ile ölçüm penceresi açıkça belirtilir.

Pilot sonucu bir verimlilik artışı iddiasına dönüşecekse karşılaştırmada olay karmaşıklığı, kaynak kapsamı, analist deneyimi ve örneklem farkları kontrol edilmelidir. Aksi halde hızlı görünen bir süreç, eksik araştırma yapmış olabilir.

## MSSP ve yönetilen SOC perspektifi

Çok kiracılı operasyonlarda çekici olan özellik, tek bir alarm tipinin otomatik kapanması değil, **müşteri bazında tekrarlanabilir değerlendirme** sağlayabilmesidir. Ancak müşteri sınırları, ajan kimlikleri, telemetri erişimi ve veri coğrafyası birbirinden ayrılmalıdır. Ortamlar arasında varsayılan paylaşım veya desteklenmeyen merkezi çalıştırma kabiliyetleri varmış gibi tasarım yapılmamalıdır.

Bir MSSP hizmet modeli üç teslimata odaklanabilir: olay değerlendirme paketleri, tehdide bağlı maruziyet analizi ve doğrulanmış tespit/düzeltme önerileri. Hizmet seviyesi anlaşmalarında “ajan çalıştırıldı” yerine “bulgu doğrulandı, sorumlusu belirlendi, risk azaltımı ölçüldü” gibi denetlenebilir sonuçlar tanımlamak daha anlamlıdır.

## Sınırlar ve yanlış anlaşılmaya açık noktalar

**Bir ajan bütün işleri yapmaz.** Mevcut Microsoft kategori belgelerinde açıklanan ajan kümesi sınırlıdır. Desteklenmeyen “Web App Pen Test Agent” veya genel bir “Risk Reduction Agent” isimlendirmesini ürünün mevcut özelliği olarak göstermek doğru değildir. Belgelenen ilgili yeşil ajan **Identity Risk Reduction Agent**'tır. [2]

**Red Team adı aktif istismar anlamına gelmez.** Recon Agent'ın belirlenmiş analizi salt okunurdur. Bir saldırı yolunun teorik olarak mümkün görünmesi, başarılı sömürü yapılmış olduğunun kanıtı değildir. [4]

**Tespit önerisi üretime alınmış kural değildir.** Detection Authoring Agent öneri üretir, kuralları doğrudan etkinleştirmez; yetki eksikliğine bağlı eksik simülasyon da mümkündür. [5]

**Otonomi ile yetkisizlik aynı şey değildir.** Ajanların kendilerine ait kimliği vardır ve bu kimliğin yaşam döngüsü, erişim kapsamı ve ilave veri izinleri yönetilmelidir. Politika tarafından engellenmiş ajan kimliği session başarısızlığına yol açabilir. [6][9]

**Maliyet ayrı bir kontrol alanıdır.** Pay-as-you-go tüketimi izlenmeli; bütçe bildiriminin harcamayı durdurmadığı bilinmelidir. [10]

**Hatalı veya eksik telemetri yanlış güven oluşturabilir.** Özellikle boş sonuçlar “tehdit yok” diye yorumlanmamalıdır. Kurumun test ortamında doğruladığı kullanım sınırları üretim planında açıkça belirtilmelidir.

## Sonuç: alarm hızından savunma bütünlüğüne

Microsoft Perception'ın önemli yönü, siber güvenlik işlerini tek bir yapay zekâ kutusunda toplaması değil, **saldırgan bakış açısı, savunma araştırması ve risk azaltma** arasında bağ kurulmasını hedeflemesidir. Uygun bir uygulamada yeni bir istihbarat raporu, kurumun olası saldırı yollarına, önceliklendirilmiş risklere ve gözden geçirilmiş tespit önerilerine uzanan izlenebilir bir işe dönüşebilir.

Bu dönüşümün gerçek sınavı ise otomasyonun kaç adım çalıştırdığı değildir. **Kurumun hangi riski, hangi kanıta dayanarak, hangi yetkiyle ve ne ölçüde azaltabildiğidir.** Agentic SOC mimarisi ancak bu soruya güvenilir yanıt verdiğinde kalıcı operasyonel değer üretir.

---

## Teknik kaynaklar

Bu makalede **Microsoft'un belgelenmiş ürün yetenekleri** ile **örnek operasyon tasarımı ve teknik yorumlar** ayrı tutulmuştur. Microsoft belgeleri değişebileceğinden üretim öncesinde güncel içerik doğrulanmalıdır.

1. [What is Microsoft Perception? — Microsoft Learn](https://learn.microsoft.com/en-us/security/agentic-security/agentic-security-overview)
2. [Agent categories in Perception — Microsoft Learn](https://learn.microsoft.com/en-us/security/agentic-security/agentic-security-agent-categories)
3. [Work with playbooks in Perception — Microsoft Learn](https://learn.microsoft.com/en-us/security/agentic-security/agentic-security-playbooks)
4. [Use the Recon Agent — Microsoft Learn](https://learn.microsoft.com/en-us/security/agentic-security/recon-agent)
5. [Detection Authoring Agent — Microsoft Learn](https://learn.microsoft.com/en-us/security/agentic-security/detection-authoring-agent)
6. [Permissions and access in Perception — Microsoft Learn](https://learn.microsoft.com/en-us/security/agentic-security/agentic-security-permissions)
7. [Key concepts in Perception — Microsoft Learn](https://learn.microsoft.com/en-us/security/agentic-security/agentic-security-concepts)
8. [Approve, reject, or stop agentic work — Microsoft Learn](https://learn.microsoft.com/en-us/security/agentic-security/agentic-security-supervise-work)
9. [Get started with Perception — Microsoft Learn](https://learn.microsoft.com/en-us/security/agentic-security/agentic-security-get-started)
10. [Manage Perception costs — Microsoft Learn](https://learn.microsoft.com/en-us/security/agentic-security/agentic-security-manage-costs)

<sub>Görseller makale için özgün olarak hazırlanmış kavramsal açıklamalardır; Microsoft ürün arayüzü ekran görüntüsü veya birebir iç mimari şeması değildir.</sub>
