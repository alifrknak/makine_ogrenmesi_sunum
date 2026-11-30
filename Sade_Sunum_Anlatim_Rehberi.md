# GPT-3 Sade Sunum Anlatım Rehberi (20 Slayt)

**Sunum Dosyası:** [GPT3_Sade_Yuksek_Lisans_Sunumu.pptx](file:///c:/Users/90535/source/yüksek_lisans/makine öğrenmesi_sunum/GPT3_Sade_Yuksek_Lisans_Sunumu.pptx)  
**Makale:** *Language Models are Few-Shot Learners* — Tom B. Brown et al. (OpenAI, NeurIPS 2020, `arXiv:2005.14165`)  
**Önerilen Süre:** ~20–25 dakika sunum + 5–10 dakika soru-cevap

> **Sunum Öncesi Küçük İpucu:** Slaytları kelime kelime ekrandan okuma. Her slaytın altında **"Bu Slaytın Tek Mesajı"** ve **"Nereye İşaret Etmeli?"** kısımlarına göz at; konuşma metnini kendi cümlelerinle, dinleyicilerle göz teması kurarak aktar.

---

## Hızlı Zaman Planı

| Bölüm | Slaytlar | Ana Odak | Süre |
| :--- | :--- | :--- | :--- |
| **1. Giriş ve Ana Fikir** | Slayt 1–6 | Makale neyi değiştirdi? Fine-Tuning neden sorunlu? Meta-Learning, 0S/1S/FS & Fine-Tuning adım adım | ~7 dk |
| **2. Mimari ve Veri** | Slayt 7–9 | GPT-3 modeli, 175B donanım & paralellik, 45 TB → 570 GB veri temizliği | ~4 dk |
| **3. Deneysel Sonuçlar** | Slayt 10–14 | 0S/1S/FS Tablosu, 2048 token sınırı ($K$ seçimi), SuperGLUE, Aritmetik, Sahte Haber testi | ~7 dk |
| **4. Eleştiri, Etik ve Bugün** | Slayt 15–20 | Veri kirlenmesi, çöktüğü yerler, toplumsal etki, 2020→Bugün kıyası & Q&A | ~7 dk |

---

## Slayt Slayt Detaylı Anlatım Rehberi

### Slayt 1 — Kapak: *Language Models are Few-Shot Learners* (~30 sn)
- **Bu Slaytın Tek Mesajı:** Bugün modern LLM dönemini (ve ChatGPT'nin yolunu) açan GPT-3 makalesini ana mantığıyla inceleyeceğiz.
- **Konuşma Metni:**
  > "Merhaba hocam ve arkadaşlar. Bugün modern yapay zekâda büyük bir kırılım yaratan, Tom Brown ve arkadaşlarının 2020 yılında OpenAI bünyesinde yayınladığı *'Language Models are Few-Shot Learners'* — yani **GPT-3** makalesini sunacağım. Sunum boyunca tüm küçük detaylarda boğulmadan, makalenin temel fikrini, nasıl eğitildiğini, nerede parlayıp nerede çöktüğünü ve bugünkü yapay zekâyı nasıl şekillendirdiğini birlikte inceleyeceğiz."
- **Geçiş:** *"Önce bu makalenin neden bu kadar önemli olduğuna, yani neyi değiştirdiğine bakalım."*

---

### Slayt 2 — Bu Makale Neyi Değiştirdi? (~1.5 dk)
- **Bu Slaytın Tek Mesajı:** Eski dönemde her görev için ağırlık güncelleniyordu (fine-tuning); GPT-3 ağırlıklara hiç dokunmadan ($\Delta\theta = 0$) sadece metinle görev tarif etme fikrini getirdi.
- **Nereye İşaret Etmeli?** Önce üstteki gri **Ana Tez** şeridine, ardından sol (Eski Yaklaşım) ve sağ (GPT-3) sütunların farkına işaret et.
- **Konuşma Metni:**
  > "Makalenin bütün özeti üstteki cümlede yatıyor: Bir dil modelini yeterince büyüttüğümüzde — burada 175 milyar parametreden söz ediyoruz — artık yeni bir görev için modeli yeniden eğitmemize gerek kalmıyor.
  >
  > Sol tarafa bakalım: 2018–2019 döneminde BERT, RoBERTa ve T5 ile tek bir genel mimariyi kullanabiliyorduk ama öğrenme süreci hâlâ göreve bağımlıydı. Çeviri yapacaksanız çeviri verisiyle, özetleme yapacaksanız özetleme verisiyle binlerce örnek toplayıp gradyan inişiyle ağırlıkları güncellemeniz (*fine-tuning*) gerekiyordu.
  >
  > Sağ taraftaki GPT-3 yaklaşımı ise bunu tersine çeviriyor: Tek bir dev model eğitiyoruz ve test anında ağırlıkları tamamen donduruyoruz ($\Delta\theta = 0$). Görevi modele sadece girdi metninin — yani *prompt*'un — içinde birkaç örnek göstererek anlatıyoruz."
- **Geçiş:** *"Peki yazarlar zaten iyi çalışan fine-tuning yöntemini neden terk etmek istedi?"*

---

### Slayt 3 — Neden 'Fine-Tuning' Yaklaşımı Yetersiz Görüldü? (~1.5 dk)
- **Bu Slaytın Tek Mesajı:** Fine-tuning pahalı veri ister, dar veri setlerinde hile/ipucu ezberler (OOD çöküşü) ve insan öğrenmesine benzemez.
- **Nereye İşaret Etmeli?** Özellikle **2. maddeye (Sahte Korelasyonlar)** vurgu yap — yüksek lisans dersinde en çok değer gören teknik argüman budur.
- **Konuşma Metni:**
  > "Yazarlar fine-tuning'in 3 temel darboğazına dikkat çekiyor.
  >
  > Birincisi **etiketli veri maliyeti**: Gerçek dünyada aklınıza gelebilecek her küçük dil görevi için 1.000 ile 100.000 arasında etiketli örnek toplamak mümkün değil.
  >
  > İkincisi bilimsel açıdan çok kritik: **Sahte korelasyonlar (spurious correlations)**. Çok büyük bir modeli küçük ve dar bir görev verisine ince ayar yaptığınızda, model görevin gerçek mantığını öğrenmek yerine o veri setindeki yüzeysel ipuçlarını ezberleyebiliyor. Bu yüzden benchmark testinde insanı geçiyor gibi görünse de, dağılım dışı (*Out-of-Distribution*) gerçek veride hızla çöküyor.
  >
  > Üçüncüsü ise **insan öğrenmesiyle uyumsuzluk**: Biz yeni bir işi öğrenmek için on binlerce örnek görmüyoruz; kısa bir açıklama ve 1–2 örnek bize yetiyor."
- **Geçiş:** *"Peki ağırlıkları hiç güncellemeden bir sinir ağı yeni bir görevi nasıl çözebiliyor? Makalenin ana mekanizmasına bakalım."*

---

### Slayt 4 — Nasıl Çalışıyor? Meta-Öğrenme (Dış ve İç Döngü) (~1.5 dk)
- **Bu Slaytın Tek Mesajı:** Ağırlık güncellemesi sadece ön-eğitimde (*Outer Loop*) olur; çıkarım anında (*Inner Loop*) ağırlıklar sabitken aktivasyonlar üzerinden adaptasyon gerçekleşir.
- **Nereye İşaret Etmeli?** Üstteki **bordo yatay şerit ve ok** (*Dış Döngü / Ön-Eğitim, $\Delta\theta \neq 0$*), ortadaki **ağırlık dondurma geçişi** ve alttaki **lacivert 3 bağlam kartı** (*İç Döngü / Bağlam İçi Öğrenme, $\Delta\theta = 0$*).
- **Konuşma Metni:**
  > "Makale bu olayı iki katmanlı bir **Meta-Öğrenme** süreci olarak açıklıyor.
  >
  > Üstteki bordo şeride bakalım: Bu bizim bildiğimiz klasik ön-eğitim, yani **Dış Döngü (Outer Loop)**. Model internetten 300 milyar token okurken gradyan inişiyle ağırlıklarını sürekli güncelliyor ($\Delta\theta \neq 0$). İnternet metinlerinin içinde doğal olarak toplama işlemleri, kelime düzeltmeleri, çeviriler zaten var; model tek bir 'sonraki kelimeyi tahmin et' hedefiyle tüm bu örüntüleri ağırlıklarına işliyor.
  >
  > Eğitim bittiğinde ağırlıklar tamamen donduruluyor. Alttaki üç lacivert kutu ise **İç Döngü (Inner Loop)**, yani *In-Context Learning*. Artık gradyan güncellemesi yok ($\Delta\theta = 0$). Siz modele bağlam içinde örneğin 3 toplama örneği, 3 harf düzeltme örneği ya da 3 İngilizce-Türkçe çeviri verdiğinizde, model tek bir ileri yayılım (*forward pass*) içinde örüntüyü yakalayıp ilgili beceriyi anında aktive ediyor."
- **Geçiş:** *"Şimdi en sağdaki İngilizce-Türkçe çeviri örneği (`cheese => peynir`) üzerinden bu bağlam içi ayarların adım adım nasıl çalıştığına bakalım."*

---

### Slayt 5 — Bağlam İçi Öğrenme: Ağırlık Güncellemeden Görev Çözmek (~1.5 dk)
- **Bu Slaytın Tek Mesajı:** Zero-Shot, One-Shot ve Few-Shot ayarlarının üçünde de ağırlıklar sabit kalır ($\Delta\theta = 0$); yalnızca prompt'taki örnek sayısı değişir.
- **Nereye İşaret Etmeli?** Soldan sağa 3 sütundaki gri prompt kutularında artan örnek sayısına (`0` $\rightarrow$ `1` $\rightarrow$ `3+`) ve en üstteki `Δθ = 0` şeridine işaret et.
- **Konuşma Metni:**
  > "Aynı çeviri örneğini — yani `'cheese'` kelimesinin Türkçesini (`'peynir'`) bulmayı — üç bağlam içi ayarda adım adım görelim. Üçünün de ortak noktası üstte yazdığı gibi **hiçbir ağırlık güncellemesi olmamasıdır ($\Delta\theta = 0$)**:
  >
  > - **1. Zero-Shot ($K=0$):** Modele yalnızca *'İngilizce'den Türkçe'ye çevir'* talimatını ve soruyu (`cheese => ?`) veriyoruz. Hiç örnek olmadığı için modelin nasıl bir formatla yanıt vereceği belirsiz kalabiliyor; bazen insanlar için bile zor bir ayar.
  > - **2. One-Shot ($K=1$):** Talimatın altına tam **1 örnek** (`sea otter => su samuru`) ekliyoruz. Yazarlar bunun insanlara bir görevi tarif etme biçimine en yakın, en adil kıyaslama olduğunu vurguluyor.
  > - **3. Few-Shot ($K=10\text{–}100$):** 2048 tokenlık bağlam penceresine sığdığı kadar örnek ekleyip soruyu soruyoruz. Model örüntüyü çok daha net kavrıyor."
- **Geçiş:** *"Peki aynı çeviri örneği geleneksel Fine-Tuning yönteminde nasıl çözülürdü? İkisi arasındaki farkı yan slaytta adım adım görelim."*

---

### Slayt 6 — Geleneksel Fine-Tuning Adım Adım Nasıl Çalışır? (Kıyaslama) (~1.5 dk)
- **Bu Slaytın Tek Mesajı:** Fine-Tuning'de her örnekten sonra hata hesaplanıp ağırlıklar ($\theta$) binlerce kez değiştirilir; çıkan model sadece o görevi yapar.
- **Nereye İşaret Etmeli?** Soldaki akışta kırmızı kenarlı **Gradyan Güncellemesi** adımlarına işaret et ve bir önceki slaytta bunların hiçbirinin olmadığını vurgula.
- **Konuşma Metni:**
  > "Aynı çeviri görevini geleneksel **Fine-Tuning** ile çözmek istediğimizde süreç tamamen değişiyor. Soldaki akışa bakalım:
  >
  > - **Adım 1:** İlk örnek (`sea otter => su samuru`) modele veriliyor, hata hesaplanıyor ve **gradyan güncellemesiyle modelin ağırlıkları ($\theta$) değiştiriliyor**.
  > - **Adım 2 ve 3:** İkinci örnek, üçüncü örnek derken bu işlem **1.000 ile 100.000 etiketli örnek** boyunca tekrarlanıyor ve ağırlıklar sürekli değişiyor.
  > - **Adım 4 (Test):** Eğitim bittiğinde artık talimat yazmaya gerek kalmadan `cheese =>` soruyoruz; çünkü model artık yalnızca çeviri yapmaya uzmanlaşmış durumda.
  >
  > Sağda gördüğünüz gibi temel fark bu: Fine-Tuning'de $\Delta\theta \neq 0$ ve her görev için yeni eğitim gerekir; GPT-3'te ise $\Delta\theta = 0$ ve tek modelle anında başka bir göreve geçebiliyoruz. Yazarlar bu makalede GPT-3'e hiç Fine-Tuning uygulamamış, sadece kıyaslama sınırı olarak kullanmış."
- **Geçiş:** *"Şimdi bu işin mutfağına, yani GPT-3'ün mimarisine ve ölçeğine bakalım."*

---

### Slayt 7 — GPT-3 Mimarisi ve Ölçeklenen Model Ailesi *(Tablo 1)* (~1.5 dk)
- **Bu Slaytın Tek Mesajı:** GPT-3 yeni bir mimari devrimi değil, GPT-2 mimarisinin devasa ölçeklenmesidir; büyüdükçe Batch büyür, Learning Rate küçülür.
- **Nereye İşaret Etmeli?** Tablodaki en alt satıra (**GPT-3 175B**) ve son iki sütundaki zıt yöne (**Batch Size: 0.5M $\rightarrow$ 3.2M** vs. **Learning Rate: $6.0\times 10^{-4} \rightarrow 0.6\times 10^{-4}$**).
- **Konuşma Metni:**
  > "İlginç bir gerçekle başlayalım: GPT-3 radikal biçimde yeni bir mimari icat etmiyor. İskeleti doğrudan **GPT-2** ile aynı — yalnızca çözücü (*Decoder-Only*) otoregresif bir Transformer, 2048 tokenlık bağlam penceresi ve *Byte-Level BPE* tokenizer kullanıyor. Tek mimari fark, katmanlar arasında bir tam yoğun (*dense*), bir yerel bantlı seyrek (*locally banded sparse*) dikkat mekanizmasının dönüşümlü kullanılması.
  >
  > Makalede ölçeğin etkisini görmek için 125 milyondan 175 milyara kadar 8 farklı model eğitilmiş; burada tabloyu sadeleştirmek için 4 temsilci boyutu koydum. Hepsi sabit **300 milyar token** ile eğitilmiş.
  >
  > Tablodaki en önemli mühendislik detayı son iki sütun: Model büyüdükçe **Batch Size** 0.5 milyondan 3.2 milyona çıkarken, **Learning Rate** 10 kat düşürülüyor. Bunun teorik sebebi *Gradient Noise Scale*: devasa ağırlık matrislerinde büyük adım atmak eğitimi patlatır, büyük batch ise gradyan gürültüsünü dengeler."
- **Geçiş:** *"Peki bu 175 milyar parametreli dev model tek bir GPU'ya sığmadığına göre pratikte nasıl eğitildi? Hemen bakalım."*

---

### Slayt 8 — 175 Milyar Parametreli Dev Model Nasıl Eğitildi? (~1 dk)
- **Bu Slaytın Tek Mesajı:** 175B model tek GPU'ya sığmadığı için Microsoft'un V100 kümesinde iki yönlü model paralelliğiyle (katman + matris bölme) ve büyük batch / küçük adım dengesiyle eğitilmiştir.
- **Nereye İşaret Etmeli?** Ortadaki 3 sütunu (**Donanım Altyapısı**, **İki Yönlü Model Paralelliği**, **Eğitim Dengesi**) soldan sağa hızlıca özetle.
- **Konuşma Metni:**
  > "Bu ölçekte bir modeli eğitmek ciddi bir sistem mühendisliği gerektiriyor. 175 milyar parametreli model tek bir ekran kartının belleğine sığmadığı için eğitim **Microsoft'un yüksek bant genişlikli V100 GPU kümesi** üzerinde yapılmış.
  >
  > Bellek taşmasını önlemek için **iki yönlü model paralelliği** uygulanmış: Model hem katmanlar boyunca (derinlik) hem de matris çarpımlarının içinde (genişlik) birden fazla GPU'ya bölünmüş. Eğitim dengesini korumak için de büyük modelde batch boyutu 3.2M tokene çıkarılırken, öğrenme oranı 0.6×10⁻⁴'e düşürülmüş. Toplamda 3,640 PF-günlük bu eğitim ancak bu dengeyle kararlı biçimde tamamlanabilmiş."
- **Geçiş:** *"Donanımı ve mimariyi gördük; şimdi bu modele verilen 300 milyar tokenlık eğitim verisinin nasıl hazırlandığına bakalım."*

---

### Slayt 9 — 45 TB Ham İnternet Verisinden 570 GB Temiz Derleme *(Tablo 2)* (~1.5 dk)
- **Bu Slaytın Tek Mesajı:** Ham internet çok gürültülüdür; veriler boyutlarıyla değil kaliteleriyle orantılı örneklenir (Wikipedia 3.4 kez, Common Crawl 0.44 kez).
- **Nereye İşaret Etmeli?** Tablodaki ilk satır (**Common Crawl: 410B token $\rightarrow$ 0.44 kez**) ile son satır (**Wikipedia: 3B token $\rightarrow$ 3.4 kez**) arasındaki zıtlığa işaret et.
- **Konuşma Metni:**
  > "Ham internet verisi — yani 45 terabaytlık *Common Crawl* — spam, bozuk kod ve tekrarlarla doludur. Yazarlar önce WebText, Wikipedia ve kitapları 'kaliteli' kabul eden bir sınıflandırıcı eğitip Common Crawl'ı **45 TB'tan 570 GB'a** indiriyor ve kopya belgeleri (*MinHashLSH*) temizliyor. Burada sert bir eşik yerine olasılıksal **Pareto seçimi ($\alpha=9$)** kullanıyorlar ki düşük puanlı ama farklı alanlardan gelen çeşitlilik tamamen kaybolmasın.
  >
  > Tabloda asıl dikkat etmemiz gereken mantık sağ sütun: Veri setleri boyutlarına göre değil, **kalitelerine göre** örnekleniyor. 410 milyar tokenlık Common Crawl'ın eğitim boyunca yarısı bile bitmezken (**0.44 epoch**), sadece 3 milyar tokenlık İngilizce Wikipedia tam **3.4 kez** okunuyor. Yani yazarlar daha kaliteli veri uğruna Wikipedia'ya hafifçe fazla uyum sağlamayı bilinçli olarak göze alıyor."
- **Geçiş:** *"Peki bu devasa veriyle eğitilen GPT-3'te örnek sayısını (0-Shot, 1-Shot, Few-Shot) artırmak gerçek benchmark skorlarını nasıl etkiliyor?"*

---

### Slayt 10 — Örnek Sayısı ($K$) Başarımı Nasıl Etkiliyor? (~1.5 dk)
- **Bu Slaytın Tek Mesajı:** Bağlamdaki örnek sayısı arttıkça (0S $\rightarrow$ 1S $\rightarrow$ FS) GPT-3 görev formatını kavrar ve birçok görevde ince ayarlı (*fine-tuned*) modelleri yakalar veya geçer.
- **Nereye İşaret Etmeli?** Tabloda **WebQuestions (`%14.4 → %41.5`)** sıçramasına, **LAMBADA (`%76.2 → %72.5 → %86.4`)** düşüş-yükselişine ve **TriviaQA (`%68.0 → %71.2`)** satırına.
- **Konuşma Metni:**
  > "Slayt 5'te kavram olarak gördüğümüz Zero-Shot, One-Shot ve Few-Shot ayarlarının gerçek görev skorlarına etkisini bu tabloda yan yana görüyoruz. Tablodan üç önemli çıkarım yapabiliriz:
  >
  > 1. **Format öğrenme sıçraması:** **WebQuestions** (`%14.4 → %41.5`) ve **Natural Questions** (`%14.6 → %29.9`) görevlerinde örnek sayısı arttıkça skor 2–3 katına fırlıyor. Çünkü model cevabı bilse bile Zero-Shot'ta beklenen kısa yanıt formatını bilemiyor; örnekler formatı öğretiyor.
  > 2. **1-Shot gürültüsü istisnası:** **LAMBADA**'da ilginç bir durum var: One-Shot (`%72.5`), Zero-Shot'tan (`%76.2`) biraz düşük kalıyor. Çünkü yapay boşluk doldurma formatını tek örnekle anlamak gürültü yaratıyor; ama 15 örneğe çıkınca format çözülüyor ve **`%86.4`** ile rekor geliyor.
  > 3. **Tek örnekle SOTA yakalamak:** **TriviaQA**'da modelin önünde hiçbir arama motoru yok. Bilgi ön-eğitimde ağırlıklara işlendiği için tek bir örnekle arama yapan Fine-Tuned RAG modelini (`%68.0`) yakalıyor, Few-Shot'ta (`%71.2`) geçiyor."
- **Geçiş:** *"Burada tabloda $K=15\text{–}64$ gibi farklı örnek sayıları gördük. Peki neden her görevde aynı sayıda örnek verilmiyor?"*

---

### Slayt 11 — Neden Her Görevde Aynı Sayıda Örnek Verilmiyor? (~1 dk)
- **Bu Slaytın Tek Mesajı:** GPT-3'ün tek seferde okuyabildiği alan 2.048 tokenla (~3 sayfa metin) sınırlıdır; bu yüzden kısa görevlere 64 örnek sığarken uzun paragraflı görevlere daha az örnek verilebilir.
- **Nereye İşaret Etmeli?** Alttaki iki kutuya (**Kısa Görevler $\rightarrow$ Çok Örnek Sığar** vs. **Uzun Görevler $\rightarrow$ Az Örnek Sığar**) işaret et.
- **Konuşma Metni:**
  > "Sunumda akla gelebilecek çok doğal bir soru var: *'Neden her testte aynı sayıda örnek — mesela hep 64 örnek — vermiyoruz?'*
  >
  > Sebebi çok basit: GPT-3'ün tek seferde görebildiği çalışma alanı sabit ve **2.048 token**, yani yaklaşık **1.500 kelime (3 sayfa metin)** ile sınırlı. Modele gösterdiğimiz örneklerin tamamı ve yeni soracağımız soru hep birlikte bu 3 sayfalık kutuya sığmak zorunda.
  >
  > Dolayısıyla altta gördüğünüz gibi **TriviaQA** gibi tek cümlelik kısa sorularda 64 örnek bu alana rahatça sığarken; **SuperGLUE** gibi uzun okuma parçaları içeren görevlerde alan hemen dolduğu için mecburen daha az örnek (genelde 8–32 arası) veriliyor. Yazarlar da her görev için bu limite sığan en iyi $K$ değerini doğrulama setinde deneyerek seçiyor."
- **Geçiş:** *"Şimdi SuperGLUE gibi uzun ve karmaşık dil anlama görevlerinde GPT-3'ün ne yaptığına bakalım."*

---

### Slayt 12 — Veri Verimliliği ve İlk Çatlak: SuperGLUE (~1.5 dk)
- **Bu Slaytın Tek Mesajı:** GPT-3 sadece 8 bağlam içi örnekle 125K etiketli BERT-Large'ı geçer (71.8 vs 69.0), ama WiC görevinde (%49.4) tamamen yazı-tura düzeyinde kalır.
- **Nereye İşaret Etmeli?** Şekil 3.8'in **sağ panelinde** turuncu eğrinin $K=8$ çizgisinden önce kesikli `Fine-tuned BERT Large` çizgisini geçmesine işaret et.
- **Konuşma Metni:**
  > "SuperGLUE, 8 zorlu dil anlama görevinden oluşan standart bir test paketi. Sağdaki grafiğe bakalım: Yatay eksen bağlama koyduğumuz örnek sayısı $K$. GPT-3 görev başına **8'den bile az örnekle**, tam 125.000 etiketli örnekle fine-tune edilmiş **BERT-Large'ı (69.0)** geride bırakıyor ve ortalama **71.8** alıyor. Bu inanılmaz bir veri verimliliği.
  >
  > Fakat bu slaytta kırmızıyla vurguladığım **büyük bir tezat** var: Aynı paketteki COPA (%92) ve ReCoRD (91.1) görevlerinde neredeyse en iyi modellere yetişirken, aynı kelimenin iki farklı cümlede aynı anlamda kullanılıp kullanılmadığını soran **WiC** görevinde **%49.4** alıyor — yani resmen yazı-tura atıyor! Bunun yapısal sebebini birazdan sınırlılıklar kısmında göreceğiz."
- **Geçiş:** *"Peki GPT-3 bu başarıları gerçekten bir mantık yürüterek mi yapıyor, yoksa internetten ezberleyerek mi? Yazarlar bunu sentetik görevlerle test ediyor."*

---

### Slayt 13 — Ezberliyor mu, Hesaplıyor mu? Aritmetik ve Kelime Testleri (~1.5 dk)
- **Bu Slaytın Tek Mesajı:** Aritmetikte 13B $\rightarrow$ 175B arasında ani sıçrama vardır ve bu ezber değildir (<%1 eşleşme + "elde var 1" hataları); ama kelimeyi tersten okuma (%0.44) BPE yüzünden çöker.
- **Nereye İşaret Etmeli?** Şekil 3.10'da 13B'den 175B'ye fırlayan mavi/turuncu/yeşil (2 ve 3 basamaklı) eğrilere işaret et.
- **Konuşma Metni:**
  > "Akla ilk gelen itiraz şudur: *'Acaba GPT-3 bu toplama-çıkarma işlemlerini internetten ezberlemiş olamaz mı?'* Sağdaki grafikte 13B'ye kadar düşük giden doğruluğun 175B'de aniden fırladığını görüyoruz: 2 basamaklı toplama **%100**, 3 basamaklı toplama **%80.4**, çıkarma **%94.2**.
  >
  > Yazarlar bunun ezber olmadığını **iki somut kanıtla** gösteriyor: Birincisi, test edilen 2.000 adet 3 basamaklı işlemi eğitim verisinde birebir aramışlar; toplamada sadece **17 (%0.8)**, çıkarmada yalnızca **2 (%0.1)** eşleşme çıkmış. İkincisi, modelin yanlış yaptığı cevaplar rastgele değil — çoğunlukla insan gibi **'elde var 1'i unutma** hatası! Yani gerçekten algoritmik bir hesaplama girişiminde bulunuyor.
  >
  > Ancak 4–5 basamakta ve özellikle **kelimeyi tersten okuma** testinde (`stcejbo -> objects`) **%0.44** ile tamamen çöküyor. Çünkü BPE tokenizer kelimeleri harf harf değil, alt-kelime parçacıkları halinde görüyor."
- **Geçiş:** *"Sayılardan sonra bir de metin üretim kalitesine bakalım: İnsanlar GPT-3'ün yazdığı bir haberi ayırt edebiliyor mu?"*

---

### Slayt 14 — İnsan Gözüyle Ayırt Edilemeyen Metinler ve Tek Tanımdan Öğrenme (~1.5 dk)
- **Bu Slaytın Tek Mesajı:** 621 kişilik deneyde GPT-3 175B'nin yazdığı haberlerde insan tespiti %52'ye (yazı-tura sınırı) iner; ayrıca tek tanımdan uydurma kelimeleri doğru çekimleyebilir.
- **Nereye İşaret Etmeli?** Şekil 3.13'te yukarıdaki `control (86%)` çizgisinden aşağıda `random chance (50%)` çizgisine inen eğriye.
- **Konuşma Metni:**
  > "Yazarlar 621 katılımcıyla çok çarpıcı bir insan değerlendirmesi yapıyor: Gerçek haber başlıklarıyla ~200 ve ~500 kelimelik haberler ürettirip insanlara 'bunu insan mı yazdı, makine mi?' diye soruyorlar.
  >
  > Grafikte üstte gördüğünüz 160M parametreli kontrol modelinin haberlerini insanlar **%86–88** doğrulukla kolayca yakalıyor. Ama model büyüdükçe eğri dümdüz aşağı iniyor ve GPT-3 175B'de insan başarısı **%52'ye** düşüyor — yani yazı-tura atmakla (%50) neredeyse aynı.
  >
  > Buna ek olarak, *Novel Words* testinde hiç var olmayan `'screeg'` fiilinin tanımını bir kez okuyup *'We screeghed at each other...'* diyerek İngilizce geçmiş zaman çekimini doğru uygulaması ve SAT analojilerinde (%65.2) üniversite adayı ortalamasını (%57) geçmesi, üretimin kalitesini gösteriyor."
- **Geçiş:** *"İnternetten 45 TB veri toplayıp eğittik... Peki çok haklı bir bilimsel soru geliyor: Test soruları eğitim verisine karışmış, yani model kopya çekmiş olabilir mi?"*

---

### Slayt 15 — Veri Kirlenmesi (Data Contamination): Model Kopya Çekti mi? (~1.5 dk)
- **Bu Slaytın Tek Mesajı:** Temizlik kodundaki bir hata nedeniyle bazı test parçaları sızmış; yazarlar $N$-gram taramasıyla *Temiz vs. Kirli* kıyası yapmış ve genel başarının kopyadan gelmediğini göstermiştir.
- **Nereye İşaret Etmeli?** Şekil 4.2'de yatay **0% çizgisi** etrafında toplanan noktalara işaret et.
- **Konuşma Metni:**
  > "Bu slayt makalenin bilimsel dürüstlüğünü gösteriyor. Yazarlar eğitim öncesi test setlerini temizlemeye çalışmışlar ama koddaki bir hata (*bug*) yüzünden özellikle kitaplar gibi uzun belgelerde bazı çakışmalar eğitimde kalmış. Milyonlarca dolarlık eğitimi sıfırdan yapmak mümkün olmadığı için tüm testleri Spark ile $N$-gram çakışmasına sokup **Temiz (Clean)** ve **Kirli (Dirty)** diye ikiye ayırmışlar.
  >
  > Grafikte noktaların çoğunun **%0 fark çizgisi** etrafında toplandığını görüyoruz; yani kirli örnekleri çıkarsanız bile skor neredeyse değişmiyor. SQuAD ve DROP gibi testlerde kirlenme yüksek görünse de eğitimde sadece kaynak Wikipedia pasajı var, soru ve cevap yok. Gerçekten kirlenen **4 Wikipedia testi makaleden tamamen çıkarılmış**, hafif düşüş görülen **Winograd (-%2.6)** ve **PIQA (-%3/4)** ise tüm tablolarda yıldız (`*`) ile işaretlenmiş."
- **Geçiş:** *"Peki veri kirlenmesini eledik — şimdi en önemli soruya gelelim: GPT-3 bu kadar güçlüyken WiC'te, ANLI'da, kelime ters çevirmede neden çöktü?"*

---

### Slayt 16 — GPT-3 Nerede ve Neden Çöküyor? *(Tablo 3)* (~1.5 dk)
- **Bu Slaytın Tek Mesajı:** Çöküşler tesadüf değil; tek yönlü otoregresif dikkat, her tokena eşit kayıp (MLE) ve fiziksel dünya (*grounding*) eksikliğinin doğrudan sonucudur.
- **Nereye İşaret Etmeli?** Tablodaki **1. satıra (Tek yönlü dikkat)** ve alttaki **Açık bilimsel soru** şeridine.
- **Konuşma Metni:**
  > "Makalenin 5. bölümü çok dürüst bir öz-eleştiri sunuyor ve 4 yapısal nedeni netleştiriyor:
  >
  > 1. **Tek yönlü (otoregresif) dikkat:** GPT-3 yalnızca soldan sağa bakar; BERT veya T5 gibi çift yönlü dikkat mekanizması yoktur. İki cümleyi geri dönüp karşılıklı kıyaslayamadığı için **WiC (%49.4)**, **ANLI (%40.2)** ve tersten okumada (**%0.44**) zorlanıyor.
  > 2. **Her tokena eşit kayıp (MLE):** Sonraki kelime tahmini `'the'` bağlacıyla kritik bir mantık kelimesini aynı ağırlıkta görür ve kullanıcı niyetini bilmez.
  > 3. **Fiziksel dünya (*grounding*) yokluğu:** Görüntü veya fizik deneyimi olmadığı için *'Peyniri buzdolabına koyarsam erir mi?'* gibi basit fizik sorularında hata yapabilir.
  > 4. **Maliyet:** Testte few-shot olsa da eğitimde 300B token ister ve 175B parametrede çalıştırmak pahalıdır.
  >
  > Alttaki soru ise hâlâ araştırılan derin bir tartışma: GPT-3 çıkarımda gerçekten **sıfırdan yeni bir görev mi öğreniyor**, yoksa eğitimde gördüğü görevi mi **tanıyıp çağırıyor**?"
- **Geçiş:** *"Teknik sınırlılıkların yanında, bu kadar büyük bir dil modelinin toplumsal etkileri de makalede geniş yer tutuyor."*

---

### Slayt 17 — Toplumsal Etkiler: Önyargı, Kötüye Kullanım ve Enerji (~1.5 dk)
- **Bu Slaytın Tek Mesajı:** İnternet ölçekli veri önyargıları taşır (%83 erkek meslek eğilimi), %1 hata kötüye kullanımda hâlâ insan denetimi gerektirir, enerji ise çıkarımda şaşırtıcı derecede düşüktür (~0.4 kWh/100 sayfa).
- **Nereye İşaret Etmeli?** 3 sütunu dengeli şekilde geç: Önyargıdaki **-1.11 $\rightarrow$ -2.14** sıçraması ve enerjideki **0.4 kWh** rakamı akılda kalıcıdır.
- **Konuşma Metni:**
  > "Yazarlar üç toplumsal boyutu nicel olarak ölçmüş:
  >
  > **Önyargı:** İnternet verisi internet önyargılarını taşıyor. Test edilen 388 mesleğin **%83'ü** erkek zamiriyle eşleşiyor. Daha da çarpıcısı, mesleğin başına `'yetkin' (competent)` sıfatı eklendiğinde erkek lehine önyargı iki kat derinleşiyor (`-1.11`'den `-2.14`'e). Irk ve din analizlerinde de benzer toplumsal kalıplar görülüyor.
  >
  > **Kötüye kullanım:** Oltalama ve dezenformasyonu ucuzlatma riski büyük; ancak 2020 itibarıyla çıktılardaki ~%1'lik hata oranı bile tam otonom botları kısıtlıyor, hâlâ insan filtresi gerekiyor. İnsanlar %52 ile ayırt edemediği için otomatik tespit araçları şart.
  >
  > **Enerji:** Eğitim maliyeti 3,640 PF-gün ile çok yüksek, fakat model bir kez eğitilip yıllarca yeniden eğitilmeden kullanıldığı için bu maliyet amorti ediliyor. Eğitilmiş 175B modelden **100 sayfa metin üretmek sadece ~0.4 kWh** elektrik harcıyor."
- **Geçiş:** *"Şimdi yüksek lisans perspektifiyle makaleyi bugüne bağlayalım: 2020'deki o eksikliklere ne oldu?"*

---

### Slayt 18 — 2020'den Bugüne: GPT-3'ün Eksikleri Hangi Devrimleri Doğurdu? (~1.5 dk)
- **Bu Slaytın Tek Mesajı:** GPT-3'ün Bölüm 5'te itiraf ettiği 4 eksik, 2022–2026 arasındaki 4 büyük yapay zekâ devrimini doğrudan tetikledi.
- **Nereye İşaret Etmeli?** 4 maddede soldaki "2020 eksiği" $\rightarrow$ sağdaki "modern çözüm" eşleşmelerini net vurgula.
- **Konuşma Metni:**
  > "Bu slayt makalenin tarihsel vizyonunu özetliyor. Az önce Slayt 16'da gördüğümüz 4 sınırlılık, sonraki 5 yılın neredeyse bütün büyük ML devrimlerini doğurdu:
  >
  > - **MLE hedefinin kullanıcı niyetini bilmemesi** $\rightarrow$ 2022'de **InstructGPT ve RLHF** ile aşıldı ve **ChatGPT** ortaya çıktı.
  > - **Çok basamaklı aritmetik ve mantık çöküşü** $\rightarrow$ Hesabı tek ileri geçişe sıkıştırmak yerine ara adımlara yayan **Chain-of-Thought** yaklaşımını doğurdu.
  > - **175B parametreye 300B token dengesi** (~1.7 token/parametre) $\rightarrow$ 2022'de **Chinchilla Yasası** ile revize edildi; optimal oranın parametre başına ~20 token olduğu kanıtlandı.
  > - **Fiziksel dünya eksikliği** $\rightarrow$ Bugün kullandığımız **GPT-4o ve Gemini** gibi çok modlu (*multimodal*) modellerle kapatılmaya çalışılıyor."
- **Geçiş:** *"Peki 2020'de yazılan bu makale bugünkü modern modellerle karşılaştırıldığında nerede duruyor? Bir de ona bakalım."*

---

### Slayt 19 — 2020'deki GPT-3 ile Bugünün Modelleri Arasında Ne Değişti? (~1.5 dk)
- **Bu Slaytın Tek Mesajı:** 6 yılda veri, bağlam penceresi, akıl yürütme ve çok modluluk katlanarak gelişti; ancak hepsinin çekirdeğinde hâlâ GPT-3'ün kurduğu "ön-eğitim + bağlam içi öğrenme" paradigması var.
- **Nereye İşaret Etmeli?** Solda 2020 sınırlarını (2.048 token, tek adımda tahmin), sağda bugünün çözümlerini (128K–1M+ bağlam, test-zamanı akıl yürütme ve araç kullanımı) karşılıklı göster.
- **Konuşma Metni:**
  > "Sonuçta bu makale 2020 yılında yazıldı; aradan geçen sürede modeller çok değişti. Bu kıyaslamayı 4 başlıkta netleştirebiliriz:
  >
  > 1. **Veri ve Verimlilik:** GPT-3 300 milyar token görmüştü ve her tokenda 175B parametrenin tamamını çalıştırıyordu. Bugün 15 trilyon+ tokenla eğitilen ve *Mixture-of-Experts* ile her tokenda sadece küçük bir alt kümeyi aktive eden çok daha verimli modeller var.
  > 2. **Bağlam Penceresi:** GPT-3'te sığdırabildiğimiz alan sadece 2.048 tokendı (3–4 sayfa). Bugün 128 bin ile 1 milyon+ token arası bağlamla koca kitapları veya kod depolarını tek seferde verebiliyoruz.
  > 3. **Akıl Yürütme ve Araçlar:** GPT-3'ün zorlandığı çok basamaklı aritmetik ve güncel bilgi sorunu, test anında adım adım düşünen *reasoning* modelleriyle (o1/o3, R1) ve kod çalıştırma/web arama araçlarıyla aşıldı.
  > 4. **Çok Modluluk ve Erişilebilirlik:** Artık metinle birlikte görüntü ve sesi doğal işleyen (GPT-4o, Gemini) ve Llama/DeepSeek gibi açık ağırlıklı modeller standart hale geldi.
  >
  > Ama alttaki nokta çok önemli: Teknoloji ne kadar ilerlerse ilerlesin, hepsinin temelinde hâlâ bu makalenin kanıtladığı *'büyük ön-eğitim + bağlam içi öğrenme'* fikri yatıyor."
- **Geçiş:** *"Toparlamak gerekirse son slaydımızda makalenin kalıcı katkıları ve tartışma sorularımızla bitirelim."*

---

### Slayt 20 — Temel Çıkarımlar ve Tartışma Soruları (~1 dk)
- **Bu Slaytın Tek Mesajı:** GPT-3 gradyansız adaptasyonu kanıtladı, ölçekleme yasasını doğruladı ve veri kirlenmesi/etikte şeffaflık standardı koydu.
- **Konuşma Metni:**
  > "Özetlersek Brown ve arkadaşlarının 2020 çalışması üç kalıcı miras bıraktı: Tek bir dev modelin ağırlık güncellemeden (*in-context learning*) rekabetçi sonuçlar verebileceğini kanıtladı, güç yasası ölçeklemesinin devamlılığını gösterdi ve veri kirlenmesi ile önyargı analizinde dürüst bir bilimsel standart belirledi.
  >
  > Sağda iki açık tartışma sorusu bıraktım; dinlediğiniz için çok teşekkür ederim, sorularınızı alabilirim."

---

## Hocanın veya Sınıfın Sorabileceği 7 Kritik Soru ve Hazır Cevaplar

1. **"175B model için $6 \cdot N \cdot D$ formülü nereden geliyor?"**  
   İleri yayılımda (*forward pass*) her aktif parametre her token için 1 çarpma + 1 toplama yapar = **2 FLOP**. Geri yayılımda hem ağırlıkların hem aktivasyonların türevi alındığı için bunun 2 katı (**4 FLOP**) eklenir. Toplamda token ve parametre başına **6 FLOP** harcanır. *(Attention bu boyutta toplamın %10'unun altında kaldığı için makalede ihmal edilmiştir.)*

2. **"Common Crawl temizliğinde neden sabit bir eşik yerine Pareto ($\alpha=9$) kullandılar?"**  
   Sert bir eşik (örneğin skor > 0.8) koysalardı veri seti yalnızca Wikipedia ve WebText'e çok benzeyen metinlerle sınırlı kalırdı. Pareto dağılımıyla olasılıksal seçim yaparak ağırlıklı olarak yüksek kaliteli belgeleri tutarken, düşük puanlı ama farklı alanlardaki belgelerden de az miktarda alıp konu çeşitliliğini ve dağılım dışı (OOD) genellemeyi korudular.

3. **"Wikipedia'nın 3.4 kez tekrar okunması ezbere (*overfitting*) yol açmadı mı?"**  
   Yazarlar bunu bilinçli bir takas (*trade-off*) olarak kabul ediyor: biraz tekrar pahasına çok daha yüksek veri kalitesi kazanıyorlar. Ayrıca 300B token toplamda o kadar büyük ki, 175B modelde bile eğitim ve doğrulama kaybı arasındaki fark neredeyse hiç açılmamış.

4. **"LAMBADA görevinde One-Shot (%72.5) neden Zero-Shot'tan (%76.2) düşük çıktı?"**  
   Zero-shot'ta model doğal paragraf devamı yazıyor. One-shot ve Few-shot'ta ise görevi yapay bir boşluk doldurma formatına (`... friend ____. -> Bob`) sokmuşlar. Tek bir örnek ($K=1$) modele bu yeni formatı öğretmeye yetmeyip gürültü yaratmış; 15 örneğe çıkınca formatı kavrayıp %86.4'e fırlamış.

5. **"Aritmetikte %80–%100 almasını internetten ezberlemediğini nereden biliyoruz?"**  
   İki kanıt var: Test edilen 2.000 adet 3 basamaklı işlemin eğitim verisinde birebir eşleşme oranı %1'in altında (toplamada 17 / %0.8, çıkarmada 2 / %0.1). İkincisi, modelin hataları rastgele sayı atmak yerine "elde var 1'i unutma" şeklinde hesaplama hataları.

6. **"GPT-3 neden SuperGLUE'da COPA %92 alırken WiC (%49.4) ve Tersten Kelime (%0.44) görevlerinde çöktü?"**  
   İki temel sebep var: (1) GPT-3 soldan sağa tek yönlü (*otoregresif*) çalıştığı için BERT gibi iki cümleyi karşılıklı geriye dönüp kıyaslayamıyor (WiC ve ANLI'nın çöküş sebebi). (2) Kelimeyi tersten okumada ise BPE tokenizer kelimeyi harflere değil ~0.7 kelimelik parçalara böldüğü için tek ileri yayılımda harfleri tersine çeviremiyor.

7. **"Bugünkü bilgiyle (Chinchilla Yasası) bakınca GPT-3 verimli eğitilmiş miydi?"**  
   Hayır. GPT-3, 175B parametreye karşılık yalnızca 300B token — yani parametre başına yaklaşık **1.7 token** — görerek veri açısından az eğitilmiş (*undertrained*) kaldı. 2022'deki Chinchilla çalışması aynı hesaplama bütçesinde parametre başına yaklaşık **20 token** kullanmanın çok daha verimli olduğunu gösterdi (70B Chinchilla, 1.4T tokenla 175B GPT-3'ü geçti).
