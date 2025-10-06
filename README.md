# billing_vocs_analysis

Este repositorio contiene el análisis de **Billing VOCs**, con métricas para identificar oportunidades de deflexión a autoservicio.

## 📂 Estructura
```plaintext
billing_voc_analysis/
├─ Data/       # CSV/Excel (Los datos fueron generados con IA para fines didácticos)
├─ Scripts/    # Scripts Python (validación, generación de outputs)
├─ Outputs/    # Resultados generados (xlsx, png)
├─ Notebooks/  # Notebooks (SQL → Python → Visualización → ML)
└─ README.md
```
## 📊 Métricas clave
- **DOS** (Deflection Opportunity Score): potencial de desviar tickets al Help Center.  
- **HDR**, **FW-TTR**, **MI**, **LDI**, **NAL** (definiciones y uso en el análisis).

## 🚀 Reproducir
Requisitos:
```bash
pip install pandas matplotlib openpyxl notebook
```

✅ Hallazgo principal

El Top 5 subtemas por DOS concentra 36.67% de la oportunidad de deflexión (Resto 63.33%).

## 📈 Visualización
Ejemplo de gráfico generado (Top 5 DOS):

![Top 5 DOS](Outputs/DOS_Top5_vs_Resto_pie.png)

## 🔍 Uso
1. Guardar los datos en la carpeta `Data/`.
2. Ejecutar los scripts de `Scripts/` para procesar y validar.
3. Revisar los gráficos y tablas generados en `Outputs/`.
4. Explorar notebooks en `Notebooks/` para reproducir paso a paso el análisis.


👤 Autor

Agustina Gonzalez — @agus-gonzalez

