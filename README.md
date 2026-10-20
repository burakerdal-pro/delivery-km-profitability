# Km Başına Satış ve Kârlılık Analizi (Python)

Araç takip sistemindeki **km verisi** ile satış veritabanındaki **kg / ciro / maliyet** verisini birleştirip
**km başına satılan kg** ve **km başına net kâr** metriklerini hesaplayan analiz.

> Bu repodaki veri **anonim, sentetik örnek veridir**. Gerçek projede (Power BI + Power Query) aynı mantık
> araç takip sistemi ve SQL Server satış veritabanı üzerinde uygulandı.

## Problem
Dağıtım araçları çok km yapıyor ama hangi rota/araç km başına gerçekten kâr bırakıyor? Satış hacmi tek başına
bunu göstermiyor, çünkü yakıt ve araç maliyeti km ile artıyor.

## Yöntem
1. Araç takip verisi (`tarih, plaka, rota, km`) ile satış verisi (`tarih, plaka, kg, ciro, maliyet`) `tarih + plaka` üzerinden birleştirilir.
2. Metrikler: `kg/km`, `net kâr = ciro - satılan mal maliyeti - (km x km başı araç maliyeti)`, `net kâr/km`, kâr marjı.
3. Rota bazlı özet, korelasyon analizi ve grafik.

## Çalıştırma
```bash
pip install -r requirements.txt
python generate_sample_data.py   # örnek veriyi üretir
python analysis.py               # analizi çalıştırır, output/ klasörüne yazar
```

## Örnek çıktı (sentetik veri)
| Rota | Ort. kg/km | Ort. net kâr/km (TL) |
|---|---|---|
| Şehir İçi | 9.01 | 410.62 |
| Avrupa Yakası | 5.94 | 262.59 |
| Anadolu Yakası | 5.21 | 232.32 |
| Şehir Dışı | 3.39 | 146.85 |

- km ile km başına kâr arasında negatif korelasyon (-0.81): uzun rotalar km başına daha az kazandırıyor.
- kg/km ile km başına kâr arasında güçlü pozitif korelasyon (0.96): araç doluluğu / yoğunluğu kârlılığı belirliyor.

![grafik](output/km_karlilik.png)

## Kullanılan teknolojiler
Python, pandas, matplotlib, (gerçek projede: Power BI, Power Query, SQL Server)

## Sonraki adımlar
- Gerçek veritabanından `pyodbc` / `sqlalchemy` ile doğrudan veri çekme
- Rota optimizasyonu için basit bir regresyon modeli
