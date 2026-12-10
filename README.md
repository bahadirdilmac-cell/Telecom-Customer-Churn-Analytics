# Telecom-Customer-Churn-Analytics

**Canlı demo:** [telecom-churn-bahadir.streamlit.app](https://telecom-churn-bahadir.streamlit.app)

Bir telekom şirketinde hangi müşterilerin ayrılmaya (churn) yakın olduğunu tahmin eden ve nedenlerini inceleyen uçtan uca veri analizi ve makine öğrenmesi projesi.

## Problem
Müşteri kaybetmek, yeni müşteri kazanmaktan pahalıdır. Amaç, ayrılma riski yüksek müşterileri önceden bulmak, böylece elde tutma kampanyasının doğru kişilere yapılmasını sağlamaktır.

## Veri
- Kaynak: Mendeley Data, "Telco customer churn IBM dataset" (Patrick Koomson, v1), dosya `IBM_Telco_customer_churn_IBM_dataset_2.csv` (33 sütun), CC BY 4.0. Orijinal kaynak: IBM Sample Data Sets.
- 7.043 müşteri, ayrılma oranı %26,5.
- Veri IBM'in kurgusal (sentetik) örnek verisidir, gerçek bir operatörü temsil etmez.
- Ham veri bu repoda yoktur (lisans nedeniyle). `data/raw/telco_customer_churn.csv` olarak kendin indirip koymalısın.

## Yöntem
1. **Temizleme:** Sütun adları düzenlendi, `total_charges` içindeki 11 boş değer (süresi 0 olan yeni müşteriler) 0 ile dolduruldu.
2. **Keşifsel analiz (EDA):** Sözleşme tipi, müşteri süresi, ücret, internet hizmeti ve ödeme yöntemine göre ayrılma oranları, grup büyüklükleriyle birlikte incelendi.
3. **Veri sızıntısı önlemi:** `churn_label`, `churn_value`, `churn_score`, `churn_reason`, `cltv` sütunları modelden çıkarıldı. Kimlik ve konum sütunları da çıkarıldı.
4. **Modelleme:** Train/test ayrımı (%80/%20, tabakalı), ön işleme + model tek bir pipeline içinde. Dummy, Logistic Regression, Random Forest ve Gradient Boosting 5 katlı çapraz doğrulamayla karşılaştırıldı.
5. **Eşik seçimi:** Karar eşiği (0.6), sadece eğitim verisi üzerindeki çapraz doğrulama tahminleriyle seçildi. Test seti yalnızca bir kez kullanıldı.

## Sonuçlar
Seçilen model: Logistic Regression (`class_weight="balanced"`), eşik 0.6.

| Metrik (test seti) | Değer |
|---|---|
| ROC-AUC | 0.849 |
| PR-AUC | 0.645 |
| Recall | 0.717 |
| Precision | 0.559 |
| F1 | 0.628 |

- Müşterilerin %34'ü "riskli" olarak işaretlendi; bu grupta gerçek ayrılma oranı rastgele seçime göre yaklaşık 2,1 kat yüksek.
- Gerçekten ayrılan müşterilerin %71,7'si yakalandı.
- Modelle ilişkili en güçlü işaretler: kısa müşteri süresi, aylık sözleşme, fiber optik internet, bağımlısı olmama.

![Sözleşme ve internet hizmetine göre churn](reports/figures/churn_by_contract_internet.png)
## Uygulama
Eğitilmiş modeli kullanan basit bir Streamlit arayüzü: müşteri bilgilerini girince risk skorunu ve "riskli / düşük risk" sonucunu gösterir.

```
streamlit run dashboard/app.py
```

![Streamlit uygulaması](reports/figures/app_screenshot.png)
Uygulama ücretsiz barındırma kullandığı için bir süre açılmadıysa uykuya geçer. "Yes, get this app back up!" düğmesine basmanız yeterlidir.

## Power BI Dashboard

Modelin ürettiği risk skorlarını Power BI'a aktararak tek sayfalık, filtrelenebilir bir dashboard hazırladım.

![Power BI dashboard](reports/figures/powerbi_dashboard.png)

**Dashboard'da neler var**

- Özet kartlar: toplam müşteri, yüksek riskli müşteri sayısı, churn oranı, ortalama aylık ücret
- Sözleşme tipi, müşteri süresi ve internet hizmetine göre churn oranı
- Risk bandı dağılımı (Low / Medium / High)
- En sık görülen 10 ayrılma nedeni
- Sözleşme, internet hizmeti ve risk bandına göre filtreler

**Notlar**

- Risk skorları cross-validation (out-of-fold) ile üretildi: her müşteri, kendisini hiç görmemiş bir modelle skorlandı.
- Ayrılma nedenleri modele girmedi, dashboard'da sadece açıklayıcı analiz için gösteriliyor.
- Dashboard dosyası `powerbi/churn_dashboard.pbix`, veri hazırlığı `notebooks/06_powerbi_export.ipynb` içindedir.

## Proje yapısı
```
data/raw/          ham veri (repoda yok)
data/processed/    temizlenmiş veri
notebooks/         01 veri anlama, 02 temizleme, 03 EDA, 04 modelleme, 05 SQL, 06 Power BI aktarımı
sql/               SQL sorguları
dashboard/         Streamlit uygulaması
powerbi/           Power BI dashboard (.pbix) ve veri
reports/           EDA bulguları ve grafikler
models/            kaydedilmiş model ve metrikler
tests/             model testleri
requirements.txt   kütüphane sürümleri
```

## Çalıştırma
1. Repoyu indir, klasöre gir ve sanal ortam kur:
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
2. Ham veriyi indirip `data/raw/telco_customer_churn.csv` olarak koy (aşağıdaki kaynak bölümüne bak).
3. Notebook'ları sırayla çalıştır: `01`, `02`, `03`, `04`, `05`.
4. Uygulama için: streamlit run dashboard/app.py

## Sınırlamalar
- Veri sentetik ve tek bir anlık görüntü; sonuçlar gerçek bir operatöre genellenemez.
- Bulgular ilişkileri gösterir, neden-sonuç iddiası içermez.
- Süre, aylık ücret ve toplam ücret birbirine bağlı olduğu için model katsayıları tek tek yorumlanmamalı.
- Eşik (0.6) bir iş parametresidir; kampanya bütçesine göre değiştirilebilir. Müşteri değeri veya kampanya maliyeti modele dahil edilmedi.

## Veri kaynağı ve atıf
Koomson, P. (2026). Telco customer churn IBM dataset (Version 1) [Data set]. Mendeley Data. https://doi.org/10.17632/phsxg9ssrf.1