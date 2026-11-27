# Plan de Trabajo — Diagnóstico Empresarial y de los Sistemas de Información de Urbano Express Perú S.A. (2026)

- **Estudiantes (Modalidad grupal — 2 integrantes):**
  - Diego Adolfo Romani Cotohuanca (Código: `214188`)
  - Bill Jonatan López Mamani (Código: *por confirmar*)
- **Curso / Componente:** Informática Empresarial — UNA Puno, FIE
- **Docente:** Dr. Adalberto Calsín Sánchez
- **Guía de referencia:** `Guia_Diagnostico_Empresarial_SI.pdf`

---

## 1. Estrategia de Datos: Reales vs. Simulados

Dado que se trata de un entorno académico y contamos con 4 investigaciones reales sobre **Urbano Express Perú S.A.** (2017–2022), se seguirá la siguiente política de transparencia:

| Elemento del Diagnóstico | Fuente / Naturaleza | Qué se usará |
| :--- | :--- | :--- |
| **Identificación, RUC, sede, trabajadores, misión, visión, valores, organigrama y servicios** | **Real** (Sandoval, 2018; SUNAT; León y Vargas, 2020) | Datos exactos documentados en `datos_urbano_express.md`. |
| **Procesos de negocio y sistemas actuales base** | **Real + Actualización simulada a 2026** | Procesos reales (Admisión, Procesamiento de Datos, Mecanizado, Despacho, Distribución, Call Center, Comercial, Contabilidad, RR.HH.) y sistemas reales (*Urbano Iridio*, *Urbano 360*, *Urbano 2.01*, *Dannaconnect*, *Control de Impresiones*, *Check Points*, *Excel/Textos planos*, *PLE*). |
| **Problemáticas y deficiencias 2026** | **Reales + Simuladas (énfasis en obsolescencia y brechas 2026)** | **Reales:** pérdida de impresiones, falta de control de consumibles, servidor local reutilizado de backup, dependencia de textos planos/Excel, stack legado (PHP 5.6.3, CodeIgniter 3.0.6, MySQL 5.6.21), rotación y reclamos.<br>**Simuladas a 2026:** obsolescencia crítica de CodeIgniter 3 / PHP 5.6 sin soporte de seguridad; ausencia de APIs modernas (REST/JSON) con clientes corporativos; falta de tableros BI/analítica predictiva para rutas y demanda; atención reactiva en Call Center sin automatización/IA; copias de respaldo y controles de seguridad insuficientes en sucursales (Ley N.° 29733). |
| **Ventas anuales en UIT (Ley N.° 30056)** | **Simulado** *(entorno académico)* | Estimación coherente para Gran Empresa (> 2,300 UIT), complementada con el dato real de >1,295 trabajadores. |
| **Informantes y trabajo de campo 2026** | **Simulado** *(entorno académico)* | Simulación de aplicación del cuestionario de 24 ítems (Sección 8) a un directivo (Jefe de Operaciones/Sucursal) y usuarios de áreas clave (TI/Procesamiento de Datos, Distribución, Comercial, Contabilidad/RR.HH.). |
| **Inventario TI detallado (hardware, red, servidores)** | **Parcialmente simulado** | Base real (servidor local MySQL/PHP, estaciones, impresoras industriales, red entre sedes) + detalle técnico simulado de equipos, switches, firewall y enlaces de red para el diagrama de centro de datos. |
| **Matrices $P \times D$ y $S \times P$** | **Construcción propia basada en hechos reales + brechas simuladas** | Modelado fiel de los datos y sistemas de Urbano Express, reflejando redundancias/datos huérfanos y procesos con soporte parcial o en Excel. |
| **Puntajes de madurez (0–5), pesos $w_k$ e importancia** | **Simulado** *(entorno académico)* | Calificaciones realistas alineadas a los problemas documentados (brechas en Seguridad, Tecnología/Obsolescencia, Datos/Integración y Estrategia TI). |

---

## 2. Fases y Pasos de Ejecución (Alineado a la Rúbrica de 20 pts)

### Fase 1: Consolidación de Datos y Simulación Controlada
- **Paso 1.1:** Revisar y validar `datos_urbano_express.md` y `datos_urbano_express.json` con el usuario.
- **Paso 1.2:** Definir el perfil simulado de los informantes, las ventas estimadas en UIT, el inventario TI completo y las respuestas al cuestionario de 24 ítems (escala COBIT 0–5).

### Fase 2: Implementación en Python (Criterio 5 — 3 pts y Criterio 4 — 3 pts)
- **Paso 2.1:** Adaptar `diagnostico_si.py` a **Urbano Express Perú S.A.** (`diagnostico_urbano.py`).
- **Paso 2.2:** Incorporar ingreso interactivo por teclado con `input()` y validación `while` para asegurar valores entre `0` y `5` en los 24 ítems (requisito explícito de la rúbrica, Sección 12, ítem 5), además de un modo de carga rápida/prueba para reproducibilidad.
- **Paso 2.3:** Construir y validar las matrices **Procesos $\times$ Datos** (detectando redundancias y datos huérfanos) y **Sistemas $\times$ Procesos** (detectando procesos sin soporte o con soporte manual).
- **Paso 2.4:** Calcular el Índice de Madurez ($IM$), nivel de madurez, brechas ($g_k = 5 - s_k$) y prioridades, generando el gráfico de radar (`radar_madurez_urbano.png`) y el libro de Excel (`diagnostico_urbano.xlsx` con 3 hojas).

### Fase 3: Elaboración de Diagramas en draw.io (Criterio 3 — 4 pts)
Crear 4 diagramas editables `.drawio` y exportarlos a `.png` para incluirlos en el informe y Anexo E:
1. **Organigrama de Urbano Express Perú S.A.** (basado en Sandoval, 2018).
2. **Mapa de Procesos (Cadena de Valor)** (estratégicos, misionales y de apoyo).
3. **Diagrama de Red / Centro de Datos** (sede principal, servidores de aplicaciones/BD, red LAN/WAN, sucursales como Puno/Trujillo, firewall y respaldos).
4. **Diagrama de Flujo del Algoritmo de Diagnóstico** (los 10 pasos en 4 fases de la Sección 7).

### Fase 4: Redacción del Informe de Investigación Formativa (Criterios 1, 2 y 6 — 8 pts)
Redactar el informe completo siguiendo estrictamente la **Sección 3.2 (Anexo 03 UNA Puno)** en formato editable (`.md` y/o `.docx` listo para presentar, extensión cuerpo 15–25 páginas):
- **Parte 1:** Carátula y Título (12–20 palabras, sin siglas ni preguntas).
- **Parte 2:** Introducción (Contexto, Problema, Justificación, Objetivos, Estructura).
- **Parte 3:** Marco Teórico (Antecedentes reales, Bases teóricas: BSP, COBIT 2019, Madurez Digital, Definición de términos).
- **Parte 4:** Metodología (Tipo/nivel, Unidad de estudio e informantes simulados, Cuestionario 24 ítems, Algoritmo 10 pasos, Procesamiento Python/draw.io, Aspectos éticos Ley N.° 29733).
- **Parte 5:** Resultados (Caracterización, Arquitectura $P \times D$, Infraestructura y $S \times P$, Nivel de madurez y radar, Brechas priorizadas, **Plan de mejora a corto/mediano/largo plazo con modernización de sistemas legados e incorporación de agentes y modelos de IA**, Conclusiones por objetivo y Recomendaciones).
  - *Corto plazo (0–6 meses):* Respaldos automáticos en la nube, política de contraseñas y cumplimiento Ley N.° 29733; inventario único de datos maestros; agente conversacional (IA) básico en *Urbano 360* / WhatsApp para consultas de rastreo y reducción de reclamos en Call Center.
  - *Mediano plazo (6–18 meses):* Migración del sistema legado (PHP 5.6 / CodeIgniter 3 / MySQL 5.6) a arquitectura moderna con APIs REST; tableros BI gerenciales; modelo de IA/validación automática (OCR/LLM) para depuración de archivos planos, direcciones y cargos escaneados.
  - *Largo plazo (>18 meses):* Integración ERP/WMS unificada con modelos predictivos de IA para optimización de rutas de última milla, pronóstico de demanda y detección temprana de anomalías en *Check Points*.
- **Parte 6:** Referencias bibliográficas en formato **APA 7.ª edición** (mínimo 10 referencias, combinando las de la guía y las tesis de Urbano Express).
- **Parte 7:** Anexos A–F (Nota de simulación académica, Matriz de consistencia, Cuestionario tabulado, Evidencias documentales, Diagramas `.drawio`/`.png`, Código Python y Excel).

### Fase 5: Preparación de Sustentación (Criterio 7 — 2 pts)
- **Paso 5.1:** Generar resumen ejecutivo o guion de exposición para la sustentación individual.

### Fase 6: Control de Versiones y Respaldo en la Nube (GitHub)
- **Paso 6.1:** Inicializar repositorio Git en `D:\Inf emp\darc\`, configurar `.gitignore` apropiado (sin excluir los entregables ni diagramas) y realizar commits ordenados.
- **Paso 6.2:** Conectar al repositorio remoto y subir todo el proyecto a la rama `main`:
  ```bash
  git remote add origin https://github.com/spyritus569/Inf_emp.git
  git branch -M main
  git push -u origin main
  ```

---

## 3. Siguiente Paso
Ejecutar la **Fase 1 y Fase 2** (datos simulados + `diagnostico_urbano.py` + Excel + radar), luego **Fase 3** (diagramas `draw.io`), **Fase 4** (informe completo) y finalmente **Fase 6** (subida completa de `darc/` a GitHub).
