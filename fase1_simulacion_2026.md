# Fase 1: Consolidación de Datos y Simulación Controlada — Urbano Express Perú S.A. (2026)

- **Integrantes:** Diego Adolfo Romani Cotohuanca (`214188`) y Bill Jonatan López Mamani
- **Curso:** Informática Empresarial — UNA Puno, FIE | **Docente:** Dr. Adalberto Calsín Sánchez

> **Política de Transparencia Académica:** Este documento consolida la **Fase 1** del `PLAN_TRABAJO.md`. Todo dato de identificación, historia, estructura, servicios y sistemas base proviene de fuentes reales documentadas en [datos_urbano_express.md](file:///d:/Inf%20emp/datos_urbano_express.md). Los datos operativos de campo proyectados a **noviembre de 2026** (ventas anuales en UIT, informantes simulados, inventario TI detallado, respuestas al cuestionario de 24 ítems y matrices de arquitectura) son **simulados de forma controlada** para fines académicos del curso *Informática Empresarial* (UNA Puno – FIE), manteniendo estricta coherencia con las brechas documentadas en Sandoval (2018), León y Vargas (2020), González y Burgos (2022) y Manay (2017).

---

## 1. Validación de Datos Reales Base (Paso 1.1)

Se validan como base oficial los datos reales registrados en [datos_urbano_express.md](file:///d:/Inf%20emp/datos_urbano_express.md) y [datos_urbano_express.json](file:///d:/Inf%20emp/datos_urbano_express.json):

- **Razón Social / RUC:** URBANO EXPRESS PERÚ S.A. / `20506440735` (Sociedad Anónima, inicio de actividades: `05/05/2003`, estado `ACTIVO / HABIDO`).
- **Domicilio Fiscal y Sucursal de Referencia:** Sede principal en `Av. Argentina Nro. 3127, Lima` y sucursal local en `Jr. Cajamarca Nro. 262, Puno` (Código de establecimiento anexo 0031), además de agencias regionales en Arequipa, Chiclayo, Piura y Trujillo.
- **Personal:** Entre `1,248` y `1,302` trabajadores en planilla según SUNAT (ej. `1,295` trabajadores y `25` prestadores de servicio en julio de 2018).
- **Direccionamiento y Estructura:** Visión, Misión, 8 valores estratégicos y organigrama (Directorio; Control y Auditoría, Asuntos Legales; Gerencias de RR.HH., Administración, Finanzas, Distribución, Operaciones y Comercial).
- **Sistemas Reales Identificados:** *Urbano 2.01*, *Urbano Iridio*, *Urbano 360*, *Sistema Check Points*, *Dannaconnect*, *Sistema de Control de Impresiones* (`PHP 5.6.3` + `CodeIgniter 3.0.6` + `MySQL 5.6.21`), *Facturación Electrónica / PLE SUNAT* y *Microsoft Excel / Archivos de texto plano*.

---

## 2. Clasificación Empresarial y Ventas Estimadas en UIT — 2026 (Paso 1.2)

De acuerdo con la **Ley N.° 30056**, una empresa clasifica como **Gran Empresa** cuando sus ventas anuales superan las **2,300 UIT** (mientras que la Mediana Empresa se ubica entre > 1,700 y 2,300 UIT).

| Parámetro | Naturaleza | Valor / Estimación 2026 | Sustento |
| :--- | :--- | :--- | :--- |
| **Trabajadores en planilla** | **Real** (SUNAT / Sandoval, 2018) | `1,295` trabajadores (+25 prestadores) | Supera ampliamente el umbral de 250 trabajadores. |
| **Ventas anuales estimadas (UIT)** | **Simulado** *(entorno académico)* | **`~18,500 UIT` anuales** (> 2,300 UIT) | Estimación conservadora para un operador postal y logístico nacional con >1,295 colaboradores y cartera corporativa (bancos, telecomunicaciones, retail). |
| **Clasificación resultante** | **Real + Simulado** | **Gran Empresa** | Cumple el criterio legal de ventas anuales > 2,300 UIT (Ley N.° 30056). |

---

## 3. Perfil de Informantes Simulados — Trabajo de Campo 2026 (Paso 1.2)

Para cumplir con el **Criterio 2 de la rúbrica** (*"aplicar el cuestionario de la sección 8 al menos a un directivo y a usuarios de las áreas principales"*), se define el siguiente panel de **5 informantes clave** seleccionados de manera intencional:

| Cód. | Cargo del Informante (Simulado) | Área / Rol | Enfoque de la Entrevista y Cuestionario |
| :--- | :--- | :--- | :--- |
| **INF-01** | Jefe de Operaciones / Sucursal | **Directivo** (Operaciones y Gestión) | Alineamiento estratégico, KPIs (*Check Points*), presupuesto TI, prioridades e importancia por dimensión. |
| **INF-02** | Coordinador de Procesamiento de Datos y Soporte TI | **TI / Procesamiento de Datos** | Stack legado (`PHP 5.6 / CodeIgniter 3 / MySQL 5.6`), servidor local de *backup*, archivos planos, seguridad y respaldos. |
| **INF-03** | Supervisor de Despacho y Distribución | **Distribución / Última Milla** | Uso de *Urbano Iridio*, *Check Points*, asignación de rutas, cargos físicos/escaneados y errores de impresión. |
| **INF-04** | Especialista de Atención al Cliente y Comercial | **Call Center / Comercial** | Uso de *Urbano 360*, *Urbano 2.01*, *Dannaconnect*, reclamos en Call Center (20 %) y falta de APIs REST para clientes. |
| **INF-05** | Analista de Contabilidad y Gestión Humana | **Finanzas / RR.HH.** | Facturación electrónica, PLE SUNAT, registro de consumibles de impresión, control de asistencia y rotación de personal. |

---

## 4. Inventario TI Detallado — Base Real + Simulación 2026 (Paso 1.2)

Este inventario sirve de insumo directo para la **Fase 2** (matriz $S \times P$) y la **Fase 3** (Diagrama de Red / Centro de Datos en `draw.io`).

### 4.1 Servidores y Almacenamiento
| Equipo / Nodo | Naturaleza | Especificaciones Técnicas | Función / Software Alojado | Estado / Brecha 2026 |
| :--- | :--- | :--- | :--- | :--- |
| **SRV-APP-01** (Lima - Procesamiento de Datos) | **Base real** (Sandoval, 2018) + detalle simulado | Servidor local reutilizado de *backup* (Xeon E3, 16 GB RAM, 2×2 TB HDD RAID 1, Linux/Apache) | *Sistema de Control de Impresiones* (`PHP 5.6.3`, `CodeIgniter 3.0.6`, `MySQL 5.6.21`) | **Crítico:** Stack sin soporte de seguridad ni parches en 2026; riesgo de fallo de disco. |
| **SRV-CORE-01** (Lima - Sede Principal) | **Base real** + detalle simulado | Servidor Rack corporativo (Intel Xeon Silver, 64 GB RAM, SSD/SAS 4 TB RAID 10) | Core operativo: *Urbano Iridio*, *Urbano 2.01*, *Urbano 360*, *Check Points* | **Limitado:** Sin APIs REST/JSON modernas ni módulo BI integrado. |
| **SRV-ADM-01** (Lima - Sede Principal) | **Simulado** | Servidor de archivos y gestión tributaria (32 GB RAM, 4 TB HDD) | PLE SUNAT, Facturación Electrónica, repositorios Excel y copias locales | **Riesgo:** Respaldos locales manuales; sin replicación automática en la nube. |

### 4.2 Estaciones de Trabajo, Periféricos e Impresión
- **Estaciones de trabajo (simulado coherente a 1,295 colaboradores):** ~420 equipos entre PCs de escritorio y laptops corporativas distribuidas en Sede Principal Lima (~180), 4 agencias regionales principales (~160 entre Arequipa, Trujillo, Chiclayo y Piura) y sucursales departamentales (~80; ej. **6 estaciones en Sucursal Puno**).
- **Equipamiento operativo especializado (base real + simulado):**
  - Impresoras láser industriales de alto volumen (áreas de Procesamiento de Datos y Mecanizado).
  - Impresoras térmicas de etiquetas y códigos de barras; escáneres de alta velocidad para digitalización de cargos.
  - Terminales móviles / smartphones para mensajeros y motorizados en ruta.

### 4.3 Redes, Comunicaciones y Seguridad Perimetral (Simulado)
- **Sede Principal (Lima):** Enlace dedicado de fibra óptica simétrica (`1 Gbps`), Firewall perimetral (NGFW) con VPN Site-to-Site, switches administrables Capa 2/3 (`48 puertos`) y Access Points Wi-Fi corporativos.
- **Agencias Regionales y Sucursales (ej. Puno, Trujillo, Arequipa):** Enlaces de banda ancha empresarial (`100–300 Mbps`) conectados por túnel VPN a Lima; sin enlace de contingencia (failover) en sucursales menores.
- **Brechas de Seguridad:** Ausencia de copias de respaldo automatizadas en la nube, falta de EDR centralizado en estaciones de sucursales, intercambio de bases sensibles (tarjetas, estados de cuenta) mediante textos planos/Excel con controles débiles frente a la **Ley N.° 29733**.

### 4.4 Software y Personal TI
- **Sistemas en producción:** *Urbano 2.01*, *Urbano Iridio*, *Urbano 360*, *Check Points*, *Dannaconnect*, *Control de Impresiones (PHP 5.6)*, *PLE SUNAT / Facturación Electrónica*, *Excel / Textos planos*.
- **Personal TI (simulado):** Equipo centralizado en Lima (1 Jefe de TI, 2 administradores de redes/infraestructura, 3 desarrolladores/soporte); las sucursales como Puno reciben soporte remoto.

---

## 5. Matrices de Arquitectura de Información (Insumo para Fase 2)

### 5.1 Matriz Procesos $\times$ Clases de Datos ($P \times D$)
Convención: `C` = Crea, `U` = Usa.

| Proceso \ Clase de Datos | Clientes Corp. | Bases de Envíos | Órdenes Impresión | Guías y Rutas | Cargos Entrega | Reclamos | Facturas | Consumibles Impr. | Personal / Planillas |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Admisión y Recepción** | U | **C** | | | | | U | | |
| **2. Procesamiento de Datos** | U | **C** *(dup.)* | **C** | | | | | | |
| **3. Mecanizado e Impresión** | | U | U | | | | | U | |
| **4. Despacho y Ruta** | | U | | **C** | | | | | U |
| **5. Distribución y Entrega** | | U | | U | **C** | U | | | |
| **6. Atención al Cliente** | U | U | | U | U | **C** | | | |
| **7. Comercial** | **C** | | | | | U | U | | |
| **8. Contabilidad y Finanzas** | U | | U | | U | | **C** | U | U |
| **9. Recursos Humanos** | | | | | | | | | **C** |

- **Alertas de validación esperadas:**
  1. **Redundancia (`Bases de Envíos`):** La crean 2 procesos (`Admisión y Recepción` y `Procesamiento de Datos`) debido al manejo de archivos planos/Excel duplicados (Sandoval, 2018).
  2. **Dato huérfano (`Consumibles de Impresión`):** Ningún proceso la crea formalmente (refleja la falta de registro de papel, tinta y tóner documentada en Sandoval, 2018).

### 5.2 Matriz Sistemas $\times$ Procesos ($S \times P$)
Convención: `1` = El sistema da soporte formal al proceso.

| Sistema \ Proceso | Admisión | Proc. Datos | Mecanizado | Despacho | Distribución | At. Cliente | Comercial | Contabilidad | RR.HH. |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Urbano 2.01 (Rastreo)** | | | | | 1 | 1 | | | |
| **Urbano Iridio** | 1 | | | 1 | 1 | | | | |
| **Urbano 360 (Portal)** | 1 | | | | | 1 | 1 | | |
| **Sistema Check Points** | | | | 1 | 1 | | | | |
| **Dannaconnect** | | 1 | | | | 1 | | | |
| **Control de Impresiones (PHP 5.6)** | | 1 | | | | | | | |
| **PLE / Facturación Electrónica** | | | | | | | | 1 | |

- **Brechas esperadas ("proceso sin soporte"):** `Mecanizado e Impresión` (`0` sistemas formales; recepción física/manual de impresiones con pérdidas) y `Recursos Humanos` (`0` sistemas corporativos integrados para control de asistencia, rotación y bienestar laboral).

---

## 6. Respuestas Simuladas al Cuestionario de 24 Ítems (Escala COBIT 0–5)

Escala: `0` Inexistente · `1` Inicial/informal · `2` Repetible · `3` Definido y documentado · `4` Gestionado y medido · `5` Optimizado.

| Dimensión | Cód. | Ítem (Sección 8 de la Guía) | Puntaje (0–5) | Justificación Real + 2026 |
| :--- | :---: | :--- | :---: | :--- |
| **Estrategia** | E1 | Plan estratégico escrito y vigente | **3** | Visión, misión y 8 valores definidos corporativamente (Sandoval, 2018). |
| *(Peso: 0.20,* | E2 | Plan de sistemas/TI alineado al plan estratégico | **1** | Desarrollos reactivos (ej. servidor de *backup* reutilizado); sin plan TI integral. |
| *Imp.: 4)* | E3 | Inversiones en TI evaluadas con costo-beneficio | **2** | Evaluaciones puntuales por proyecto, sin gobierno TI formal. |
| | E4 | Gerencia toma decisiones con indicadores (KPI) | **2** | Uso de *Check Points*, pero sin tableros gerenciales integrados. |
| **Procesos** | P1 | Procesos principales documentados | **3** | Procesos operativos definidos (Manay, 2017; Sandoval, 2018). |
| *(Peso: 0.20,* | P2 | Procesos clave están automatizados | **2** | Automatización parcial (*Iridio*), con tramos manuales en Mecanizado. |
| *Imp.: 5)* | P3 | Información fluye entre áreas sin volver a digitarse | **1** | Dependencia de textos planos y Excel entre clientes, Procesamiento y Mecanizado. |
| | P4 | Se miden tiempos, costos y errores de los procesos | **2** | Se miden entregas, pero faltan costos de consumibles y errores de impresión. |
| **Personas** | H1 | Personal tiene competencias digitales básicas | **3** | Personal operativo maneja aplicativos internos y ofimática básica. |
| *(Peso: 0.15,* | H2 | Capacitación periódica en herramientas informáticas | **1** | Alta rotación (10 %→30 %) y brechas de comunicación interna (León y Vargas, 2020). |
| *Imp.: 3)* | H3 | Existe un responsable (interno o externo) de TI | **3** | Área de TI / Procesamiento en Lima; soporte remoto en sucursales. |
| | H4 | Existe una cultura de uso de datos para decidir | **2** | Uso parcial de indicadores en jefaturas; baja adopción en campo. |
| **Tecnología** | T1 | Equipos suficientes y actualizados | **2** | Parque operativo funcional, pero con servidor local reutilizado de *backup*. |
| *(Peso: 0.15,* | T2 | Software licenciado y adecuado | **1** | Stack legado crítico en 2026 (`PHP 5.6.3`, `CodeIgniter 3.0.6`, `MySQL 5.6.21`). |
| *Imp.: 5)* | T3 | Conectividad a internet estable y suficiente | **3** | Enlaces corporativos en Lima y agencias regionales. |
| | T4 | Se usan servicios en la nube o comercio electrónico | **1** | Portales web tradicionales sin APIs REST/JSON ni servicios cloud modernos. |
| **Datos** | D1 | Datos maestros únicos, sin duplicidad | **1** | Duplicidad de bases en Excel y archivos planos entre áreas. |
| *(Peso: 0.15,* | D2 | Datos exactos, completos y oportunos | **2** | Errores en direcciones e impresiones reportados en operación. |
| *Imp.: 4)* | D3 | Gerencia recibe reportes automáticos | **2** | Reportes parciales de *Check Points* y *PLE*; consolidación manual en Excel. |
| | D4 | Se analizan datos con tableros o herramientas BI | **1** | Ausencia de tableros BI y analítica predictiva de demanda/rutas. |
| **Seguridad** | S1 | Copias de seguridad periódicas y probadas | **1** | Respaldos locales manuales; sin copias automáticas en la nube. |
| *(Peso: 0.15,* | S2 | Control de accesos, usuarios y contraseñas | **2** | Accesos básicos en aplicativos, pero débiles en archivos planos/Excel. |
| *Imp.: 5)* | S3 | Antivirus y actualizaciones al día | **1** | Software legado sin soporte ni parches de seguridad en 2026. |
| | S4 | Plan de contingencia y cumplimiento Ley N.° 29733 | **1** | Brechas en contingencia y protección de datos personales en sucursales. |

### Resumen Preliminar de Madurez (a verificar en Python en Fase 2)
- **Puntajes promedio por dimensión ($s_k$):** Estrategia `2.00` · Procesos `2.00` · Personas `2.25` · Tecnología `1.75` · Datos `1.50` · Seguridad `1.25`.
- **Índice de Madurez ($IM$):** $\frac{0.20(2.00) + 0.20(2.00) + 0.15(2.25) + 0.15(1.75) + 0.15(1.50) + 0.15(1.25)}{5} \times 100 = \mathbf{36.25\%}$ (**Nivel: Básico**).
- **Ranking de Prioridad ($g_k \times \text{Importancia}$):**
  1. **Seguridad** (`18.75`)
  2. **Tecnología** (`16.25`)
  3. **Procesos** (`15.00`)
  4. **Datos** (`14.00`)
  5. **Estrategia** (`12.00`)
  6. **Personas** (`8.25`)
