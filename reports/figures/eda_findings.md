# EDA Bulguları

Kaynak: `notebooks/03_eda.ipynb` · Veri: `data/processed/cleaned_data.csv` (7.043 müşteri) · Grafikler: `reports/figures/`

> **Okuma notu:** Bu bulgular gözlemsel ilişkilerdir; neden-sonuç iddiası içermez. Veri, IBM'in kurgusal (sentetik) örnek veri setidir ve tek bir anlık görüntüdür. Sonuçlar gerçek bir operatöre genellenemez.

## Genel
- 7.043 müşterinin 1.869'u ayrılmış: **%26,5** (pozitif sınıf: churn_flag = 1).
- Sınıflar dengesiz (yaklaşık 3:1). Modelleme aşamasında yalnızca accuracy yeterli değildir.

## Bulgular

| # | Değişken | Gözlem | Grafik |
|---|---|---|---|
| 1 | Sözleşme tipi | Aylık: **%42,7** (n=3.875), 1 yıllık: **%11,3** (n=1.473), 2 yıllık: **%2,8** (n=1.695) | `churn_by_contract.png` |
| 2 | Müşteri süresi | 0-12 ay: **%47,4** (n=2.186) · 13-24: %28,7 (n=1.024) · 25-48: %20,4 (n=1.594) · 49-72: **%9,5** (n=2.239). Süre arttıkça oran düşüyor. | `churn_by_tenure.png` |
| 3 | Aylık ücret | 0-35: %10,9 · 35-70: %23,9 · 70-90: **%37,8** · 90+: %32,8 (her grupta ~1.700-1.850 müşteri). Ücretle ilişki doğrusal değil: en yüksek oran 70-90 diliminde. | `churn_by_monthly_charges.png` |
| 4 | İnternet hizmeti | Fiber optic: **%41,9** (n=3.096) · DSL: %19,0 (n=2.421) · İnternet yok: %7,4 (n=1.526) | `churn_by_internet_service.png` |
| 5 | Ödeme yöntemi | Electronic check: **%45,3** (n=2.365) · Mailed check: %19,1 · Bank transfer (auto): %16,7 · Credit card (auto): %15,2 | `churn_by_payment_method.png` |
| 6 | Teknik destek | Destek yok: **%41,6** (n=3.473) · Destek var: %15,2 (n=2.044) · İnternet yok: %7,4 (n=1.526) | `churn_by_tech_support.png` |
| 7 | Sözleşme × İnternet | Aylık + Fiber: **%54,6** (n=2.128) · Aylık + DSL: %32,2 · Aylık + internet yok: %18,9 · 1 yıllık + Fiber: %19,3 · 2 yıllık + Fiber: %7,2 | `churn_by_contract_internet.png` |

## Dikkat edilecek noktalar (karıştırıcı etkenler)
- **Fiber optic ile sözleşme tipi iç içe:** Fiber müşterilerin %68,7'si aylık sözleşmeli (2.128 / 3.096); DSL'de bu oran %50,5 (1.223 / 2.421). Yani fiber optic'in yüksek churn oranının bir kısmı sözleşme dağılımından gelebilir.
- Sözleşme tipine göre ayrılmış çapraz tabloda fiber optic, üç sözleşme tipinin hepsinde DSL'den daha yüksek churn gösteriyor (%54,6 / %19,3 / %7,2 ve %32,2 / %9,3 / %1,9). Bu ilişki sözleşme tipinden bağımsız görünüyor, ancak başka etkenlerin (ücret, süre) etkisi ayrıca test edilmedi.
- **Teknik destek, ödeme yöntemi ve ücret** de birbiriyle ve sözleşme/süre ile ilişkili olabilir. Tek değişkenli kırılımlar bu etkileri ayıramaz; çok değişkenli modelleme aşamasında ele alınacak.
- Küçük gruplarda (ör. 2 yıllık + internet yok, n=638, oran %0,8) oranlar çok düşük sayıdaki olaya dayanır; temkinli yorumlanmalı.
- Aylık ücret dilimlerindeki sınırlar (35/70/90) keyfi seçilmiştir. Para birimi kaynakta belirtilmemiştir.

## Sonraki adımlar için sorular
1. Ücret, süre ve sözleşme tipi birlikte kontrol edildiğinde fiber optic ve elektronik çek ilişkileri sürüyor mu? (modelleme aşaması)
2. Kağıtsız fatura, yaşlı müşteri (senior citizen), ek hizmetler gibi henüz incelenmemiş değişkenler ayrılmayla ilişkili mi?
3. Sayısal değişkenlerin (tenure, aylık ücret, toplam ücret) dağılımları ve aykırı değerleri (histogram/boxplot) incelenmedi.

