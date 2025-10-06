# -*- coding: utf-8 -*-
"""
Genera un Excel con Top 5 DOS vs Resto y gráficos PNG (pie y barras).
Uso:
    python generar_top5_dos_artifacts.py
Produce los archivos en la misma carpeta donde se ejecute:
    - DOS_Top5_vs_Resto_local.xlsx
    - DOS_Top5_vs_Resto_pie.png
    - DOS_Top5_barras.png
"""
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# --- Datos del análisis proporcionados ---
DATA_DOS = [
    ("es","cobranzas_tarjeta",810,0,810.0),
    ("es","cambio_medio_pago",807,0,807.0),
    ("es","facturacion",807,0,807.0),
    ("es","impuestos",801,0,801.0),
    ("es","reembolsos",799,0,799.0),
    ("es","descarga_factura",784,0,784.0),
    ("es","planes_precio",766,0,766.0),
    ("pt","planes_precio",702,0,702.0),
    ("pt","cambio_medio_pago",667,0,667.0),
    ("pt","cargos_desconocidos",661,0,661.0),
    ("pt","reembolsos",652,0,652.0),
    ("pt","impuestos",651,0,651.0),
    ("pt","descarga_factura",647,0,647.0),
    ("pt","faturamento",616,0,616.0),
    ("es","cargos_desconocidos",805,0.392857142857143,488.8),
    ("pt","cobranzas_tarjeta",640,0.508474576271186,314.6),
]
COLS = ["Idioma","Subtopic","Tickets","Factor","DOS"]

def main():
    out_xlsx = Path("DOS_Top5_vs_Resto_local.xlsx")
    out_pie = Path("DOS_Top5_vs_Resto_pie.png")
    out_bar = Path("DOS_Top5_barras.png")

    df = pd.DataFrame(DATA_DOS, columns=COLS)
    total_dos = df["DOS"].sum()
    top5 = df.sort_values("DOS", ascending=False).head(5).copy()
    top5_sum = top5["DOS"].sum()
    resto = total_dos - top5_sum
    pct = round(top5_sum/total_dos*100, 2)

    # --- Guardar Excel con tres hojas ---
    with pd.ExcelWriter(out_xlsx, engine="openpyxl") as w:
        df.to_excel(w, sheet_name="DOS_Datos", index=False)
        top5.to_excel(w, sheet_name="Top5_DOS", index=False)
        pd.DataFrame([{
            "Total_DOS": total_dos,
            "Top5_DOS": top5_sum,
            "Resto_DOS": resto,
            "Pct_Top5": pct
        }]).to_excel(w, sheet_name="Resumen", index=False)

    # --- Gráfico 1: Pie Top5 vs Resto ---
    labels = ["Top 5 Subtemas DOS", "Resto"]
    sizes = [top5_sum, resto]

    plt.figure(figsize=(6,6))
    plt.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=140, explode=(0.05,0))
    plt.title("Distribución de Oportunidad de Deflexión (DOS)")
    plt.savefig(out_pie, bbox_inches="tight")
    plt.close()

    # --- Gráfico 2: Barras Top5 ---
    plt.figure(figsize=(8,5))
    plt.barh(top5["Subtopic"], top5["DOS"])
    plt.gca().invert_yaxis()
    plt.xlabel("DOS")
    plt.title("Top 5 Subtemas por DOS")
    plt.tight_layout()
    plt.savefig(out_bar, bbox_inches="tight")
    plt.close()

    print("Listo.")
    print("Excel:", out_xlsx.resolve())
    print("Pie  :", out_pie.resolve())
    print("Barras:", out_bar.resolve())
    print(f"Total DOS = {total_dos} | Top5 = {top5_sum} | %Top5 = {pct}%")

if __name__ == "__main__":
    main()
