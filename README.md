# Microsoft Perception | Agentic SOC: Red, Blue & Green Team

![Microsoft Perception Red Blue Green Team Architecture](assets/perception-technical-architecture.png)

> **Saldırganlar makine hızında hareket ederken savunmayı birbirinden kopuk alarmlar üzerinden yönetmek yeterli değil.** Benim Microsoft Perception'dan çıkardığım temel sonuç şu: SOC'un geleceği, daha fazla alarm incelemekten çok keşif, araştırma ve düzeltme arasında bağlamı koruyan ajan ekipleri kurmakta.

**Emre Erbulmuş** · Siber Güvenlik Alan Uzmanı  
**Konular:** `Microsoft Perception` `Agentic Security` `Defender XDR` `Exposure Management` `SOC Automation`

> **Yayın notu:** Bu yazı Microsoft dokümantasyonunu inceleyerek geliştirdiğim teknik değerlendirme ve çözüm yaklaşımıdır. Canlı müşteri pilotu gerçekleştirdiğim veya aşağıdaki örneklerin üretim ortamında doğrulandığı iddiasını taşımıyor. Özelliklerin GA/Preview durumu, lisans ve entegrasyon kapsamı değişebilir.

## İçindekiler

1. [Neden bu konuyu önemsiyorum?](#1-neden-bu-konuyu-önemsiyorum)
2. [Mimariyi nasıl okuyorum?](#2-mimariyi-nasıl-okuyorum)
3. [Üç ajan takımından ne anladım?](#3-üç-ajan-takımından-ne-anladım)
4. [Örnek senaryo: istihbarattan aksiyona](#4-örnek-senaryo-istihbarattan-aksiyona)
5. [Ben olsam nasıl pilotlardım?](#5-ben-olsam-nasıl-pilotlardım)
6. [Güvenlik sınırları ve operasyonel riskler](#6-güvenlik-sınırları-ve-operasyonel-riskler)
7. [Security Copilot ile ilişki](#7-security-copilot-ile-ilişki)
8. [MSSP ve müşteri için çözüm önerim](#8-mssp-ve-müşteri-için-çözüm-önerim)
9. [Sonuç](#9-sonuç)
10. [Kaynaklar](#10-kaynaklar)

---

## 1. Neden bu konuyu önemsiyorum?

Microsoft güvenlik çözümleriyle çalışırken sık karşılaştığım problem, tek bir ürünün eksikliği değil, **ürünler ve ekipler arasındaki bağlam kaybı**. Defender XDR bir olayı gösterebilir, Defender for Cloud maruziyeti görünür kılabilir, Intune düzeltme dağıtımında kullanılabilir. Fakat alarmı inceleyen analist ile yamayı planlayan ekip aynı riski aynı öncelikle görmeyebilir.

Microsoft Perception'ı incelerken dikkatimi çeken yaklaşım, bir sohbet asistanından ziyade **ortak bağlamda çalışan uzman ajanların playbook ile koordine edilmesi** oldu. Microsoft bunu kırmızı (keşif), mavi (tespit ve araştırma) ve yeşil (risk azaltma) takımlarının kapalı döngüsü olarak tanımlıyor.

**Benim yorumum:** SOC dönüşümünü “kaç alarmı otomatik kapattık?” sorusuyla değil, “hangi riski ne kadar hızlı ve güvenli biçimde azalttık?” sorusuyla ölçmeliyiz.

## 2. Mimariyi nasıl okuyorum?

| Katman | Benim teknik yorumum | Örnek |
|---|---|---|
| Sinyal ve aksiyon | Telemetriyi toplama ve yetkili aksiyonu gerçekleştirme | Defender, Entra, Intune, Sentinel, Purview |
| Güvenlik bağlamı | Kimlik, cihaz, varlık kritiklikleri ve maruziyeti ilişkilendirme | İnternete açık kritik sunucu + ayrıcalıklı erişim |
| Ajanlar ve orkestrasyon | Uzmanlaşmış görevleri playbook altında koordine etme | Recon → Investigation → Prioritization |

Bu mimariyi üç kavramla anlamlandırıyorum:

- **Agent:** Kendi görevi, kimliği ve yetkileri olan uzman bileşen.
- **Playbook:** Güvenlik sonucuna ulaşmak için ajanları koordine eden yeniden kullanılabilir akış.
- **Session:** Çalışmanın ilerleyişini, sonuçlarını ve gerektiğinde insan müdahalesini takip ettiğim operasyon kaydı.

Microsoft'un mevcut belgelerinde playbook'ların manuel çalıştırılabildiği, bazılarının otomasyon kuralıyla başlatılabildiği ve Chat üzerinden uygun akışın seçilebildiği belirtiliyor. Özel playbook oluşturma, API/MCP ve ticari seçenekler gibi ayrıntıları ise kurulum öncesi güncel belgelerden ayrıca doğrularım.

## 3. Üç ajan takımından ne anladım?

### 🔴 Red Team: Saldırgan bizden önce neyi görür?

**Recon Agent**, saldırı yolları, maruziyet, kritik varlıklar ve fazla yetki gibi unsurları araştırma fikrini temsil ediyor. **Web App Pen Test Agent** ise uygulama katmanında kimlik doğrulama, API ve iş mantığı gibi zafiyetlerin değerlendirilmesine odaklanıyor.

Benim için buradaki fark şu: CVSS skoru tek başına yeterli değil. İnternete açık, kritik sisteme erişimi olan bir varlık ile izole test sunucusu aynı teknik zafiyete sahip olsa bile aynı iş riskini üretmeyebilir.

### 🔵 Blue Team: Alarmın arkasındaki hikâye nedir?

- **Triage Agent:** Alarmın anlamını ve gerekçesini değerlendirme.
- **Attack Investigation Agent:** Kimlik, uç nokta, e-posta ve bulut aktivitelerini bir saldırı zincirinde ilişkilendirme.
- **Threat Intelligence Agent:** Tehdit raporundan IOC, teknik ve zafiyet bilgisini çıkarma.
- **Detection Authoring Agent:** Tespit boşlukları için kural önerileri geliştirme.

Burada çözüm olarak önerdiğim yaklaşım, ajan kararını ilk aşamada analist kararıyla karşılaştırmak. Örneğin “false positive” kararlarının örneklem üzerinde nedenleriyle birlikte kontrol edilmesi, kör otomasyondan daha güvenli.

### 🟢 Green Team: Bulguyu nasıl kalıcı risk azaltımına çeviririz?

- **Posture Prioritization Agent:** Maruziyet, istismar edilebilirlik ve iş kritikliğini birlikte değerlendirme.
- **Risk Reduction Agent:** Uygun düzeltme veya geçici koruma seçeneklerinin koordinasyonuna destek.

Benim özellikle değerli bulduğum nokta, **yama hemen uygulanamıyorsa geçici koruma ile kalıcı düzeltmeyi ayrı takip etmek**. Örneğin bir web uygulaması için WAF kuralı kısa vadeli risk azaltabilir; ancak kök nedenin düzeltilmesi ve yeniden test edilmesi yine gerekir. Bu, her ajan için her ortamda otomatik WAF değişikliği yapılabildiği anlamına gelmez.

> **Not:** Yukarıdaki ajan yetenekleri bir mimari değerlendirmedir. Tek tek ajanların erişilebilirlik ve GA/Preview durumunu pilot tarihinde resmi ajan kategorileri sayfasından kontrol ederim.

## 4. Örnek senaryo: istihbarattan aksiyona

Bir üretici veya USOM duyurusunda kritik ve aktif istismar edilen bir CVE yayımlandığını varsayıyorum. Benim hedefim, duyuruyu yalnızca ekiplerle paylaşmak yerine ölçülebilir bir güvenlik işine dönüştürmek.

1. **İstihbaratı ayrıştır:** Threat Intelligence Agent ile CVE, IOC ve saldırgan tekniklerini yapılandır.
2. **Ortamla eşleştir:** Recon Agent ile ilgili varlıkları, erişim yollarını ve maruziyeti değerlendir.
3. **Önceliklendir:** Posture Prioritization Agent ile iş kritikliğini ve gerçek saldırı yolunu dikkate al.
4. **Tespit açığını incele:** Detection Authoring Agent ile kapsanmayan davranışlar için kural önerisi oluştur.
5. **Doğrula:** Önerilen tespiti mümkünse geçmiş telemetri üzerinde test et; alarm hacmini ve yanlış pozitifleri incele.
6. **Onayla ve uygula:** Yetkili analist ve değişiklik sahibi onayından sonra uygun aksiyonu yürüt.
7. **Yeniden ölç:** Maruziyetin azaldığını, tespitin çalıştığını ve geçici kontrolün kalıcı düzeltmeye dönüştüğünü doğrula.

**Çıktı olarak görmek istediğim kayıt:** Etkilenen varlık, risk gerekçesi, önerilen tespit, test sonucu, aksiyon sahibi, onay, uygulama zamanı ve yeniden doğrulama sonucu.

Bu bir **örnek hedef iş akışıdır**; tüm adımların tek bir playbook'ta veya her tenant'ta aynı şekilde desteklendiğini varsaymıyorum.

## 5. Ben olsam nasıl pilotlardım?

Üretim ortamında doğrudan otomatik izolasyon veya politika değişikliğiyle başlamam. Önce kapsamı ve yetkileri doğrular, sonra gözlem ve kontrollü onay modeline geçerim.

| Faz | Önerdiğim süre | Uygulama | Çıkış kriteri |
|---|---|---|---|
| 0. Ön kontrol | 1 hafta | Lisans, desteklenen ajanlar, Defender erişimi, RBAC ve ajan kimlikleri | Yetki matrisi ve kapsam onayı |
| 1. Gölge değerlendirme | 2–4 hafta | Triage sonuçlarını SOC analistleriyle karşılaştır | Ölçülen doğruluk, yanlış pozitif ve zaman kazanımı |
| 2. Tehdit senaryosu | 2 hafta | Bir güncel duyurudan varlık, tespit ve risk çıktısı üret | İzlenebilir session ve doğrulanmış öneriler |
| 3. Kontrollü otomasyon | Kademeli | Desteklenen tetikleyiciler ve insan onayı | Geri alma, kayıt ve değişiklik kontrolü |

**Ölçeceğim KPI'lar:** MTTT, MTTR, yanlış pozitif oranı, kritik maruziyetin kapanma süresi, analist başına incelenen olay ve ajan maliyeti / kazanılan analist saati.

Bu süreler **benim önerdiğim pilot planıdır**, ürün garantisi değildir. Başlangıç ve bitiş ölçümlerini aynı alarm türü ve benzer olay yoğunluğu üzerinden karşılaştırırım.

## 6. Güvenlik sınırları ve operasyonel riskler

Benim için Agentic SOC'un temel güvenlik ilkesi, **ajanın yapabildiği işlem ile yapmasına izin verilen işlemin ayrılmasıdır**.

- **Least privilege:** Ajan kimliklerini görev bazında sınırlarım; kullanıcının geniş yetkisini otomatik devraldığını varsaymam.
- **Human-in-the-loop:** Cihaz izolasyonu, kimlik erişimi iptali, WAF veya tespit kuralı değişikliği gibi etkili işlemlerde onay ve geri alma planı tasarlarım.
- **Audit trail:** Session çıktıları, onaylar ve değişiklik kayıtlarının ilişkilendirilebilir olmasını isterim.
- **False positive kontrolü:** Tespit önerilerini üretime almadan önce test ederim.
- **Veri kalitesi:** Eksik telemetrinin yanlış güven duygusu yaratabileceğini hesaba katarım.
- **Preview sınırları:** Preview özelliğini üretim SLA'sı gibi sunmam.
- **Maliyet:** Tüketimi pilotta ölçer, bütçe ve kullanım limitlerini doğrularım.

Microsoft belgeleri kullanıcıların session'ları izlemesini, gerektiğinde onay veya ret vermesini ve çalışmayı durdurmasını açıklıyor. Bunun **her işlemde otomatik zorunlu onay** anlamına gelmediğini özellikle vurguluyorum.

## 7. Security Copilot ile ilişki

Security Copilot'u analistin güvenlik görevlerine AI desteği aldığı bir deneyim, Perception'ı ise uzman ajanların koordineli iş akışları oluşturduğu bir yaklaşım olarak konumlandırıyorum. Bu ayrım mutlak değil; Security Copilot'un da ajan tabanlı özellikleri olabilir.

Benim müşteriye anlatacağım fark şu: **“Bir soruya daha hızlı cevap almak” ile “bir güvenlik hedefinin çok adımlı yürütülmesini yönetmek” aynı operasyonel ihtiyaç değil.** Bu iki yaklaşımı rakip değil, tamamlayıcı görüyorum.

## 8. MSSP ve müşteri için çözüm önerim

Özellikle Defender XDR kullanan ve sınırlı SOC kapasitesi olan müşterilerde üç paket öneririm:

1. **AI-assisted Alert Triage:** Triage kararlarını analist onayıyla karşılaştırarak L1 iş yükünü ölçmek.
2. **Threat Intelligence to Detection:** USOM/üretici duyurusunu maruziyet, tespit kapsamı ve önerilen aksiyona çevirmek.
3. **Exposure to Remediation:** Defender for Cloud bulgularını iş etkisine göre önceliklendirmek, Intune veya ilgili değişiklik yönetimi süreciyle kalıcı düzeltmeyi takip etmek.

MSSP raporunda yalnızca “kaç session çalıştı?” demem. **Kaç doğrulanmış risk azaltıldı, kaç saat kazanıldı, hangi aksiyon insan onayıyla uygulandı ve hangisi açık kaldı?** sorularını yanıtlarım.

Bu hizmetler birer **çözüm önerimdir**; ürünün bütün entegrasyonları ve müşteri bazlı çoklu tenant işletimi ayrıca doğrulanmalıdır.


## Teknik derinleşme: Ajan orkestrasyonunu nasıl tasarlıyorum?

Perception'ı yalnızca “AI ile alarm özetleme” şeklinde anlatmak mimarinin asıl değerini eksik bırakır. Benim zihnimde sistemin ana ayrımı **telemetri → bağlam → uzman ajan → insan kontrollü aksiyon → yeniden ölçüm** şeklindedir. Sinyal katmanında Defender XDR, Entra ve bulut güvenliği olayları bulunur. Bağlam katmanında bunları kimlik, varlık kritiklikleri, maruziyet ve saldırı yolu üzerinden ilişkilendirmek gerekir. Orkestrasyon katmanında ise playbook, hangi uzmanın hangi girdiyi alacağını ve hangi çıktıyı bir sonraki aşamaya aktaracağını belirler.

### Örnek saldırı zinciri

Bir kullanıcının phishing bağlantısından sonra şüpheli oturum açtığını varsayıyorum. Tek başına bir oturum açma anomalisi olayın tamamını anlatmaz. E-posta teslimatı, URL etkileşimi, Entra oturum kayıtları, cihaz telemetrisi ve bulut kaynağı erişimlerini bir arada değerlendirmek gerekir. Investigation aşamasında şu kanıtları ararım:

| Soru | Aradığım kanıt | Karar üzerindeki etkisi |
|---|---|---|
| Mesaj gerçekten kullanıcıya ulaştı mı? | E-posta teslimat ve URL kayıtları | İlk temasın doğrulanması |
| Kimlik riski oluştu mu? | Şüpheli oturum, token ve erişim sinyalleri | Hesap kısıtlama ihtiyacı |
| Cihaz etkilenmiş mi? | Endpoint süreç ve ağ telemetrisi | İzolasyon değerlendirmesi |
| Lateral movement var mı? | Kimlik/cihaz/bulut erişim ilişkileri | Olay kapsamı ve öncelik |
| Kalıcı kontrol ne olmalı? | Saldırı yolu ve eksik kontrol analizi | Detection tuning veya hardening |

Bu tablo bir Perception ekran çıktısı değil, benim **analistin doğrulaması gereken kanıt matrisi** önerimdir.

### Playbook ve session neden önemli?

Playbook, aynı hedefe yönelik işleri tekrarlanabilir kılar. Session ise “ajan ne önerdi?” sorusunun yanında “hangi bağlamdan hareket etti, kim onayladı, ne değişti?” sorularını yanıtlayabilmek için kritik. Özellikle CAB ve regülasyon gerektiren müşterilerde oturum kayıtlarını olay/talep numarasıyla ilişkilendirmeyi öneririm.

### Detection Engineering için kontrol kapısı

Yeni bir tespit kuralı üretildiğinde bunu doğrudan etkinleştirmem. Önce:

1. Kuralın hangi saldırgan davranışını kapsadığını MITRE ATT&CK tekniğiyle ilişkilendiririm.
2. Veri kaynağının gerçekten mevcut olduğunu kontrol ederim.
3. Geçmiş telemetri üzerinde test eder, tahmini alarm hacmini incelerim.
4. Servis hesapları, bakım pencereleri ve bilinen meşru davranışlar için yanlış pozitifleri değerlendiririm.
5. Analist onayı ve geri alma planı olmadan üretime almam.
6. Yayın sonrası ilk günlerde alarm hacmi ve tespit kalitesini izlerim.

Böylece “AI kural yazdı” çıktısını değil, **test edilmiş ve yönetilebilir tespit kapsamı** sonucunu hedeflerim.

### Exposure Management: CVSS neden tek başına yetmez?

Benim önerdiğim önceliklendirme, tek bir puana indirgenmez. CVSS teknik ciddiyeti anlatır; ancak iş etkisi için internete açıklık, saldırı yolu, istismar sinyali, varlık kritiklikleri ve mevcut telafi edici kontrolleri birlikte incelerim. Örneğin aynı zafiyete sahip iki sistemden internete açık ve ayrıcalıklı kimliğe erişen sistemi önce ele almak mantıklı olabilir. Bu, matematiksel olarak garanti edilmiş bir risk skoru değil, gerekçesi kayıt altına alınması gereken uzman değerlendirmesidir.

### Düzeltme stratejisi: Kalıcı yama ile geçici kalkanı ayırıyorum

| Durum | Değerlendirdiğim aksiyon | Dikkat ettiğim risk |
|---|---|---|
| Uygun bakım penceresi var | Intune/ilgili yönetim sistemiyle kontrollü güncelleme | Yeniden başlatma, uygulama uyumluluğu |
| Yama hemen uygulanamıyor | Uygunsa WAF, erişim kısıtı veya geçici koruma | Kapsama boşluğu, false positive |
| Kritik kimlik etkilenmiş | Erişim kısıtlama ve kimlik doğrulama kontrolleri | Kullanıcı ve servis kesintisi |
| Tespit boşluğu var | Yeni kural ve geçmiş veri testi | Alarm fırtınası |

Bu aksiyonlar Perception'ın her tenant'ta doğrudan gerçekleştirebildiği işlemler olarak değil, **ajan çıktılarının besleyebileceği kontrollü operasyon adımları** olarak okunmalı.

### Kurumsal ön koşul kontrol listem

- Defender portalında Perception erişimi ve ilgili lisans/kapasite doğrulandı mı?
- İlgili ajan ve playbook gerçekten tenant'ta kullanılabilir mi?
- Unified RBAC ve ajan kimlikleri için gerekli roller belirlendi mi?
- Kapsam cihaz grupları, kimlikler ve iş yükleriyle sınırlandı mı?
- Onay gerektiren aksiyonlar ve değişiklik sahipleri belirlendi mi?
- Otomasyon için durdurma ve geri alma senaryosu test edildi mi?
- Session kayıtlarının ITSM kaydıyla ilişkilendirilmesi planlandı mı?
- Pilot maliyeti, başlangıç KPI'ları ve başarı eşiği kararlaştırıldı mı?

## Microsoft Perception'ı müşteriye nasıl konumlandırırım?

| Müşteri profili | Gördüğüm sorun | Önerdiğim ilk değer gösterimi |
|---|---|---|
| Küçük SOC / Defender XDR | L1 alarm yükü | Triage gölge değerlendirmesi |
| Finans ve regülasyon | Onay ve denetim izi | Tehdit duyurusundan izlenebilir aksiyon önerisi |
| Üretim ve enerji | Yama penceresi kısıtları | Maruziyet önceliklendirme + geçici kontrol planı |
| Web uygulaması geliştiren kurum | Pentest arası görünürlük boşluğu | Kontrollü web test senaryosu |
| Hibrit ve çoklu bulut | Dağınık kimlik ve bulut sinyalleri | Desteklenen konnektörlerle çapraz sinyal incelemesi |

**Önemli sınır:** Üçüncü parti ürün entegrasyonları, web test kapsamı ve aksiyon yetkileri her ajan için ayrı doğrulanmalıdır. “500+ konnektör” gibi ekosistem düzeyindeki bir ifade, tüm konnektörlerin tüm Perception ajanlarında çalıştığı anlamına gelmez.

## Beklediğim müşteri sorularına yanıtım

**“AI cihazı kendi başına izole ederse?”**  
Bunu varsayılan güvenli davranış olarak kabul etmem. Ajan kimliği, yetki kapsamı, desteklenen onay kapıları ve geri alma adımlarını pilot öncesinde test ederim.

**“%80 alarmı otomatik inceler mi?”**  
Genel bir oranı müşteri garantisi olarak sunmam. Kendi alarm dağılımında kapsama, karar kalitesi ve kazanılan zamanı ölçerim.

**“Özel playbook yazabilir miyiz?”**  
Bu yeteneği güncel ürün belgelerinden doğrularım. Harici SOAR/ITSM entegrasyonu ile özel playbook yazabilmek aynı şey değildir.

**“Maliyet kontrolü nasıl olacak?”**  
Önce sınırlı pilot kapsamı belirler, tüketim ve kazanılan analist saatini aynı dönemde ölçerim. Ticari model ve maliyet sınırlarını sözleşme/portal üzerinden doğrularım.

**“Security Copilot'un yerine mi geçiyor?”**  
Ben bunu yerine geçme tartışması olarak değil, analist destekli etkileşim ile koordineli güvenlik iş akışı arasındaki kullanım farkı olarak anlatırım.

---

## 9. Sonuç

Microsoft Perception'ı inceledikten sonra vardığım sonuç, güvenlikte yapay zekânın değerini yalnızca hızla ölçmememiz gerektiği. Asıl kazanım, saldırı yüzeyini gören, alarmı anlamlandıran ve riski azaltan ekiplerin **aynı bağlamla hareket etmesi**.

Benim yaklaşımım net: Önce görünürlük, sonra doğrulama, ardından kontrollü otomasyon. İnsan onayı, en az yetki ve ölçülebilir sonuç olmadan “otonom güvenlik” iddiasını başarı saymam.

> **Geleceğin SOC'u yalnızca daha hızlı tepki veren değil; saldırı yolunu önceden gören, kanıtla karar veren ve düzeltmenin gerçekten işe yaradığını doğrulayan SOC olacak.**

## 10. Kaynaklar

- [Microsoft Learn: What is Microsoft Perception?](https://learn.microsoft.com/en-us/security/agentic-security/agentic-security-overview)
- [Microsoft Learn: Agent categories in Perception](https://learn.microsoft.com/en-us/security/agentic-security/agentic-security-agent-categories)
- [Microsoft Learn: Work with agents](https://learn.microsoft.com/en-us/security/agentic-security/agentic-security-agents)
- [Microsoft Learn: Work with playbooks](https://learn.microsoft.com/en-us/security/agentic-security/agentic-security-playbooks)
- [Microsoft Learn: Get started with Perception](https://learn.microsoft.com/en-us/security/agentic-security/agentic-security-get-started)

---

*Bu makaledeki mimari yorumlar, pilot adımları ve müşteri çözüm önerileri bana aittir; Microsoft'un ürün taahhüdü değildir. Görsel Microsoft Copilot ile oluşturulmuştur.*
