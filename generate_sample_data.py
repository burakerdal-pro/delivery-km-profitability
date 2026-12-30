"""Anonim örnek veri üretir (gerçek şirket verisi içermez).

Gerçek projede iki kaynak vardı:
  1) Araç takip sistemi veritabanı  -> günlük km
  2) Satış (ERP/SQL Server) veritabanı -> günlük kg, ciro, maliyet
Burada aynı yapıyı taklit eden iki CSV üretilir.
"""
from pathlib import Path

import numpy as np
import pandas as pd

Path("data").mkdir(exist_ok=True)

rng = np.random.default_rng(42)
vehicles = {"34-AAA-01": "Avrupa Yakası", "34-AAA-02": "Anadolu Yakası",
            "34-AAA-03": "Şehir İçi", "34-AAA-04": "Şehir Dışı"}
days = pd.bdate_range("2026-01-01", "2026-09-30")

tracking, sales = [], []
for d in days:
    for plate, route in vehicles.items():
        base = {"Avrupa Yakası": 120, "Anadolu Yakası": 140,
                "Şehir İçi": 60, "Şehir Dışı": 260}[route]
        km = max(10, rng.normal(base, base * 0.15))
        # Uzun rotada km başına satılan kg düşer
        kg_per_km = rng.normal({"Avrupa Yakası": 6, "Anadolu Yakası": 5.2,
                                "Şehir İçi": 9, "Şehir Dışı": 3.4}[route], 0.7)
        kg = max(20, km * kg_per_km)
        price = rng.normal(210, 12)          # TL/kg
        revenue = kg * price
        cogs = revenue * rng.normal(0.78, 0.02)
        tracking.append([d, plate, route, round(km, 1)])
        sales.append([d, plate, round(kg, 1), round(revenue, 2), round(cogs, 2)])

pd.DataFrame(tracking, columns=["tarih", "plaka", "rota", "km"]) \
    .to_csv("data/arac_takip.csv", index=False)
pd.DataFrame(sales, columns=["tarih", "plaka", "kg", "ciro", "satilan_mal_maliyeti"]) \
    .to_csv("data/satis.csv", index=False)
print("Örnek veri üretildi: data/arac_takip.csv, data/satis.csv")
