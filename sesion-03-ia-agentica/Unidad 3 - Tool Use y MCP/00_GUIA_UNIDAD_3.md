# Unidad 3 · Tool Use, Ejecución de Código y MCP en la Docencia

## 1. Propósito de la Unidad
En esta unidad el docente descubre cómo dotar a su agente de **herramientas externas (Function Calling)** para que pueda consultar bases de datos institucionales, ejecutar cálculos estadísticos deterministas y conectarse mediante el estándar **Model Context Protocol (MCP)** a plataformas como Google Drive, Google Sheets, Moodle o Canvas.

## 2. Paradigma Zero-Code en el Aula
El docente no necesita escribir la firma de funciones ni lidiar con bibliotecas de llamadas en Python:
- Pide a **Antigravity / Gemini** qué herramienta necesita en lenguaje natural: *"Crea una herramienta que consulte el porcentaje de asistencia de un alumno dado su código"*.
- El agente escribe la función, la dota de anotaciones de tipo y docstrings, y la conecta al bucle de ejecución.
- En tareas complejas (ej. calcular curvas de notas ponderadas), el agente ejecuta código Python en un entorno aislado (*sandbox*), garantizando exactitud matemática absoluta.

---

## 3. Mapa de Lecciones y Laboratorios

| Lección | Contenido | Archivo |
| :---: | :--- | :--- |
| **3.1** | El LLM que solicita herramientas: de generador de texto a decisor | [`3.1_Uso_de_Herramientas_por_el_LLM.md`](./3.1_Uso_de_Herramientas_por_el_LLM.md) |
| **3.2** | Diseño de herramientas para la gestión académica del docente | [`3.2_Creacion_de_Tools_para_el_Docente.md`](./3.2_Creacion_de_Tools_para_el_Docente.md) |
| **3.3** | **LABORATORIO:** Sintaxis de Tools y control de bucle `max_turns` con Antigravity | [`3.3_LAB_Sintaxis_de_Tools_con_Antigravity.md`](./3.3_LAB_Sintaxis_de_Tools_con_Antigravity.md) |
| **3.4** | **LABORATORIO:** Ejecución de Código en Sandbox para Ponderaciones Complejas | [`3.4_LAB_Ejecucion_de_Codigo_en_Sandbox_para_Notas.md`](./3.4_LAB_Ejecucion_de_Codigo_en_Sandbox_para_Notas.md) |
| **3.5** | Conexión al Ecosistema Universitario con Model Context Protocol (MCP) | [`3.5_Conexion_al_Ecosistema_Docente_con_MCP.md`](./3.5_Conexion_al_Ecosistema_Docente_con_MCP.md) |
