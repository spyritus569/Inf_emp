# AGENT.md — Contexto para Continuidad del Proyecto

Este archivo contiene el contexto completo para que otro agente de IA (en otra PC) pueda continuar sin pérdida de información el trabajo de **Diagnóstico Empresarial y de los Sistemas de Información de Urbano Express Perú S.A. (2026)**.

---

## 1. Datos de los Estudiantes y del Curso
- **Estudiantes (modalidad grupal — 2 integrantes):**
  - Diego Adolfo Romani Cotohuanca — Código: `214188`
  - Bill Jonatan López Mamani — Código: *(por confirmar)*
- **Universidad / Facultad:** Universidad Nacional del Altiplano - Puno (UNA Puno) — Facultad de Ingeniería Económica (FIE)
- **Componente / Curso:** Informática Empresarial
- **Docente:** Dr. Adalberto Calsín Sánchez (`acalsins@unap.edu.pe`)
- **Año / Periodo:** Noviembre de 2026

---

## 2. Archivos Existentes en el Repositorio
- `Taller empresa/Guia_Diagnostico_Empresarial_SI.pdf`: Guía oficial de investigación formativa (17 páginas). Contiene la estructura obligatoria del informe (Anexo 03 UNA Puno, sección 3.2), el algoritmo de 10 pasos (sección 7), el cuestionario de 24 ítems en 6 dimensiones escala 0–5 (sección 8), el ejemplo ilustrativo + código base `diagnostico_si.py` (secciones 9–10) y la rúbrica de calificación sobre 20 puntos (sección 12).
- `Taller empresa/Informacion publica Urbano/`: 4 tesis/informes públicos reales sobre **Urbano Express Perú S.A.**:
  - `Sandoval_hs.pdf` (UNMSM, 2018): Consulta RUC SUNAT, trabajadores, misión, visión, valores, organigrama, servicios y desarrollo del sistema de control de impresiones en PHP 5.6.3 / CodeIgniter 3.0.6 / MySQL 5.6.21.
  - `Leon Leon, Silvia Janet-Vargas Palomino, Lucy Ivonne.pdf` (UPN, 2020): Datos operativos, *Urbano Iridio*, *Urbano 360*, *Check Points*, rotación (10%→30%), tardanzas (3%→20%) y reclamos en Call Center (5%→20%).
  - `REP_ANDREINA.GONZALEZ_SERGIO.BURGOS_COMUNICACION.ASERTIVA.pdf` (UPAO, 2022): Comunicación asertiva y bienestar laboral en sucursal Trujillo.
  - `Manay_GJL-SD.pdf` (UCV, 2017): Estandarización de procesos (PDF escaneado; solo índice legible en texto: admisión, control y peso, despacho, salida a ruta).
- `datos_urbano_express.md` y `datos_urbano_express.json`: Síntesis estructurada con toda la información real extraída y verificada de los PDFs anteriores + parámetros simulados 2026.
- `PLAN_TRABAJO.md`: Plan de trabajo aprobado por el usuario con la estrategia de datos reales vs. simulados.
- `fase1_simulacion_2026.md` y `avance_1_urbano_express.{qmd,html,pdf}`: Entregables completados de la **Fase 1**.
- `tools/Logo_UNAP.png` y `tools/logo_FIE.png`: Escudos institucionales oficiales para encabezados de documentos.
- `diagnostico_urbano.py`, `diagnostico_urbano.xlsx`, `radar_madurez_urbano.png` y `avance_2_urbano_express.{qmd,html,pdf}`: Entregables completados de la **Fase 2** con la nueva línea visual institucional UNA Puno – FIE (Guinda `#8B1515`, Carbón Pizarra `#1E293B` y Azul Lago `#0369A1`).

---

## 3. Reglas y Preferencias Acordadas con el Usuario
1. **Transparencia entre datos reales y simulados:** El docente permite simular datos por ser entorno académico. Usar los datos reales de `datos_urbano_express.md` y marcar explícitamente lo que se simule para 2026 (ventas en UIT > 2,300 UIT, informantes de campo, inventario TI detallado, puntajes del cuestionario de 24 ítems, pesos $w_k$ e importancia).
2. **Énfasis en obsolescencia tecnológica (2026):** Destacar que el stack documentado en Sandoval (2018) —**PHP 5.6.3, CodeIgniter 3.0.6 y MySQL 5.6.21** sobre un servidor local reutilizado de *backup*— resulta críticamente obsoleto y sin soporte de seguridad en 2026. Sumar brechas realistas a 2026: falta de APIs REST/JSON con clientes corporativos (uso de textos planos/Excel), ausencia de tableros BI/analítica predictiva, atención reactiva en Call Center y controles de seguridad/respaldos insuficientes (Ley N.° 29733).
3. **Propuestas con Inteligencia Artificial (agentes y modelos) en el Plan de Mejora:**
   - **Corto plazo (0–6 meses):** Agente conversacional (IA) en *Urbano 360* / WhatsApp para consultas de rastreo y reducción de reclamos en Call Center; respaldos automáticos en la nube y política de contraseñas.
   - **Mediano plazo (6–18 meses):** Migración del sistema legado (CodeIgniter 3 / PHP 5.6 / MySQL 5.6) a arquitectura moderna con APIs REST; tableros BI; y modelos de IA (OCR + LLM) para validación/depuración automática de textos planos, direcciones y cargos escaneados.
   - **Largo plazo (>18 meses):** Integración ERP/WMS con modelos predictivos de IA para optimización de rutas de última milla, pronóstico de demanda y detección temprana de anomalías en *Check Points*.

---

## 4. Estado de Avance y Tareas Pendientes (ver `PLAN_TRABAJO.md`)
1. **[COMPLETADO] Fase 1 — Consolidación y Simulación Controlada:** `fase1_simulacion_2026.md`, `datos_urbano_express.json` y `avance_1_urbano_express.{qmd,html,pdf}`.
2. **[COMPLETADO] Fase 2 — Python y Arquitectura (`diagnostico_urbano.py`):**
   - Ejecutable con `uv run diagnostico_urbano.py` (modo interactivo por defecto con `input()` + bucle `while` `0–5`) o `uv run diagnostico_urbano.py --auto`.
   - Resultados validados: **IM = 36.25 % (`36.2 %`) — Nivel Básico**; prioridades: Seguridad (`18.75`), Tecnología (`16.25`), Procesos (`15.00`), Datos (`14.00`), Estrategia (`12.00`), Personas (`8.25`).
   - Entregables listos: `diagnostico_urbano.xlsx` (3 hojas estilizadas), `radar_madurez_urbano.png` y `avance_2_urbano_express.{qmd,html,pdf}` con diseño institucional UNAP–FIE.
3. **[PENDIENTE] Fase 3 — Diagramas en `draw.io` (`.drawio` + `.png`):**
   - Organigrama de Urbano Express Perú S.A.
   - Mapa de procesos (cadena de valor).
   - Diagrama de red / centro de datos.
   - Diagrama de flujo del algoritmo de diagnóstico (10 pasos en 4 fases).
4. **[PENDIENTE] Fase 4 — Informe de Investigación Formativa:**
   - Seguir exactamente las 7 partes del **Anexo 03 UNA Puno** (Sección 3.2 de la guía), extensión sugerida 15–25 páginas sin anexos, formato APA 7.ª edición (mínimo 10 referencias), Anexos A–F y manteniendo la identidad visual institucional UNAP–FIE.
5. **[PENDIENTE] Fase 5 — Sustentación:**
   - Guion / resumen ejecutivo para exposición grupal/individual.
