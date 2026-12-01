# -*- coding: utf-8 -*-
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "numpy",
#     "pandas",
#     "matplotlib",
#     "openpyxl",
# ]
# ///
"""
Diagnóstico empresarial y del sistema de información (2026)
Caso de estudio: URBANO EXPRESS PERÚ S.A. (RUC: 20506440735) — Gran Empresa
Sede Principal: Av. Argentina Nro. 3127, Lima | Sucursal Local: Jr. Cajamarca Nro. 262, Puno
Curso: Informática Empresarial — Facultad de Ingeniería Económica (FIE), UNA Puno
Docente: Dr. Adalberto Calsín Sánchez
Integrantes:
  - Diego Adolfo Romani Cotohuanca (Código: 214188)
  - Bill Jonatan López Mamani

Adaptado de diagnostico_si.py (Sección 10 de la Guía de Investigación Formativa).
Implementa los pasos 4, 6, 7, 8, 9 y 10 del algoritmo DiagnosticoSI:
  - Modo interactivo (por defecto): solicita por teclado con input() los 24 ítems del
    cuestionario (Sección 8) y valida con bucle while que cada valor esté entre 0 y 5.
  - Modo reproducible (--auto): emplea las respuestas consolidadas del trabajo de campo
    simulado a noviembre de 2026 (Fase 1).
"""

import sys
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

# Configurar salida UTF-8 en consolas de Windows
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 20)

BASE_DIR = Path(__file__).resolve().parent

# ============================================================================
# PASO 4. Matriz Procesos x Clases de datos (C = crea, U = usa)
# ============================================================================
procesos = [
    "Admisión y Recepción",
    "Procesamiento de Datos",
    "Mecanizado e Impresión",
    "Despacho y Ruta",
    "Distribución y Entrega",
    "Atención al Cliente",
    "Comercial",
    "Contabilidad y Finanzas",
    "Recursos Humanos",
]

datos = [
    "Clientes Corp.",
    "Bases de Envíos",
    "Órdenes Impresión",
    "Guías y Rutas",
    "Cargos Entrega",
    "Reclamos",
    "Facturas",
    "Consumibles Impr.",
    "Personal / Planillas",
]

mpd = pd.DataFrame("", index=procesos, columns=datos)

mpd.loc["Admisión y Recepción", ["Bases de Envíos"]] = "C"
mpd.loc["Admisión y Recepción", ["Clientes Corp.", "Facturas"]] = "U"

# Duplicidad documentada: archivos planos/Excel regenerados en Procesamiento de Datos
mpd.loc["Procesamiento de Datos", ["Bases de Envíos", "Órdenes Impresión"]] = "C"
mpd.loc["Procesamiento de Datos", ["Clientes Corp."]] = "U"

mpd.loc["Mecanizado e Impresión", ["Bases de Envíos", "Órdenes Impresión", "Consumibles Impr."]] = "U"

mpd.loc["Despacho y Ruta", ["Guías y Rutas"]] = "C"
mpd.loc["Despacho y Ruta", ["Bases de Envíos", "Personal / Planillas"]] = "U"

mpd.loc["Distribución y Entrega", ["Cargos Entrega"]] = "C"
mpd.loc["Distribución y Entrega", ["Bases de Envíos", "Guías y Rutas", "Reclamos"]] = "U"

mpd.loc["Atención al Cliente", ["Reclamos"]] = "C"
mpd.loc["Atención al Cliente", ["Clientes Corp.", "Bases de Envíos", "Guías y Rutas", "Cargos Entrega"]] = "U"

mpd.loc["Comercial", ["Clientes Corp."]] = "C"
mpd.loc["Comercial", ["Reclamos", "Facturas"]] = "U"

mpd.loc["Contabilidad y Finanzas", ["Facturas"]] = "C"
mpd.loc[
    "Contabilidad y Finanzas",
    ["Clientes Corp.", "Órdenes Impresión", "Cargos Entrega", "Consumibles Impr.", "Personal / Planillas"],
] = "U"

mpd.loc["Recursos Humanos", ["Personal / Planillas"]] = "C"
# Nota: "Consumibles Impr." no tiene proceso creador formal (dato huérfano, Sandoval 2018)

print("=" * 88)
print("DIAGNÓSTICO DEL SISTEMA DE INFORMACIÓN — URBANO EXPRESS PERÚ S.A. (2026)")
print("=" * 88)
print("\n=== PASO 4: Matriz Procesos x Clases de Datos (C = crea, U = usa) ===")
print(mpd.replace("", "."))

# Validación según reglas de la Sección 7.1 de la Guía
creadores = (mpd == "C").sum()
usuarios = (mpd == "U").sum()

print("\n=== Validación de la arquitectura de información (Reglas BSP - Sección 7.1) ===")
alertas_pd = []
for d, n in creadores.items():
    if n == 0:
        msg = f"[ALERTA] '{d}': ningún proceso la crea (dato huérfano)"
        print(msg)
        alertas_pd.append(msg)
    elif n > 1:
        quienes = list(mpd.index[mpd[d] == "C"])
        msg = f"[ALERTA] '{d}': la crean {n} procesos {quienes} (redundancia)"
        print(msg)
        alertas_pd.append(msg)

sin_uso = [d for d, u in usuarios.items() if u == 0]
if sin_uso:
    for d in sin_uso:
        print(f"[ALERTA] '{d}': ningún proceso la usa (información desaprovechada)")
else:
    print("[OK] Regla de uso verificada: las 9 clases de datos son usadas (U) por al menos un proceso.")


# ============================================================================
# PASO 6. Matriz Sistemas x Procesos (1 = el sistema da soporte)
# ============================================================================
sistemas = [
    "Urbano 2.01 (Rastreo)",
    "Urbano Iridio",
    "Urbano 360 (Portal)",
    "Sistema Check Points",
    "Dannaconnect",
    "Control de Impresiones (PHP 5.6)",
    "PLE / Facturación Electrónica",
]

msp = pd.DataFrame(0, index=sistemas, columns=procesos)
msp.loc["Urbano 2.01 (Rastreo)", ["Distribución y Entrega", "Atención al Cliente"]] = 1
msp.loc["Urbano Iridio", ["Admisión y Recepción", "Despacho y Ruta", "Distribución y Entrega"]] = 1
msp.loc["Urbano 360 (Portal)", ["Admisión y Recepción", "Atención al Cliente", "Comercial"]] = 1
msp.loc["Sistema Check Points", ["Despacho y Ruta", "Distribución y Entrega"]] = 1
msp.loc["Dannaconnect", ["Procesamiento de Datos", "Atención al Cliente"]] = 1
msp.loc["Control de Impresiones (PHP 5.6)", ["Procesamiento de Datos"]] = 1
msp.loc["PLE / Facturación Electrónica", ["Contabilidad y Finanzas"]] = 1

print("\n=== PASO 6: Matriz Sistemas x Procesos (1 = da soporte) ===")
print(msp)

soporte = msp.sum()
print("\n=== Soporte informático por proceso ===")
print(soporte.to_string())
sin_soporte = list(soporte[soporte == 0].index)
print("Procesos sin soporte (brecha):", sin_soporte)


# ============================================================================
# PASOS 7, 8 y 9. Cuestionario de 24 ítems (escala 0-5) e Índice de Madurez
# ============================================================================
CUESTIONARIO = {
    "Estrategia": [
        ("E1", "La empresa tiene un plan estratégico escrito y vigente."),
        ("E2", "Existe un plan de sistemas/TI alineado con el plan estratégico."),
        ("E3", "Las inversiones en TI se evalúan con criterios costo-beneficio."),
        ("E4", "La gerencia toma decisiones con indicadores (KPI)."),
    ],
    "Procesos": [
        ("P1", "Los procesos principales están documentados (manuales, diagramas)."),
        ("P2", "Los procesos clave están automatizados."),
        ("P3", "La información fluye entre áreas sin volver a digitarse."),
        ("P4", "Se miden tiempos, costos y errores de los procesos."),
    ],
    "Personas": [
        ("H1", "El personal tiene competencias digitales básicas."),
        ("H2", "Hay capacitación periódica en herramientas informáticas."),
        ("H3", "Existe un responsable (interno o externo) de TI."),
        ("H4", "Existe una cultura de uso de datos para decidir."),
    ],
    "Tecnología": [
        ("T1", "Los equipos son suficientes y están actualizados."),
        ("T2", "El software es licenciado y adecuado (ERP, contable, ventas)."),
        ("T3", "La conectividad a internet es estable y suficiente."),
        ("T4", "Se usan servicios en la nube o comercio electrónico."),
    ],
    "Datos": [
        ("D1", "Los datos maestros (clientes, productos) son únicos, sin duplicidad."),
        ("D2", "Los datos son exactos, completos y oportunos."),
        ("D3", "La gerencia recibe reportes automáticos."),
        ("D4", "Se analizan datos con tableros o herramientas de BI."),
    ],
    "Seguridad": [
        ("S1", "Hay copias de seguridad periódicas y probadas."),
        ("S2", "Hay control de accesos, usuarios y contraseñas."),
        ("S3", "Hay antivirus y actualizaciones al día."),
        ("S4", "Existe plan de contingencia y se cumple la Ley N.° 29733 de protección de datos personales."),
    ],
}

# Respuestas consolidadas del trabajo de campo simulado 2026 (Fase 1)
RESPUESTAS_CONSOLIDADAS_2026 = {
    "Estrategia": [3, 1, 2, 2],
    "Procesos": [3, 2, 1, 2],
    "Personas": [3, 1, 3, 2],
    "Tecnología": [2, 1, 3, 1],
    "Datos": [1, 2, 2, 1],
    "Seguridad": [1, 2, 1, 1],
}


def solicitar_puntaje_validado(codigo: str, enunciado: str) -> int:
    """Solicita un puntaje por teclado con input() y valida con while que esté entre 0 y 5."""
    while True:
        entrada = input(f"  [{codigo}] {enunciado} (0-5): ").strip()
        try:
            valor = int(entrada)
            if 0 <= valor <= 5:
                return valor
            print("    [!] Valor fuera de rango: ingrese un entero entre 0 y 5.")
        except ValueError:
            print("    [!] Entrada inválida: debe ingresar un número entero entre 0 y 5.")


def capturar_respuestas_cuestionario(modo_auto: bool = False) -> dict[str, list[int]]:
    """Recorre las 6 dimensiones y los 24 ítems del cuestionario COBIT (0-5)."""
    print("\n=== PASO 7: Aplicación del Cuestionario de Diagnóstico del SI (24 ítems, escala 0-5) ===")
    print("Escala COBIT: 0=Inexistente | 1=Inicial | 2=Repetible | 3=Definido | 4=Gestionado | 5=Optimizado")

    if modo_auto:
        print("[Modo --auto activado: cargando puntajes consolidados de Fase 1 (2026)]")
        for dim, items in CUESTIONARIO.items():
            valores = RESPUESTAS_CONSOLIDADAS_2026[dim]
            detalle = ", ".join(f"{cod}={val}" for (cod, _), val in zip(items, valores))
            print(f"  - {dim:<12}: [{detalle}] -> Promedio s_k = {np.mean(valores):.2f}")
        return {k: list(v) for k, v in RESPUESTAS_CONSOLIDADAS_2026.items()}

    respuestas_capturadas: dict[str, list[int]] = {}
    for dim, items in CUESTIONARIO.items():
        print(f"\n--- Dimensión: {dim} ---")
        puntajes_dim = []
        for codigo, enunciado in items:
            puntajes_dim.append(solicitar_puntaje_validado(codigo, enunciado))
        respuestas_capturadas[dim] = puntajes_dim
    return respuestas_capturadas


modo_automatico = "--auto" in sys.argv
respuestas = capturar_respuestas_cuestionario(modo_auto=modo_automatico)

pesos = {
    "Estrategia": 0.20,
    "Procesos": 0.20,
    "Personas": 0.15,
    "Tecnología": 0.15,
    "Datos": 0.15,
    "Seguridad": 0.15,
}

importancia = {
    "Estrategia": 4,
    "Procesos": 5,
    "Personas": 3,
    "Tecnología": 5,
    "Datos": 4,
    "Seguridad": 5,
}

tabla = pd.DataFrame(
    {
        "Puntaje": {k: np.mean(v) for k, v in respuestas.items()},
        "Peso": pesos,
        "Importancia": importancia,
    }
)
tabla["Brecha"] = 5 - tabla["Puntaje"]
tabla["Prioridad"] = tabla["Brecha"] * tabla["Importancia"]

assert abs(tabla["Peso"].sum() - 1) < 1e-9, "Los pesos deben sumar 1"
IM = (tabla["Peso"] * tabla["Puntaje"]).sum() / 5 * 100


def nivel(im: float) -> str:
    if im < 25:
        return "Incipiente"
    elif im < 50:
        return "Básico"
    elif im < 75:
        return "Intermedio"
    return "Avanzado"


tabla_ordenada = tabla.sort_values("Prioridad", ascending=False)

print("\n=== PASOS 8, 9 y 10: Puntajes por dimensión y priorización de brechas ===")
print(tabla_ordenada.round(2))
print(f"\nÍndice de madurez (IM) = {IM:.2f} % ({IM:.1f} %)  ->  Nivel: {nivel(IM)}")


# ============================================================================
# PASO 10. Gráfico de radar institucional y exportación a Excel (3 hojas)
# ============================================================================
# Orden fijo de las 6 dimensiones del instrumento para el gráfico polar
etiquetas = list(tabla.index)
valores = list(tabla["Puntaje"])
ang = np.linspace(0, 2 * np.pi, len(etiquetas), endpoint=False).tolist()
valores_cierre = valores + valores[:1]
ang_cierre = ang + ang[:1]

# Paleta institucional UNA Puno - FIE (Guinda #8B1515, Pizarra #1E293B, Azul Lago #0369A1)
fig, ax = plt.subplots(figsize=(6.4, 6.2), subplot_kw={"polar": True})
fig.patch.set_facecolor("#FFFFFF")
ax.set_facecolor("#F8FAFC")

# Líneas de referencia (Óptimo = 5.0 y Umbral Intermedio = 2.5)
ax.plot(
    ang_cierre,
    [5] * len(ang_cierre),
    color="#64748B",
    linestyle="--",
    linewidth=1.2,
    label="Óptimo COBIT (5.0)",
)
ax.plot(
    ang_cierre,
    [2.5] * len(ang_cierre),
    color="#0369A1",
    linestyle=":",
    linewidth=1.1,
    alpha=0.85,
    label="Umbral Intermedio (2.5)",
)

# Polígono de madurez actual de Urbano Express Perú S.A.
ax.plot(
    ang_cierre,
    valores_cierre,
    color="#8B1515",
    linewidth=2.4,
    marker="o",
    markersize=6.5,
    markerfacecolor="#8B1515",
    markeredgecolor="#FFFFFF",
    markeredgewidth=1.2,
    label=f"Urbano Express 2026 (IM = {IM:.2f}%)",
)
ax.fill(ang_cierre, valores_cierre, color="#991B1B", alpha=0.22)

# Etiquetas de valores en cada vértice
for a, v in zip(ang, valores):
    desplazamiento = 0.42 if v < 4.3 else -0.45
    ax.text(
        a,
        v + desplazamiento,
        f"{v:.2f}",
        ha="center",
        va="center",
        fontsize=9,
        fontweight="bold",
        color="#1E293B",
        bbox={"boxstyle": "round,pad=0.18", "facecolor": "#FFFFFF", "edgecolor": "#CBD5E1", "alpha": 0.92},
    )

ax.set_xticks(ang)
ax.set_xticklabels(etiquetas, fontsize=10.5, fontweight="bold", color="#1E293B")
ax.tick_params(axis="x", pad=12)
for label, angle in zip(ax.get_xticklabels(), ang):
    if np.isclose(angle, 0):
        label.set_horizontalalignment("left")
    elif np.isclose(angle, np.pi):
        label.set_horizontalalignment("right")
    elif 0 < angle < np.pi:
        label.set_verticalalignment("bottom")
    else:
        label.set_verticalalignment("top")
ax.set_ylim(0, 5)
ax.set_yticks([1, 2, 3, 4, 5])
ax.set_yticklabels(["1", "2", "3", "4", "5"], fontsize=8.5, color="#475569")
ax.grid(color="#CBD5E1", linewidth=0.8)
ax.spines["polar"].set_color("#94A3B8")

ax.set_title(
    f"Madurez del SI — Urbano Express Perú S.A. (2026)\nIM = {IM:.2f} % ({IM:.1f} %) · Nivel: {nivel(IM)}",
    fontsize=11.5,
    fontweight="bold",
    color="#8B1515",
    pad=24,
)
ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.16), ncol=2, fontsize=8.5, frameon=True)

ruta_radar = BASE_DIR / "radar_madurez_urbano.png"
plt.tight_layout()
plt.savefig(ruta_radar, dpi=240, bbox_inches="tight")
plt.close(fig)


# Exportación a libro de Excel con las 3 hojas oficiales y formato institucional
ruta_excel = BASE_DIR / "diagnostico_urbano.xlsx"


def estilizar_libro_excel(ruta: Path) -> None:
    """Aplica estilo institucional UNA Puno - FIE y alertas visuales a las 3 hojas de Excel."""
    from openpyxl import load_workbook

    wb = load_workbook(ruta)
    fill_header = PatternFill("solid", fgColor="8B1515")
    fill_index = PatternFill("solid", fgColor="F1F5F9")
    fill_redundancia = PatternFill("solid", fgColor="FEE2E2")  # Rojo/rosado suave: redundancia o brecha
    fill_huerfano = PatternFill("solid", fgColor="FEF3C7")     # Ámbar suave: dato huérfano
    fill_crea = PatternFill("solid", fgColor="DCFCE7")         # Verde suave: creador único válido

    font_header = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    font_bold = Font(name="Calibri", size=10.5, bold=True, color="1E293B")
    font_body = Font(name="Calibri", size=10.5, color="1E293B")
    borde_fino = Border(
        left=Side(style="thin", color="CBD5E1"),
        right=Side(style="thin", color="CBD5E1"),
        top=Side(style="thin", color="CBD5E1"),
        bottom=Side(style="thin", color="CBD5E1"),
    )

    for nombre_hoja in wb.sheetnames:
        ws = wb[nombre_hoja]
        ws.views.sheetView[0].showGridLines = True

        for row_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=ws.max_row, max_col=ws.max_column), start=1):
            for col_idx, cell in enumerate(row, start=1):
                cell.border = borde_fino
                if row_idx == 1:
                    cell.fill = fill_header
                    cell.font = font_header
                    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
                elif col_idx == 1:
                    cell.fill = fill_index
                    cell.font = font_bold
                    cell.alignment = Alignment(horizontal="left", vertical="center")
                else:
                    cell.font = font_body
                    cell.alignment = Alignment(horizontal="center", vertical="center")

        ws.row_dimensions[1].height = 28
        for col in ws.columns:
            col_letter = get_column_letter(col[0].column)
            max_len = max(len(str(c.value or "")) for c in col)
            ws.column_dimensions[col_letter].width = max(max_len + 4, 14)

    # Resaltado semántico en Procesos_x_Datos
    ws_pd = wb["Procesos_x_Datos"]
    ws_pd["A1"] = "Proceso \\ Clase de Datos"
    for col_idx in range(2, ws_pd.max_column + 1):
        clase_dato = ws_pd.cell(row=1, column=col_idx).value
        n_creadores = int(creadores.get(clase_dato, 0))
        for row_idx in range(2, ws_pd.max_row + 1):
            celda = ws_pd.cell(row=row_idx, column=col_idx)
            if n_creadores == 0:
                celda.fill = fill_huerfano
            elif n_creadores > 1 and celda.value == "C":
                celda.fill = fill_redundancia
            elif celda.value == "C":
                celda.fill = fill_crea
                celda.font = font_bold

    # Resaltado semántico en Sistemas_x_Procesos (incluyendo fila Total Soporte)
    ws_sp = wb["Sistemas_x_Procesos"]
    ws_sp["A1"] = "Sistema \\ Proceso"
    fila_total = ws_sp.max_row + 1
    ws_sp.cell(row=fila_total, column=1, value="Total sistemas de soporte").font = font_bold
    ws_sp.cell(row=fila_total, column=1).fill = fill_index
    ws_sp.cell(row=fila_total, column=1).border = borde_fino
    for col_idx in range(2, ws_sp.max_column + 1):
        proc = ws_sp.cell(row=1, column=col_idx).value
        total_proc = int(soporte.get(proc, 0))
        celda_tot = ws_sp.cell(row=fila_total, column=col_idx, value=total_proc)
        celda_tot.font = font_bold
        celda_tot.alignment = Alignment(horizontal="center", vertical="center")
        celda_tot.border = borde_fino
        if total_proc == 0:
            for r in range(2, fila_total + 1):
                ws_sp.cell(row=r, column=col_idx).fill = fill_redundancia

    # Formato numérico y resumen de IM en Madurez
    ws_mad = wb["Madurez"]
    ws_mad["A1"] = "Dimensión"
    for row_idx in range(2, ws_mad.max_row + 1):
        ws_mad.cell(row=row_idx, column=2).number_format = "0.00"  # Puntaje
        ws_mad.cell(row=row_idx, column=3).number_format = "0.00"  # Peso
        ws_mad.cell(row=row_idx, column=4).number_format = "0"     # Importancia
        ws_mad.cell(row=row_idx, column=5).number_format = "0.00"  # Brecha
        ws_mad.cell(row=row_idx, column=6).number_format = "0.00"  # Prioridad
        if row_idx in (2, 3):  # Top 2 brechas críticas
            ws_mad.cell(row=row_idx, column=6).fill = fill_redundancia
            ws_mad.cell(row=row_idx, column=6).font = font_bold

    fila_im = ws_mad.max_row + 2
    ws_mad.cell(row=fila_im, column=1, value="Índice de Madurez (IM)").font = font_bold
    ws_mad.cell(row=fila_im, column=2, value=f"{IM:.2f} %").font = font_bold
    ws_mad.cell(row=fila_im, column=3, value=f"Nivel: {nivel(IM)}").font = font_bold

    wb.save(ruta)


with pd.ExcelWriter(ruta_excel, engine="openpyxl") as xw:
    mpd.to_excel(xw, sheet_name="Procesos_x_Datos")
    msp.to_excel(xw, sheet_name="Sistemas_x_Procesos")
    tabla_ordenada.to_excel(xw, sheet_name="Madurez")

estilizar_libro_excel(ruta_excel)

print(f"\nArchivos generados exitosamente:\n  - {ruta_radar.name}\n  - {ruta_excel.name}")
