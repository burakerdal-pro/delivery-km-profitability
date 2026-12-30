"""Km başına satılan kg ve km başına kârlılık analizi."""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

Path("output").mkdir(exist_ok=True)

YAKIT_VE_ARAC_MALIYETI_TL_KM = 9.5   # varsayım: yakıt + bakım + amortisman

# 1) Veriyi oku ve birleştir (SQL'deki JOIN karşılığı)
takip = pd.read_csv("data/arac_takip.csv", parse_dates=["tarih"])
satis = pd.read_csv("data/satis.csv", parse_dates=["tarih"])
df = takip.merge(satis, on=["tarih", "plaka"], how="inner")

# 2) Metrikler
df["nakliye_maliyeti"] = df["km"] * YAKIT_VE_ARAC_MALIYETI_TL_KM
df["net_kar"] = df["ciro"] - df["satilan_mal_maliyeti"] - df["nakliye_maliyeti"]
df["kg_per_km"] = df["kg"] / df["km"]
df["kar_per_km"] = df["net_kar"] / df["km"]
df["kar_marji_%"] = df["net_kar"] / df["ciro"] * 100

# 3) Rota bazlı özet
ozet = (df.groupby("rota")
          .agg(toplam_km=("km", "sum"), toplam_kg=("kg", "sum"),
               toplam_net_kar=("net_kar", "sum"),
               ort_kg_per_km=("kg_per_km", "mean"),
               ort_kar_per_km=("kar_per_km", "mean"),
               ort_marj_yuzde=("kar_marji_%", "mean"))
          .round(2).sort_values("ort_kar_per_km", ascending=False))
print(ozet.to_string())
ozet.to_csv("output/rota_ozet.csv")

# 4) Korelasyon: km arttıkça km başına kâr nasıl değişiyor?
print("\nKorelasyon (km ~ kar_per_km):", round(df["km"].corr(df["kar_per_km"]), 3))
print("Korelasyon (kg_per_km ~ kar_per_km):",
      round(df["kg_per_km"].corr(df["kar_per_km"]), 3))

# 5) Grafikler
fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
ozet["ort_kar_per_km"].plot.bar(ax=ax[0], color="#2a7de1")
ax[0].set_title("Rota bazlı ortalama net kâr (TL/km)")
ax[0].set_xlabel(""); ax[0].tick_params(axis="x", rotation=20)
for r, g in df.groupby("rota"):
    ax[1].scatter(g["kg_per_km"], g["kar_per_km"], s=8, alpha=.5, label=r)
ax[1].set_xlabel("Satılan kg / km"); ax[1].set_ylabel("Net kâr / km (TL)")
ax[1].set_title("Km başına kg ve kârlılık"); ax[1].legend(fontsize=8)
plt.tight_layout(); plt.savefig("output/km_karlilik.png", dpi=150)
print("\nGrafik: output/km_karlilik.png")
