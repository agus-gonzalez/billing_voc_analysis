# -*- coding: utf-8 -*-
"""
Script de validación rápida del porcentaje Top 5 DOS
Uso:
    python validar_dos.py
"""

def main():
    # Lista de tu análisis: (idioma, subtopic, tickets, factor, DOS)
    dos = [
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

    # índice 4 = valor DOS
    total_dos = sum(r[4] for r in dos)
    top5 = sorted(dos, key=lambda r: r[4], reverse=True)[:5]
    top5_sum = sum(r[4] for r in top5)
    pct = round(top5_sum / total_dos * 100, 2)

    print("Total DOS:", total_dos)
    print("Top 5 DOS:", top5_sum)
    print("Porcentaje Top 5:", f"{pct}%")


if __name__ == "__main__":
    main()
