# Türkiye'nin EURO 2024 Performansı: Olay Verisiyle Takım ve Oyuncu Analizi

<img src="assets/statsbomb_logo.png" alt="StatsBomb" width="180">

Türkiye'nin EURO 2024'teki 5 maçının StatsBomb olay verisiyle incelenmesi: şans kalitesi (xG), şut profili, oyun kurulumu (pas ağları), oyuncu katkıları ve pres.

![Türkiye ve rakiplerin şut haritası](figures/sut_haritasi.png)

| Maç | Aşama | Skor | Türkiye xG | Rakip xG |
|---|---|---|---|---|
| Türkiye – Gürcistan | Grup | 3–1 | 2.40 | 1.58 |
| Türkiye – Portekiz | Grup | 0–3 | 0.78 | 1.90 |
| Çekya – Türkiye | Grup | 1–2 | 1.22 | 1.41 |
| Avusturya – Türkiye | Son 16 | 1–2 | 0.88 | 2.49 |
| Hollanda – Türkiye | Çeyrek final | 2–1 | 1.18 | 0.72 |

---

## Özet: 5 ana bulgu

1. **Sonuçlar şans kalitesinin üzerinde.** Türkiye 5 maçta 6.46 xG üretti, rakiplere 8.10 xG izin verdi. Grup aşamasında beklenen puan 3.59 iken gerçek puan 6 oldu. En büyük sapma Avusturya maçı: xG'ye göre 90 dakikada kazanma olasılığı %8 olan maç kazanıldı.
2. **Şut kalitesi düşük.** Şutların %44'ü ceza sahası dışından ve bu şutlar şut başına ortalama 0.040 xG üretti. Türkiye'nin şut başına xG'si 0.090, rakiplerinki 0.116.
3. **Oyun Hakan Çalhanoğlu ve sol koridor üzerinden kuruldu.** Hakan Çalhanoğlu oynadığı 4 maçın 3'ünde en çok pas atan oyuncu (takım paslarının %17–18'i). Ferdi Kadıoğlu ise 3 maçta en güçlü pas bağlantılarının içinde.
4. **Şans yaratmada Arda Güler ve Ferdi Kadıoğlu öne çıkıyor.** İkisi de 90 dakikada 2'den fazla şut pası veriyor; Arda Güler'in hazırladığı pozisyonların kalitesi (xA) daha yüksek.
5. **Türkiye yüksek pres yapan bir takım değildi.** Pres aksiyonlarının %21'i, top kazanımlarının %26'sı hücum üçte birinde. Turnuva PPDA'sı 14.17. Pres yoğunluğu maça göre çok değişti.

> Tüm sayılar koddan üretilmiştir. Tam çıktı: [`outputs/sonuclar.txt`](outputs/sonuclar.txt).
> 5 maç küçük bir örneklemdir; bulgular bu turnuvayı betimler, genellenmemelidir (bkz. [Sınırlılıklar](#sınırlılıklar)).

---

## Teknik ekip için çıkarımlar

Aşağıdakiler 5 maçlık veriye dayanan çalışma hipotezleridir. Karar vermeden önce daha geniş bir maç setiyle doğrulanmalıdır.

1. **Şut seçimi: ceza sahasına girmeden şut çekme eğilimi.**
   - *Kanıt:* Şutların %44'ü ceza sahası dışından ve bu şutların ortalaması 0.040 xG. Rakiplerde bu oran %30. Uzaktan gelen 2 gol istisnai: Arda Güler'in golü 0.019 xG'lik bir şuttu, Kerem Aktürkoğlu'nun golü ise boş kaleye geldi.
   - *Çıkarım:* Aynı şut sayısıyla daha fazla xG üretmenin en kısa yolu, uzaktan şut yerine ceza sahasına girişi (pas ve top taşıma) çalışmak. Uzaktan şut oranı, maç içinde ve maç sonrası izlenecek basit bir gösterge olabilir.

2. **Önde olunca geri çekilme.**
   - *Kanıt:* Avusturya maçında Türkiye 1. dakikadan itibaren öndeydi. Maç boyunca 21 şuta karşı 6 şut çekti, 2.49 xG'ye karşı 0.88 xG üretti. Pres turnuvadaki en derin seviyedeydi (ortalama x 45.6) ve PPDA en yüksekti (20.5). xG'ye göre bu maçı kazanma olasılığı %8'di.
   - *Çıkarım:* Skoru koruma planı yalnızca derin savunmaya dayanmamalı; topa sahip olma süreleri ve rakip yarı sahada belirli pres tetikleyicileri içermeli. Bu maçta tamamen geri çekilmek rakibe çok sayıda tehlikeli pozisyon verdi. *Bu tek maçlık bir kanıt; önde olunan diğer dönemlerle test edilmeli.*

3. **Şans yaratmanın iki oyuncuya bağımlılığı.**
   - *Kanıt:* Takımın 51 şut pasının 21'i (%41) Ferdi Kadıoğlu ve Arda Güler'den geldi. İkisi de 90 dakikada 2'den fazla şut pası verirken üçüncü sıradaki Hakan Çalhanoğlu 0.96'da kaldı. Kadıoğlu, sol koridorda 3 maçta en güçlü pas bağlantılarının içinde.
   - *Çıkarım:* Rakip bu iki kanalı kapattığında ya da oyunculardan biri forma giyemediğinde alternatif üretim yolu sınırlı. İkinci bir yaratıcı kanal geliştirmek ve bu iki oyuncuya yönelik rakip önlemlerine karşı bir B planı hazırlamak öncelikli.

4. **Sonuçları performans gibi okumamak.**
   - *Kanıt:* Grupta 6 puan alındı; beklenen puan 3.59'du. 5 maç toplamında Türkiye 6.46 xG üretti, rakiplere 8.10 xG izin verdi. Rakipler şutlarının %60'ını ceza sahası içinden (altı pas hariç) çekti.
   - *Çıkarım:* Turnuvadaki başarı, üretilen ve izin verilen şans dengesinin üzerinde geldi. Performans değerlendirmesinde skor yerine xG farkı esas alınmalı. Ceza sahası savunması, yani rakibe ceza sahası içinden şut izni verilmesi, öncelikli gelişim alanı.

---

## Problem

Bir kulüp analistinin bir turnuva performansını değerlendirirken sorduğu beş soru:

1. Sonuçlar, üretilen ve izin verilen şans kalitesiyle uyumlu mu, yoksa şans veya bitiricilik etkisi var mı?
2. Türkiye şutlarını nereden ve hangi kalitede çekti?
3. Her maçta oyunu kim kurdu, hangi oyuncu bağlantıları öne çıktı?
4. xG, şut pası ve ileri taşıyan paslarda öne çıkan oyuncular kim?
5. Top kazanımları ve pres sahanın hangi bölgelerinde yoğunlaştı?

## Veri

- **Kaynak:** [StatsBomb Open Data](https://github.com/statsbomb/open-data), UEFA Euro 2024 (`competition_id=55`, `season_id=282`). Veri [`statsbombpy`](https://github.com/statsbomb/statsbombpy) ile çekilmiştir.
- **Olay verisi:** Her topa dokunma (pas, şut, pres, top kazanma vb.) zamanı, oyuncusu, saha koordinatı ve sonucuyla ayrı bir satırdır. Türkiye maçlarında maç başına 2.953 ile 3.837 arasında olay vardır.
- **Doğrulama:** Skorlar hem maç bilgisinden hem olaylardan (gol olan şutlar + kendi kalesine goller) sayılmış ve 5 maçta da birebir eşleşmiştir.
- **Saha koordinatları:** 120×80 birim. Her takımın olayları kendi hücum yönünde kaydedilir; x=120 rakip kaledir.

## Yöntem ve tanımlar

| Kavram | Tanım |
|---|---|
| **xG** | Bir şutun gol olma olasılığı (StatsBomb modeli: mesafe, açı, vücut bölümü, şut tipi, şut anındaki oyuncu konumları). Türkiye maçlarında penaltı olmadığı için xG = npxG. Kendi kalesine goller şut olmadığından xG'ye girmez; kıyas "şuttan gelen gol" ile yapılır. |
| **Sonuç olasılıkları / xPts** | Her şut, xG'si kadar olasılıkla gol olan bağımsız bir deneme sayılır. İki takımın gol dağılımları (Poisson-binom) birleştirilir ve olasılıklar simülasyonsuz, tam olarak hesaplanır. Beklenen puan = 3·P(G) + 1·P(B); yalnızca grup maçları için. |
| **Şut bölgeleri** | Resmi saha çizgileri: altı pas (x ≥ 114, 30 ≤ y ≤ 50), ceza sahası (x ≥ 102, 18 ≤ y ≤ 62), ceza sahası dışı. |
| **Pas ağı** | Maç başından Türkiye'nin **ilk oyuncu değişikliğine** kadar, **akan oyundaki başarılı paslar** (korner, serbest vuruş, taç, kale vuruşu, başlama vuruşu hariç). Düğüm = oyuncunun pas verdiği ve aldığı noktaların ortalaması; büyüklük = attığı pas. Çizgi = iki oyuncu arasında **en az 3 pas** (iki yön toplamı). |
| **Oynanan süre** | İlk 11, değişiklikler ve kırmızı kartlardan, devre uzatmaları dahil gerçek maç saatiyle. Kontrol: her maçta toplam oyuncu-dakikası = 11 × maç süresi. |
| **Per 90 ve eşik** | Metrik / dakika × 90. Az süreli oyuncuların uç değerlerini önlemek için **en az 180 dakika** (iki tam maç) oynayan 12 oyuncu sıralanır. |
| **Şut pası / asist / xA** | Şut pası: sonrasında doğrudan şut çekilen pas (İngilizce literatürde *key pass*; StatsBomb `pass_shot_assist`). Şut gol olursa bu pas asisttir (`pass_goal_assist`). xA (beklenen asist): şut paslarından doğan şutların xG toplamı. |
| **İleri taşıyan pas** | Başarılı akan oyun pası; topu rakip kale merkezine (120, 40) olan uzaklığa göre **en az %25** yaklaştırır ve **x ≥ 48**'den başlar. %25 kuralı sahanın her bölgesine göre ölçeklenir; x ≥ 48 koşulu kendi sahamızdaki baskısız uzun pasların listeyi şişirmesini önler. Tanım katı olduğundan mutlak değerler FBref gibi kaynaklardan düşüktür. |
| **Top kazanımı** | Başarılı Ball Recovery + sonucu "Won"/"Success In Play" olan Interception ve Tackle. "Success Out" (top oyun dışına çıkar) hariçtir. |
| **Pres** | StatsBomb "Pressure" olayları: topa sahip rakibe yakın mesafeden baskı. |
| **PPDA** | Rakibin kendi sahasının %60'ındaki akan oyun pasları / Türkiye'nin aynı bölgedeki savunma aksiyonları (tackle, interception, faul, geçilen mücadele). Düşük değer daha yoğun pres demektir. |

## Bulgular

### 1. Sonuçlar ve şans kalitesi (xG)

![xG akışı](figures/xg_akis.png)

| Rakip | Skor | xG | xGA | P(G) | P(B) | P(M) |
|---|---|---|---|---|---|---|
| Gürcistan | 3–1 | 2.40 | 1.58 | %57 | %21 | %22 |
| Portekiz | 0–3 | 0.78 | 1.90 | %8 | %22 | %69 |
| Çekya | 2–1 | 1.22 | 1.41 | %30 | %28 | %42 |
| Avusturya | 2–1 | 0.88 | 2.49 | %8 | %16 | %76 |
| Hollanda | 1–2 | 1.18 | 0.72 | %48 | %31 | %21 |

P(G), P(B) ve P(M), xG'ye göre 90 dakikalık galibiyet, beraberlik ve mağlubiyet olasılıklarıdır.

- **Uyumlu sonuçlar:** Gürcistan galibiyeti ve Portekiz mağlubiyeti şans kalitesiyle uyumlu.
- **Avusturya:** Türkiye 1. dakikada öne geçti, sonra geriye çekildi. Rakibe 21 şut ve 2.49 xG izin verdi, kendisi 6 şutla 0.88 xG üretti, ama maçı kazandı.
- **Hollanda:** Tersi oldu. Türkiye xG'de öndeydi ama kaybetti; yenen iki golden biri kendi kalesine gol.
- **5 maç toplamı:** Türkiye şutlardan 8 gol attı (6.46 xG). Şutlardan 6 gol yedi (8.10 xGA), artı 2 kendi kalesine gol.
- **Grup aşaması:** 6 puan alındı; beklenen puan 3.59.

Bu farkı tek başına "şans" diye okumamak gerek. Bitiricilik, kaleci performansı ve skor durumu da etkilidir. 5 maçla ve şut sonrası xG olmadan bunları ayırmak mümkün değil.

![xG ve goller](figures/xg_gol_karsilastirma.png)

### 2. Şut profili

![Şut haritası](figures/sut_haritasi.png)

| Bölge | TR şut (pay) | TR gol | TR xG/şut | Rakip şut (pay) | Rakip gol | Rakip xG/şut |
|---|---|---|---|---|---|---|
| Altı pas | 6 (%8) | 3 | 0.251 | 7 (%10) | 1 | 0.251 |
| Ceza sahası (altı pas hariç) | 34 (%47) | 3 | 0.108 | 42 (%60) | 5 | 0.136 |
| Ceza sahası dışı | 32 (%44) | 2 | 0.040 | 21 (%30) | 0 | 0.031 |

Tablodaki gol sayıları yalnızca şuttan gelen golleri içerir.

- **Uzaktan şut ağırlığı:** Türkiye, rakiplerinden çok daha sık ceza sahası dışından şut çekti. Şut başına xG'nin düşük kalmasının ana nedeni bu.
- **Uzaktan gelen 2 gol istisnai:**
  - Arda Güler'in Gürcistan'a golü 0.019 xG.
  - Kerem Aktürkoğlu'nun 90+7'deki golü ceza sahası dışından olmasına rağmen 0.47 xG; kale boştu. Bu, xG'nin yalnızca mesafeye bakmadığını gösteriyor.
- **Savunma tarafı:** Rakipler şutlarının %60'ını ceza sahası içinden (altı pas hariç) çekti ve bu bölgede Türkiye'den daha kaliteli pozisyon üretti.

### 3. Oyun kurulumu (pas ağları)

![Pas ağları](figures/pas_aglari.png)

| Maç | Pencere | Pas | En çok pas | En güçlü bağlantı |
|---|---|---|---|---|
| Gürcistan | 79' | 490 | Hakan Çalhanoğlu 85 | Hakan Çalhanoğlu–Kaan Ayhan 29 |
| Portekiz | devre arası | 139 | Hakan Çalhanoğlu 25 | Kaan Ayhan–Samet Akaydın 11 |
| Çekya | devre arası | 272 | İsmail Yüksek 42 | Mert Müldür–Salih Özcan 16 |
| Avusturya | 58' | 230 | Abdülkerim Bardakcı 34 | Abdülkerim Bardakcı–Merih Demiral 19 |
| Hollanda | 77' | 226 | Hakan Çalhanoğlu 38 | Abdülkerim Bardakcı–Samet Akaydın, Kaan Ayhan–Samet Akaydın, Arda Güler–Hakan Çalhanoğlu 13 |

"Pencere" ilk oyuncu değişikliğinin zamanı, "Pas" o pencere içindeki başarılı akan oyun pası sayısı.

- **Hakan Çalhanoğlu:** Oyunun merkezi. Avusturya maçında ilk 11'de değildi; o maçta oyun stoperler ve Orkun Kökçü üzerinden kuruldu.
- **Portekiz:** Hücum hattı kopuk. Orkun Kökçü ilk yarıda 4 pas attı ve hiçbir oyuncuyla 3 pas eşiğine ulaşmadı.
- **Avusturya:** Takım belirgin şekilde geride konumlandı. En ileri iki oyuncunun ortalama x konumu 72.7 ve 69.8; Gürcistan maçında bu değerler 91.0 ve 90.0.
- **Çekya:** Ağın büyük kısmı 11'e 10 oynandı (Antonín Barák 20'de atıldı).

Pencereler 45–79 dakika arasında değiştiği için maçlar arasında ham pas sayıları değil, ağın yapısı karşılaştırılmalıdır.

### 4. Oyuncu katkıları (90 dakika başına, 180+ dakika)

![Oyuncu katkıları](figures/oyuncu_katkilari.png)

| Metrik | 1. | 2. | 3. |
|---|---|---|---|
| xG / 90 | Orkun Kökçü 0.30 | Merih Demiral 0.27 | Kenan Yıldız 0.15 |
| xA / 90 | Arda Güler 0.30 | Ferdi Kadıoğlu 0.16 | Barış Alper Yılmaz 0.06 |
| Şut pası / 90 | Arda Güler 2.25 | Ferdi Kadıoğlu 2.20 | Hakan Çalhanoğlu 0.96 |
| İleri taşıyan pas / 90 | Mert Müldür 2.70 | Arda Güler 2.49 | Samet Akaydın 2.26 |

- **Arda Güler ve Ferdi Kadıoğlu:** Şans yaratmada açık ara önde.
- **Ferdi Kadıoğlu:** Hazırlayıcı bir profil. 490 dakikada 2 şut çekti.
- **Golcü profili yok:** Belirgin bir golcü öne çıkmıyor. Merih Demiral'in 0.72 xG'si 3 şuttan geliyor ve 2 golü de altı pastan.
- **Eşik dışında kalan:** Kerem Aktürkoğlu 180 dakika eşiğinin altında kaldı, ama 131 dakikada 1.25 xG üretti. Bu, takımdaki en yüksek bireysel xG toplamı.

**Hassasiyet analizi:** İleri taşıyan pas sıralaması tanıma duyarlı.

| Tanım | İlk 3 (/90) |
|---|---|
| ≥%25 yaklaşma, x ≥ 48 (seçilen) | Mert Müldür 2.70, Arda Güler 2.49, Samet Akaydın 2.26 |
| ≥%25 yaklaşma, x sınırı yok | Samet Akaydın 3.76, Mert Müldür 3.44, Kaan Ayhan 3.10 |
| ≥%20 yaklaşma, x ≥ 48 | Orkun Kökçü 4.14, Hakan Çalhanoğlu 3.35, Mert Müldür 3.19 |
| ≥%30 yaklaşma, x ≥ 48 | Arda Güler 2.25, Samet Akaydın 1.75, Mert Müldür 1.72 |

Dört varyasyonun hepsinde ilk 3'te kalan tek oyuncu **Mert Müldür**. Bu yüzden "en iyi ileri pasçı" yerine "Mert Müldür tüm tanımlarda üst sıralarda" demek daha doğru.

### 5. Savunma ve pres

![Pres ve top kazanımı](figures/savunma_pres_isi_haritasi.png)

| Rakip | Pres | Pres ort. x | Pres hücum ⅓ | Top kazanımı | Kazanım hücum ⅓ | Türkiye PPDA | Rakip PPDA |
|---|---|---|---|---|---|---|---|
| Gürcistan | 89 | 54.7 | %28 | 59 | %32 | 15.0 | 23.6 |
| Portekiz | 141 | 63.7 | %29 | 53 | %21 | 14.2 | 13.2 |
| Çekya | 88 | 62.4 | %28 | 44 | %34 | 7.0 | 13.1 |
| Avusturya | 172 | 45.6 | %12 | 52 | %13 | 20.5 | 15.7 |
| Hollanda | 139 | 45.5 | %16 | 67 | %30 | 15.9 | 11.2 |

- **Turnuva geneli:** 629 pres aksiyonunun %39'u savunma, %39'u orta, %21'i hücum üçte birinde. 275 top kazanımının %45'i savunma üçte birinde.
- **Avusturya:** Üç analiz aynı hikâyeyi anlatıyor. Pres sayısı en yüksek ama en derinde ve PPDA en yüksek (20.5). Bu, erken golden sonra geride savunan takım tablosuyla (xG akışı ve pas ağı) tutarlı.
- **Çekya:** En düşük PPDA (7.0) büyük olasılıkla rakibin 10 kişi kalmasından etkilendi.
- **Hollanda:** Rakip Türkiye'ye Türkiye'den daha yoğun pres yaptı (11.2'ye 15.9).

![PPDA](figures/ppda_mac_mac.png)

## Sınırlılıklar

- **Küçük örneklem:** 5 maç, taraf başına yaklaşık 70 şut. Bölge veya oyuncu bazındaki sayılar daha da küçük; örneğin altı pastan 6 şut var. Bulgular bu turnuvayı betimler; oyuncu veya takım kalitesi hakkında genel sonuç çıkarmak için yetersizdir.
- **xG bir modeldir.** Şut sonrası xG (PSxG) açık veride hazır olmadığından bitiricilik ve kaleci etkisi ayrıştırılmadı.
- **Bağımsızlık varsayımı:** Sonuç olasılıkları şutları bağımsız sayar. Aynı ataktaki dönen top şutları bu varsayımı ihlal eder.
- **Kontrol edilmeyen değişkenler:** Skor durumu, rakip gücü ve sayısal üstünlük kontrol edilmedi. Pres, şut izni ve pas sayıları bunlardan güçlü şekilde etkilenir (örneğin Avusturya ve Çekya maçları).
- **Tanımlara duyarlılık:** İleri taşıyan pas, PPDA ve eşikler (3 pas, 180 dakika) birer seçimdir. İleri pas için hassasiyet analizi verilmiştir.
- **Pas ağı:** Ortalama konum, maç içi rol değişikliklerini ve topsuz oyunu göstermez.

## Nasıl çalıştırılır

Python 3.13 ile test edilmiştir.

```bash
git clone <bu-repo>
cd turkiye-euro2024-analiz
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Tüm analiz + figürler + outputs/sonuclar.txt
python -m scripts.run_all

# Notebook
jupyter notebook notebooks/turkiye_euro2024_analiz.ipynb
```

İlk çalıştırmada veri GitHub'dan indirilir ve `data/raw/` altına önbelleğe alınır. Ham veri lisans gereği repoya eklenmemiştir.

### Proje yapısı

```
src/
  config.py         sabitler (turnuva, takım, renkler, yollar)
  data_loader.py    veri çekme + önbellek
  xg.py             şutlar, maç özeti, sonuç olasılıkları
  shots.py          şut bölgeleri
  passing.py        pas ağı
  players.py        oynanan süre, per 90 metrikler, ileri pas
  defense.py        top kazanımı, pres, PPDA
  plots.py          tüm grafikler (mplsoccer + matplotlib)
scripts/            her adımın çalıştırıcısı + run_all.py
notebooks/          hikâyeyi anlatan analiz notebook'u
figures/            300 dpi grafikler
outputs/            sonuclar.txt (tüm sayılar), oyuncu_katkilari.csv
```

## Veri kaynağı ve lisans

Bu projede kullanılan veri **StatsBomb** tarafından [StatsBomb Open Data](https://github.com/statsbomb/open-data) deposunda ücretsiz olarak sağlanmaktadır ve [StatsBomb Public Data User Agreement](https://github.com/statsbomb/open-data/blob/master/LICENSE.pdf) şartlarına uygun olarak kullanılmıştır:

- Veri kaynağı StatsBomb olarak belirtilmiş ve StatsBomb logosu kullanılmıştır.
- Ham veri bu repoda yeniden dağıtılmamaktadır; kod, veriyi doğrudan StatsBomb deposundan çeker.
- Proje ticari olmayan, eğitim ve portfolyo amaçlıdır.
- Buradaki analiz ve yorumlar yazara aittir; StatsBomb'un görüşlerini yansıtmaz.
