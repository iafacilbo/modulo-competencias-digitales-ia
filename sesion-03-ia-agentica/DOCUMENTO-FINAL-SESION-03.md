# SESIÓN 03: INTELIGENCIA ARTIFICIAL AGÉNTICA — DE LA TEORÍA A LA PRÁCTICA PROFESIONAL

Bienvenidos a la Sesión 03. Hoy dejamos atrás el paradigma de la generación de un solo intento para adentrarnos en los sistemas agénticos: flujos de inteligencia artificial capaces de descomponer problemas complejos, razonar iterativamente, invocar herramientas externas y evaluar sus propios resultados con rigor profesional. Comencemos.

<div class="pregunta-problematizadora">
  <div class="problematizadora-icono">💡</div>
  <div class="problematizadora-cuerpo">
    <span class="problematizadora-etiqueta">DISPARADOR COGNITIVO DE INICIO</span>
    <h3 class="problematizadora-titulo">El dilema del correo docente: ¿Por qué la IA falla en lo cotidiano?</h3>
    <p>Imaginen la siguiente situación, común para cualquier profesor: <em>un estudiante les escribe el viernes a última hora pidiendo reprogramar su examen porque estuvo enfermo, pero no adjunta certificado y pregunta qué temas entrarán en el recuperatorio</em>.</p>
    <p>Si le pasamos ese correo a un LLM en un único prompt pidiéndole <em>"Redacta la respuesta oficial del profesor"</em>, el modelo cometerá con frecuencia uno de dos errores graves: <strong>o inventa una fecha y promete excepciones que violan el reglamento de la universidad, o redacta un mensaje tan frío y genérico que no resuelve ninguna duda concreta</strong>.</p>
    <p class="problematizadora-cierre"><strong>La pregunta clave para nuestra clase:</strong> Si los modelos actuales tienen miles de millones de parámetros y han leído bibliotecas enteras, <em>¿por qué son incapaces de responder con fiabilidad un trámite docente elemental de tres párrafos en un solo intento?</em> La respuesta no está en el tamaño del modelo, sino en <strong>la arquitectura del proceso</strong>.</p>
  </div>
</div>

<div class="objetivos-aprendizaje">
  <div class="objetivos-header">
    <span class="objetivos-insignia">RESULTADOS DE APRENDIZAJE OPERATIVOS</span>
    <h3 class="objetivos-titulo">¿Qué serás capaz de construir al finalizar esta sesión?</h3>
  </div>
  <div class="objetivos-grid">
    <div class="objetivo-card">
      <div class="objetivo-num">01</div>
      <div class="objetivo-texto"><strong>Descomponer tareas complejas</strong> en etapas discretas, determinando qué pasos requieren razonamiento lingüístico y cuáles exigen herramientas deterministas.</div>
    </div>
    <div class="objetivo-card">
      <div class="objetivo-num">02</div>
      <div class="objetivo-texto"><strong>Seleccionar el grado de autonomía</strong> y el patrón de diseño idóneo (Reflexión, Herramientas, Planificación o Multi-Agente) según el nivel de predictibilidad requerido.</div>
    </div>
    <div class="objetivo-card">
      <div class="objetivo-num">03</div>
      <div class="objetivo-texto"><strong>Auditar trazas intermedias (<em>traces</em>)</strong> y diseñar evaluaciones empíricas objetivas y subjetivas para erradicar fallos antes de pasar a producción.</div>
    </div>
    <div class="objetivo-card">
      <div class="objetivo-num">04</div>
      <div class="objetivo-texto"><strong>Construir en equipo un agente docente funcional</strong> en el Laboratorio Práctico de 60 minutos, evaluado bajo rúbrica de calidad profesional.</div>
    </div>
  </div>
</div>

---

# BLOQUE I: FUNDAMENTOS Y CAMBIO DE PARADIGMA

<div class="bloque-hero bloque-hero-1">
  <div class="hero-tag">BLOQUE I • FUNDAMENTOS DE ARQUITECTURA</div>
  <h2 class="hero-title">El Fin del Primer Intento y el Espectro de Autonomía</h2>
  <p class="hero-desc">Por qué la arquitectura iterativa supera la fuerza bruta del modelo, cómo transitar de la línea recta al ciclo continuo y cómo graduar la autonomía desde secuencias rígidas hasta la autodirección.</p>
  <div class="hero-pills">
    <span class="pill">Ciclo Continuo</span>
    <span class="pill">Gradiente de Autonomía</span>
    <span class="pill">Paralelismo Modular</span>
    <span class="pill">Previsibilidad vs. Flexibilidad</span>
  </div>
</div>


## 1. El despertar de los flujos agénticos: El fin del primer intento
---


**1.1. El cambio de paradigma: De la línea recta al ciclo continuo.**


El uso tradicional de un LLM consiste en pedirle un texto completo en una única llamada. Equivale a exigirle a un profesor universitario redactar un microensayo académico de una sola página para abrir el debate de su clase, tecleando desde la primera palabra hasta el punto final sin tocar jamás la tecla de retroceso (*backspace*). 

Un **flujo de IA agéntica** rompe esa restricción sustituyendo la generación directa por un **ciclo iterativo**: planificar, buscar fuentes, redactar y evaluar críticamente. Aunque demande mayor tiempo de cómputo, entrega un análisis con un nivel de profundidad y rigor conceptual inalcanzable en un único intento.

```
[ Generación Directa ]
Prompt inicial ───────────────────────────────────────────► Resultado final (rígido / superficial)

[ Flujo Agéntico ]
Objetivo ──► Planificar ──► Consultar Fuentes ──► Redactar ──► Reflexionar/Editar ──► Entrega Final
                 ▲                                                    │
                 └────────────────── Corregir / Ajustar ──────────────┘
```

---


**1.2. Anatomía de un flujo de trabajo agéntico.**


En lugar de delegar todo el esfuerzo en una instrucción aislada, el sistema opera a través de un circuito de etapas interconectadas:

```
┌────────────────────────────────────────────────────────────────────────┐
│                   CIRCUITO ITERATIVO PASO A PASO                       │
├────────────────────────────────────────────────────────────────────────┤
│ 1. Planificación        ► Esboza la tesis y las secciones del texto.  │
│ 2. Detección de vacíos  ► Formula preguntas y términos de búsqueda.    │
│ 3. Herramientas web     ► Consulta APIs para extraer artículos clave.  │
│ 4. Primer borrador      ► Sintetiza la evidencia y redacta el ensayo.  │
│ 5. Reflexión crítica    ► Un LLM editor detecta fallas de coherencia.  │
│ 6. Humano en el bucle   ► El docente valida las fuentes principales.   │
│ 7. Versión definitiva   ► Reescribe y pule el texto para el debate.    │
└────────────────────────────────────────────────────────────────────────┘
```

---


**1.3. La habilidad maestra: Descomposición de tareas (*Task Decomposition*).**


El núcleo del diseño agéntico radica en **descomponer una meta compleja en pasos concretos y manejables**. La efectividad no proviene de escribir una instrucción interminable, sino de estructurar una cadena lógica donde cada módulo ejecuta una acción precisa y transfiere su resultado al siguiente eslabón.

---

<div class="ejemplo-practico">


**1.4. Caso práctico docente: Creación de un microensayo detonador para clase.**


Un profesor necesita un **ensayo de una página para iniciar el debate semanal sobre los dilemas éticos de la IA en la evaluación universitaria**. En lugar de pedirle a ChatGPT que lo redacte de golpe, un flujo agéntico lo resuelve así:

```
[ PASO 1: Plan de Tesis ]
Definir la pregunta provocadora: "¿Evaluar con IA vulnera la justicia formativa?"
         │
         ▼
[ PASO 2: Herramientas y Búsqueda ]
Localizar 2 estudios recientes sobre sesgos en calificación automatizada.
         │
         ▼
[ PASO 3: Redacción del Borrador (1 pág.) ]
Estructurar: Apertura provocadora + Casos reales + Tensión ética central.
         │
         ▼
[ PASO 4: Reflexión y Edición ]
Un agente crítico revisa: "¿El tono invita al debate o cierra la discusión?"
         │
         ▼
[ PASO 5: Validación Docente (Human-in-the-Loop) ]
El profesor confirma que los ejemplos coinciden con la realidad del alumnado.
         │
         ▼
[ RESULTADO FINAL ]
Ensayo listo para proyectar y discutir durante los primeros 10 minutos de clase.
```

---

</div>

---


**1.5. Comparativa directa: Dos formas opuestas de trabajar.**


| Criterio | Generación Directa (Tradicional) | Flujo Agéntico (Iterativo) |
| :--- | :--- | :--- |
| **Mecánica** | Una instrucción única genera el texto completo de corrido. | Ciclo estructurado de pasos sucesivos con margen de corrección. |
| **Fuentes** | Depende solo de la memoria interna estática del modelo. | Emplea herramientas de búsqueda para extraer literatura vigente. |
| **Control de calidad** | No analiza inconsistencias ni autocorrige fallos. | Aplica revisión crítica y facilita la validación del docente. |
| **Tiempo** | Respuesta inmediata en pocos segundos. | Mayor tiempo de ejecución por iteración y procesamiento. |
| **Resultado final** | Respuestas con frecuencia genéricas y predecibles. | Contenido sólido, documentado y listo para discusión pedagógica. |

---

---

## 2. El espectro de autonomía de la IA agéntica
---


**2.1. Más allá del debate binario: La autonomía como espectro continuo.**


En inteligencia artificial, discutir si un sistema es o no un "agente genuino" es una discusión estéril. En la práctica, lo **agéntico opera como un gradiente**: las soluciones no se dividen rígidamente entre autónomas y no autónomas, sino que coexisten a lo largo de un espectro continuo según el margen de decisión que deleguemos en el modelo.

```
┌────────────────────────────────────────────────────────────────────────┐
│                      EL GRADIENTE DE AGENTICIDAD                       │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│   BAJA AUTONOMÍA              MEDIA AUTONOMÍA         ALTA AUTONOMÍA   │
│  [Flujo Fijo en Código]     [Decisiones Acotadas]   [Flujo Autodirigido]
│  ├── Secuencia rígida       ├── Herramientas fijas  ├── Crea y usa tools
│  └── Cero desvíos           └── Ramas condicionales └── Autocorrección │
│                                                                        │
│  ◄─────────────────────────── CONTROL ───────────────────────────────► │
│  PREDECIBLE / REPRODUCIBLE                            FLEXIBLE / ABIERTO│
└────────────────────────────────────────────────────────────────────────┘
```

---


**2.2. ¿Quién gobierna la secuencia?: Determinismo vs. Autodirección.**


La ubicación exacta de cualquier herramienta en este continuo responde a un único criterio técnico: **quién determina el siguiente paso a ejecutar**.

```
┌────────────────────────────────────────────────────────────────────────┐
│            ARQUITECTURA DE CONTROL: ¿QUIÉN DECIDE EL PASO?             │
├───────────────────────────────────┬────────────────────────────────────┤
│   SISTEMA DE BAJA AUTONOMÍA       │    SISTEMA DE ALTA AUTONOMÍA       │
│      (Gobernado por Código)       │        (Gobernado por LLM)         │
├───────────────────────────────────┼────────────────────────────────────┤
│  • Control humano determinista    │  • Delegación abierta al modelo   │
│  • Secuencia fija programada      │  • Decide dinámicamente el camino │
│  • Herramientas preasignadas      │  • Selecciona y orquesta tools    │
│  • LLM restringido a redactar     │  • Crea código y autoevalúa fin   │
└───────────────────────────────────┴────────────────────────────────────┘
```

---

<div class="ejemplo-practico">


**2.3. Caso de estudio docente: Dos caminos para elaborar un marco teórico.**


Un profesor universitario debe estructurar el estado del arte para postular a un fondo de investigación institucional sobre metodologías activas. Dependiendo del grado de autonomía implementado, el flujo se comporta de dos maneras radicalmente distintas:


* **A. Flujo Determinista (Baja autonomía: Control estricto):**


```
[ Entrada del Docente ] ──► Solicita estado del arte sobre metodologías activas
           │
           ▼
[ Paso 1: Fijo en Código ] ──► Extrae 3 palabras clave predeterminadas
           │
           ▼
[ Paso 2: Fijo en Código ] ──► Consulta API de Scopus y descarga 5 resúmenes
           │
           ▼
[ Paso 3: Fijo en Código ] ──► LLM consolida los 5 resúmenes en un borrador
           │
           ▼
[ Resultado Entregado ]   ──► Texto final estructurado sin variaciones
```


* **B. Flujo Autodirigido (Alta autonomía: Adaptabilidad situacional):**


```
                       [ Entrada del Docente ]
                                  │
                                  ▼
                [ LLM Evalúa Objetivo y Contexto ]
                                  │
         ┌────────────────────────┴────────────────────────┐
         ▼                                                 ▼
[ ¿Qué repositorios consultar? ]                 [ ¿Cuántos artículos? ]
(Scopus / SciELO / Preprints)                    (Determina según vacío)
         │                                                 │
         └────────────────────────┬────────────────────────┘
                                  ▼
                     [ Consulta Herramientas ]
                                  │
         ┌────────────────────────┴────────────────────────┐
         │ ¿Encuentra actas en PDF escaneadas?             │
         ▼                                                 │
[ LLM ejecuta conversor OCR / texto ]                      │
         │                                                 │
         └────────────────────────┬────────────────────────┘
                                  ▼
                    [ Redacción de Borrador ]
                                  │
                                  ▼
                 [ LLM Ejecuta Autoevaluación ]
             "¿Faltan autores clave o metodologías?"
                                  │
             ┌────────────────────┴────────────────────┐
             ▼ [Sí: Vacío detectado]                   ▼ [No: Completo]
   [ Nueva búsqueda focalizada ]             [ Entrega Marco Teórico ]
```

---

</div>

---


**2.4. La balanza de diseño: Previsibilidad vs. Flexibilidad.**


La mayor autonomía no garantiza superioridad pedagógica ni operativa. El éxito radica en emparejar el nivel de autonomía con la tolerancia al error de cada labor:

```
┌────────────────────────────────────────────────────────────────────────┐
│                 MATRIZ DE DECISIÓN: CONTROL VS EXPLORACIÓN             │
├────────────────────┬─────────────────────┬─────────────────────────────┤
│ Criterio           │ Flujo Determinista  │ Flujo Autodirigido          │
├────────────────────┼─────────────────────┼─────────────────────────────┤
│ Mecánica           │ Pasos codificados   │ Secuencia viva elegida por  │
│                    │ de antemano         │ el LLM en tiempo real       │
│ Previsibilidad     │ Máxima (reproducible│ Variable (respuestas ricas  │
│                    │ y auditable)        │ pero no idénticas)          │
│ Aplicación docente │ Calificación con    │ Estado del arte, lluvia de  │
│ ideal              │ rúbrica formal      │ ideas pedagógicas           │
│ Estado técnico     │ Estándar probado    │ Vanguardia y campo de       │
│                    │ en producción       │ investigación activa        │
└────────────────────┴─────────────────────┴─────────────────────────────┘
```

> **Regla de oro:** Donde la reproducibilidad y el rigor normativo son indispensables, los flujos con menor autonomía aportan la consistencia necesaria. Donde el problema es abierto e incierto, la autonomía alta ofrece su mayor ventaja.

---

---

## 3. Beneficios y ventajas de los flujos de trabajo agénticos
---


**3.1. La arquitectura supera la fuerza bruta del modelo.**


El mayor valor de un flujo agéntico no reside en esperar un modelo gigantesco y costoso, sino en **organizar el proceso**. Incorporar ciclos de reflexión y autocorrección genera un salto cualitativo superior al avance entre generaciones enteras de modelos de lenguaje: un modelo previo integrado en un flujo iterativo supera con creces a un modelo de última generación utilizado en un solo intento directo.

```
┌────────────────────────────────────────────────────────────────────────┐
│             RENDIMIENTO: GENERACIÓN DIRECTA VS. FLUJO AGÉNTICO         │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  [Modelo Base Directo]        ████ 40%                                 │
│                                                                        │
│  [Modelo Avanzado Directo]    ███████ 67%                              │
│                                                                        │
│  [Modelo Base + Flujo Agéntico] ████████████████ Supera al avanzado    │
│  (Con Reflexión y Ajuste)                                              │
│                                                                        │
│  * Lección de diseño: La retroalimentación reflexiva multiplica la     │
│    capacidad de razonamiento sin cambiar de modelo base.               │
└────────────────────────────────────────────────────────────────────────┘
```

> **Principio docente:** No necesitas la tecnología más cara del mercado; necesitas diseñar un proceso donde el sistema pueda revisar y corregir su propio borrador.

---


**3.2. Paralelismo: Velocidad frente a la secuencialidad humana.**


Aunque una consulta agéntica toma unos segundos más que un *prompt* estándar, **su aceleración real proviene del procesamiento paralelo**. Una persona tardaría horas buscando y leyendo fuentes de una en una; un flujo agéntico delega consultas simultáneas a múltiples instancias para recopilar y sintetizar información en cuestión de instantes.

```
┌────────────────────────────────────────────────────────────────────────┐
│             PROCESAMIENTO SECUENCIAL VS. EJECUCIÓN PARALELA            │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  [ BÚSQUEDA HUMANA SECUENCIAL (Lenta) ]                                │
│  Buscar tema A ──► Leer fuente ──► Buscar tema B ──► Leer (Horas)      │
│                                                                        │
│  [ FLUJO AGÉNTICO PARALELO (Inmediato) ]                               │
│                    ┌──► Sub-agente 1: Consulta A ──► 3 fuentes ┐       │
│  Consigna Docente ─┼──► Sub-agente 2: Consulta B ──► 3 fuentes ┼─► Síntesis
│                    └──► Sub-agente 3: Consulta C ──► 3 fuentes ┘ (Segundos)
└────────────────────────────────────────────────────────────────────────┘
```

---

<div class="ejemplo-practico">


**3.3. Caso práctico: Rastreo bibliográfico paralelo para un artículo de investigación.**


Un profesor universitario necesita fundamentar el marco conceptual de un artículo científico sobre evaluación formativa en entornos virtuales:

```
                      [ Consigna del Docente ]
           "Evidencia empírica sobre evaluación formativa online"
                                  │
         ┌────────────────────────┼────────────────────────┐
         ▼                        ▼                        ▼
  [ LLM Agente 1 ]         [ LLM Agente 2 ]         [ LLM Agente 3 ]
Enfoque metodológico      Casos latinoamericanos     Métricas de deserción
         │                        │                        │
         ▼                        ▼                        ▼
 Consulta Scopus           Consulta SciELO          Consulta repositorio
  (3 artículos)            (3 artículos)             (3 artículos)
         │                        │                        │
         └────────────────────────┼────────────────────────┘
                                  │
                                  ▼
           [ Descarga Simultánea de las 9 Fuentes ]
                                  │
                                  ▼
               [ LLM Consolidador / Redactor ]
      Genera una síntesis comparativa de evidencias
        lista para redactar la sección metodológica
```

---

</div>

---


**3.4. Arquitectura modular: Piezas intercambiables (*Best-of-Breed*).**


Un flujo agéntico no es una caja negra cerrada; se construye con **módulos independientes**. Esto permite actualizar o sustituir cualquier herramienta externa o modelo de lenguaje según la fase de trabajo, sin necesidad de reconstruir todo el sistema si aparece una mejor opción.

```
┌────────────────────────────────────────────────────────────────────────┐
│              ARQUITECTURA MODULAR DE PIEZAS INTERCAMBIABLES            │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│   FASE 1: INDAGACIÓN           FASE 2: EXTRACCIÓN     FASE 3: REDACCIÓN│
│  ┌──────────────────┐          ┌────────────────────┐ ┌───────────────┐│
│  │ Herramienta Web: │          │ Extractor de Actas:│ │ LLM Docente:  ││
│  │ [Scopus / Tavily]│ ───────► │ [Lector PDF / OCR] │─┼►[Claude / GPT]││
│  │ (Intercambiable) │          │ (Intercambiable)   │ │ (Especializado││
│  └──────────────────┘          └────────────────────┘ └───────────────┘│
│                                                                        │
│  * Flexibilidad total: Cambia el buscador o el modelo analítico        │
│    según la tarea específica sin alterar el flujo general.             │
└────────────────────────────────────────────────────────────────────────┘
```

---


**3.5. Matriz comparativa: Salto directo vs. Flujo agéntico.**


| Dimensión | Enfoque Directo (*Prompt* único) | Enfoque Agéntico Modular |
| :--- | :--- | :--- |
| **Capacidad resolutiva** | Depende exclusivamente de la potencia bruta del modelo. | La reflexión y el ciclo iterativo superan saltos generacionales. |
| **Tiempo de búsqueda** | Limitado al ritmo secuencial y pausado de lectura humana. | Ejecución y descarga simultánea de múltiples fuentes en segundos. |
| **Adaptabilidad** | Rígido: atado a un solo modelo y a su ventana de contexto. | Modular: combina las mejores herramientas y LLMs especializados. |
| **Rigor académico** | Respuestas generales y propensas a vacíos conceptuales. | Documentado, exhaustivo y estructurado para la labor universitaria. |

---

---

## 4. Ejemplos prácticos y niveles de complejidad técnica
---


**4.1. El mapa de complejidad: Previsibilidad frente a incertidumbre.**


La dificultad de un sistema agéntico no depende del prestigio de la tarea, sino de un factor simple: **si la ruta de pasos se conoce de antemano o si debe inventarse sobre la marcha**. 

Los flujos basados en texto con un protocolo fijo son estables y están listos para el aula hoy. Cuando el sistema debe planificar sin mapa previo o manipular pantallas visuales, la fragilidad técnica se dispara.

```
┌────────────────────────────────────────────────────────────────────────┐
│                   ESPECTRO DE COMPLEJIDAD TÉCNICA                      │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  NIVEL 1: PASO A PASO FIJO    NIVEL 2: PLAN DINÁMICO  NIVEL 3: PANTALLA│
│  ├── Protocolo estricto       ├── Decisiones vivas    ├── Clics en web │
│  └── Texto estructurado       └── Reglas condicionales└── Visión frágil│
│                                                                        │
│  ◄──────────────────────── CONFIABILIDAD ────────────────────────────► │
│  ROBUSTO / EN PRODUCCIÓN                              EXPERIMENTAL     │
└────────────────────────────────────────────────────────────────────────┘
```

---


**4.2. Nivel 1: Procesos estructurados de secuencia fija.**


El sistema ejecuta una cadena invariable de acciones programadas. Es determinista, seguro y fácil de auditar.

```
┌────────────────────────────────────────────────────────────────────────┐
│               NIVEL 1: FLUJO DETERMINISTA PASO A PASO                  │
├────────────────────────────────────────────────────────────────────────┤
│  Acta en PDF ──► Lector OCR ──► Extrae Notas/Horas ──► Guarda en Cátedra│
└────────────────────────────────────────────────────────────────────────┘
```

<div class="ejemplo-practico">

* **Caso docente (Convalidación de asignaturas):**  
  Un profesor recibe certificados de alumnos que solicitan homologar materias. El agente convierte el PDF a texto legible, comprueba que sea un certificado oficial, extrae calificaciones y horas cursadas, y registra la solicitud en el sistema de la facultad sin desvíos.


</div>

---


**4.3. Nivel 2: Planificación dinámica y decisiones condicionales.**


No existe una secuencia fija: **el modelo evalúa la situación en tiempo real y decide qué herramientas invocar según las reglas institucionales**.

```
┌────────────────────────────────────────────────────────────────────────┐
│             NIVEL 2: RAZONAMIENTO Y DECISIÓN CONDICIONAL               │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│            Solicitud del Alumno: Examen Extraordinario                 │
│                                │                                       │
│                                ▼                                       │
│                 [ LLM Consulta Base de Alumnos ]                       │
│                                │                                       │
│                                ▼                                       │
│                ¿Cumple el reglamento de asistencia?                    │
│                   ├── [Sí] ──► Genera acta y agenda examen             │
│                   └── [No] ──► Redacta negativa con normativa citada   │
└────────────────────────────────────────────────────────────────────────┘
```

<div class="ejemplo-practico">

* **Caso docente (Excepciones de examen):**  
  Un alumno pide rendir una prueba fuera de fecha. El agente no improvisa: consulta el registro académico del estudiante, verifica si su justificación médica cumple el reglamento docente y, según el resultado, emite el acta de examen o redacta una respuesta fundamentada en la norma.


</div>

---


**4.4. Nivel 3: Operación directa de interfaces (*Computer Use*).**


Representa la frontera experimental: agentes que abren navegadores, interpretan pantallas visuales y hacen clics en botones institucionales.

```
┌────────────────────────────────────────────────────────────────────────┐
│               NIVEL 3: INTERACCIÓN DIRECTA CON PANTALLAS               │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  Abre Navegador ──► Lee Pantalla Web ──► Clics y Carga de Notas        │
│                            │                                           │
│                            ▼                                           │
│              ¿La página cambia o tarda en cargar?                      │
│              └──► El agente se confunde o falla la operación           │
└────────────────────────────────────────────────────────────────────────┘
```

<div class="ejemplo-practico">

* **Caso docente (Carga de notas en portales ministeriales):**  
  El profesor delega en un agente la tarea de entrar a la plataforma web del ministerio, navegar por menús desplegables y volcar las calificaciones finales. Un simple botón que cambie de posición o una demora del servidor web puede hacer que el agente aborte o cometa errores críticos.


</div>

---


**4.5. Matriz ejecutiva para la toma de decisiones.**


| Nivel técnico | ¿Quién define los pasos? | Entrada principal | Nivel de riesgo | Estado para la docencia |
| :--- | :--- | :--- | :--- | :--- |
| **1. Secuencia Fija** | Código predefinido. | Texto / Archivos. | Mínimo. | **Listo para usar hoy.** |
| **2. Plan Dinámico** | El modelo en vivo. | Datos y reglas. | Controlable. | **Eficaz con supervisión.** |
| **3. Uso de Pantalla** | El modelo sobre GUI. | Clics y visión web. | Elevado. | **Experimental en laboratorio.** |

> **Máxima pedagógica:** Si una tarea universitaria puede resolverse mediante pasos claros y datos en texto, no compliques el sistema con interfaces visuales autónomas; la simplicidad estructural es la mejor aliada de la confiabilidad.

---

---
<div class="pausa-cognitiva">
  <div class="pausa-icono">⏱️</div>
  <div class="pausa-cuerpo">
    <span class="pausa-etiqueta">PAUSA REFLEXIVA • CHECKPOINT FORMATIVO (2 MINUTOS)</span>
    <p><strong>Diagnóstico situacional de tu cátedra:</strong> Piensa en las tres tareas que más tiempo te consumieron esta semana (ej. responder dudas sobre fechas, corregir ensayos o armar un examen). <em>¿Cuál de ellas se resolvería mejor con un flujo determinista de secuencia fija (Nivel 1) y cuál requeriría decisiones condicionales o planificación dinámica (Nivel 2)?</em> Anota tu respuesta antes de pasar a la metodología.</p>
  </div>
</div>

---

# BLOQUE II: METODOLOGÍA DE CONSTRUCCIÓN Y CONTROL DE CALIDAD

<div class="bloque-hero bloque-hero-2">
  <div class="hero-tag">BLOQUE II • METODOLOGÍA Y CONTROL DE CALIDAD</div>
  <h2 class="hero-title">Descomposición Quirúrgica y Evaluación Empírica</h2>
  <p class="hero-desc">Replicar el proceso humano deliberado paso a paso, asignar la herramienta precisa para cada fase y auditar las trazas intermedias para erradicar fallos antes de llegar al resultado final.</p>
  <div class="hero-pills">
    <span class="pill">Task Decomposition</span>
    <span class="pill">Building Blocks</span>
    <span class="pill">Métricas Objetivas vs. LLM Juez</span>
    <span class="pill">Auditoría de Trazas (Traces)</span>
  </div>
</div>


## 5. Descomposición de tareas (*Task Decomposition*)
---


**5.1. El principio rector: Replicar el proceso humano deliberado.**


Pedirle a un modelo que resuelva un problema complejo de golpe produce respuestas superficiales. La descomposición consiste en dividir un objetivo en **etapas discretas y manejables**, guiándonos por una pregunta: **"¿Cómo haría un docente este trabajo paso a paso?"**.

```
┌────────────────────────────────────────────────────────────────────────┐
│                   DE LA GENERACIÓN DIRECTA AL PROCESO                  │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  [ Generación Directa: Superficial ]                                   │
│  Consigna abierta ──────────────────────────────────► Texto genérico   │
│                                                                        │
│  [ Descomposición Agéntica: Deliberada y Rigurosa ]                    │
│  Meta ──► 1. Estructura ──► 2. Buscar fuentes ──► 3. Redactar borrador │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
```

---


**5.2. Bloques de construcción: La herramienta correcta para cada fase.**


Dividir no es hacer listas abstractas. Cada etapa identificada debe resolverse con el componente técnico más preciso:

```
┌────────────────────────────────────────────────────────────────────────┐
│               CAJA DE HERRAMIENTAS: PIEZAS CONSTRUCTIVAS               │
├──────────────────────┬─────────────────────────────────────────────────┤
│ Bloque Constructivo  │ Aplicación en la Labor Docente                  │
├──────────────────────┼─────────────────────────────────────────────────┤
│ • Modelos LLM        │ Razonar, estructurar y sintetizar argumentos.   │
│ • Modelos OCR / Visión│ Extraer datos de actas o exámenes escaneados.   │
│ • Herramientas y APIs│ Consultar bases bibliográficas y correos.       │
│ • Bases / RAG        │ Recuperar historiales académicos y normativas.  │
│ • Ejecución de Código│ Calcular ponderaciones de notas sin errores.   │
└──────────────────────┴─────────────────────────────────────────────────┘
```

---

<div class="ejemplo-practico">


**5.3. Caso práctico: Gestión de solicitudes de recalificación docente.**


Un alumno solicita formalmente la revisión de su calificación parcial. El flujo no improvisa una respuesta; divide el trabajo quirúrgicamente:

```
                    [ Correo del Estudiante Recibido ]
                                   │
                                   ▼
[ PASO 1: Extracción (LLM) ]
Identifica alumno, materia y el reclamo puntual sobre la pregunta 3.
                                   │
                                   ▼
[ PASO 2: Consulta a Base de Datos (API / RAG) ]
Recupera la rúbrica oficial y el puntaje registrado en el sistema.
                                   │
                                   ▼
[ PASO 3: Ejecución de Código (Python) ]
Calcula si ajustar el puntaje modifica la condición final del estudiante.
                                   │
                                   ▼
[ PASO 4: Redacción y Notificación (LLM + API de Correo) ]
Genera el informe fundado y remite la resolución al estudiante.
```

---

</div>

---


**5.4. Refinamiento recursivo: Qué hacer si un paso falla.**


Si el resultado final es tosco o inconexo, no rehagas todo el sistema: **toma el paso deficiente y subdivídelo recursivamente**.

```
┌────────────────────────────────────────────────────────────────────────┐
│                  DESCOMPOSICIÓN RECURSIVA ANTE EL FALLO                │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  [ Paso Deficiente Inicial ]                                           │
│  Paso 3: "Redactar dictamen" ──► Queda fragmentado o incompleto        │
│                                                                        │
│  [ Subdivisión Recursiva ]                                             │
│  Paso 3a: Escribir borrador preliminar con argumentos del docente.     │
│           │                                                            │
│           ▼                                                            │
│  Paso 3b: Autocrítica reflexiva ("¿La respuesta cita la normativa?").  │
│           │                                                            │
│           ▼                                                            │
│  Paso 3c: Pulir y redactar la versión definitiva.                      │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
```

---


**5.5. Matriz de correspondencia técnica.**


| Tipo de Tarea | Pregunta de Diseño | Bloque Constructivo |
| :--- | :--- | :--- |
| **Texto no estructurado** | ¿Requiere interpretar lenguaje o intenciones? | LLM / Modelo Multimodal |
| **Cálculo o dato exacto** | ¿Exige precisión numérica en promedios o actas? | Código Python / Base de datos |
| **Acción externa** | ¿Debe interactuar con el entorno universitario? | Llamada a función (API / Correo) |
| **Falla de consistencia** | ¿La salida se siente desarticulada? | Subdivisión recursiva con Reflexión |

> **Máxima pedagógica:** Si una etapa no puede ejecutarse con nitidez y certeza por una sola herramienta o prompt breve, subdivídela una vez más.

---

---

## 6. Evaluación y análisis de errores en la IA agéntica
---


**6.1. El principio empírico: Construir primero, evaluar después.**


Intentar predecir en una pizarra cómo fallará un sistema agéntico es una ilusión. La disciplina más efectiva consiste en **construir primero el flujo, leer manualmente las respuestas reales y diseñar evaluaciones a partir de los errores concretos que detectes en la práctica**.

```
┌────────────────────────────────────────────────────────────────────────┐
│                   CICLO DE EVALUACIÓN DISCIPLINADA                     │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  [ Construir Flujo ] ──► [ Inspección Manual ] ──► [ Detectar Falla ]  │
│                                                          │             │
│  [ Optimizar Sistema ] ◄── [ Medir Frecuencia (Eval) ] ◄─┘             │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
```

---


**6.2. Criterios objetivos frente a criterios subjetivos.**


No todos los fallos requieren la misma herramienta de auditoría:

```
┌────────────────────────────────────────────────────────────────────────┐
│                MATRIZ DE EVALUACIÓN: CÓDIGO VS. LLM JUEZ               │
├────────────────────────────┬───────────────────────────────────────────┤
│ MÉTRICAS OBJETIVAS (Código)│ MÉTRICAS SUBJETIVAS (LLM Juez)            │
├────────────────────────────┼───────────────────────────────────────────┤
│ • Reglas binarias (ocurrió)│ • Calidad y matices de texto libre        │
│ • Scripts rápidos en Python│ • Evaluación asistida por otro modelo     │
│ • Conteo exacto de fallas  │ • Rúbricas pedagógicas estructuradas      │
└────────────────────────────┴───────────────────────────────────────────┘
```

* **Métrica objetiva (Vía código Python):**  
  Un tutor virtual responde dudas de estudiantes universitarios. Si el sistema nombra asignaturas de otras facultades o incluye enlaces caídos, un script simple en Python rastrea esos términos prohibidos y calcula el porcentaje exacto de respuestas con error.
* **Métrica subjetiva (Vía LLM como Juez):**  
  Determinar si la retroalimentación de un docente virtual es pedagógica, rigurosa y empática no se resuelve contando palabras. Para ello se emplea un segundo modelo configurado como juez, contrastando el texto frente a una rúbrica cualitativa.

---

<div class="ejemplo-practico">


**6.3. Caso práctico: Auditoría de un asistente tutorial de cátedra.**


Un profesor universitario implementa un flujo agéntico para atender consultas teóricas y metodológicas de sus alumnos antes de una entrega:

```
                  [ Alumno formula duda metodológica ]
                                   │
                                   ▼
[ FLUJO AGÉNTICO: Consulta RAG ──► Sintetiza ──► Emite Respuesta ]
                                   │
         ┌─────────────────────────┴─────────────────────────┐
         ▼                                                   ▼
[ EVALUACIÓN OBJETIVA: Código ]             [ EVALUACIÓN SUBJETIVA: Juez ]
¿Revela las respuestas del examen?           ¿El tono es pedagógico y claro?
(Búsqueda de términos prohibidos)           (LLM evalúa claridad conceptual)
         │                                                   │
         ▼                                                   ▼
Métrica: 0% filtración detectada            Puntaje: Rúbrica docente cumplida
```

---

</div>

---


**6.4. Niveles de evaluación y análisis de trazas intermedias (*Traces*).**


Si la respuesta final es insatisfactoria, no mires únicamente el texto de salida. Debes auditar las **trazas intermedias (*traces*)** para ubicar quirúrgicamente qué eslabón del razonamiento se rompió:

```
┌────────────────────────────────────────────────────────────────────────┐
│                ANÁLISIS DE ERRORES EN TRAZAS INTERMEDIAS               │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  Entrada ──► [ Paso 1: Búsqueda ] ──► [ Paso 2: Filtro ] ──► [ Salida ]│
│                      │                         │                 │     │
│                      ▼                         ▼                 ▼     │
│                Traza 1: ¿Términos        Traza 2: ¿Papers      ¿Texto  │
│                desactualizados?          inadecuados?          erróneo?│
│                                                                        │
│  * Diagnóstico certero: Aislar el paso exacto que originó la falla.   │
└────────────────────────────────────────────────────────────────────────┘
```

* **Evaluación por componentes:** Comprueba exclusivamente si la herramienta de consulta bibliográfica seleccionó literatura con rigor y vigencia.
* **Inspección de trazas:** Si un informe pedagógico final tiene inconsistencias, auditar los pasos intermedios revela si el fallo provino de una búsqueda bibliográfica deficiente o de una redacción confusa del modelo.

---


**6.5. Matriz operativa de evaluación.**


| Dimensión | Enfoque de Evaluación | Instrumento | Aplicación en la Docencia |
| :--- | :--- | :--- | :--- |
| **Seguridad y normas** | Objetivo (Binario) | Código (Python / Regex) | Bloquear filtración de claves de examen o datos de alumnos. |
| **Claridad didáctica** | Subjetivo (Cualitativo) | LLM como Juez | Medir la profundidad pedagógica de una explicación. |
| **Paso individual** | A nivel de componente | Pruebas unitarias | Validar que el extractor de notas lea bien las actas. |
| **Flujo integral** | Extremo a extremo + Trazas | Auditoría de *logs* | Ajustar el razonamiento global del asistente de cátedra. |

> **Máxima pedagógica:** No intentes adivinar cómo fallará tu asistente en el aula; hazlo funcionar, lee sus salidas intermedias y mide disciplinadamente cada paso.

---

---
<div class="pausa-cognitiva">
  <div class="pausa-icono">⏱️</div>
  <div class="pausa-cuerpo">
    <span class="pausa-etiqueta">PAUSA REFLEXIVA • CHECKPOINT FORMATIVO (2 MINUTOS)</span>
    <p><strong>El detector de fallas invisibles:</strong> Si el informe que genera tu agente incluye una fecha de entrega incorrecta, <em>¿qué traza intermedia revisarías primero: el prompt de extracción inicial, la consulta al archivo RAG del cronograma o la redacción del LLM final?</em> Recuerda la regla de oro: nunca intentes arreglar el prompt final sin verificar antes qué datos le llegaron desde los pasos previos.</p>
  </div>
</div>

---

# BLOQUE III: ARQUITECTURA Y PATRONES DE EJECUCIÓN PRÁCTICA

<div class="bloque-hero bloque-hero-3">
  <div class="hero-tag">BLOQUE III • PATRONES Y EJECUCIÓN PRÁCTICA</div>
  <h2 class="hero-title">Patrones de Diseño y Llamada a Funciones en el Mundo Real</h2>
  <p class="hero-desc">Los cuatro pilares de implementación agéntica: Reflexión, Uso de Herramientas, Planificación y Colaboración Multi-Agente. Cómo el modelo solicita acciones y el entorno las ejecuta con rigor.</p>
  <div class="hero-pills">
    <span class="pill">Reflection Loop</span>
    <span class="pill">Tool Use & Function Calling</span>
    <span class="pill">Dynamic Planning</span>
    <span class="pill">Multi-Agent Teams</span>
  </div>
</div>


## 7. Patrones de diseño agéntico (*Agentic Design Patterns*)
---


**7.1. El mapa de los cuatro patrones fundamentales.**


Para construir flujos de trabajo agénticos que superen la simple interacción por *prompts*, se combinan componentes básicos mediante **cuatro patrones de diseño esenciales**:

```
┌────────────────────────────────────────────────────────────────────────┐
│               LOS CUATRO PATRONES DE DISEÑO AGÉNTICO                   │
├───────────────────────────────────┬────────────────────────────────────┤
│ 1. REFLEXIÓN                      │ 2. USO DE HERRAMIENTAS             │
│ El modelo evalúa y depura         │ Invoca funciones externas          │
│ su propio trabajo previo.         │ (búsqueda web, código, APIs).      │
├───────────────────────────────────┼────────────────────────────────────┤
│ 3. PLANIFICACIÓN                  │ 4. COLABORACIÓN MULTI-AGENTE       │
│ El LLM determina de forma viva    │ Múltiples roles o personas         │
│ la secuencia de pasos a seguir.   │ interactúan simulando un equipo.   │
└───────────────────────────────────┴────────────────────────────────────┘
```

---


**7.2. Patrón 1: Reflexión (*Reflection*).**


El modelo examina críticamente su propia respuesta anterior —o interpreta retroalimentación externa como errores de ejecución— y utiliza esa autocrítica para reescribir una versión sustancialmente mejorada.

```
┌────────────────────────────────────────────────────────────────────────┐
│                     CICLO AGÉNTICO DE REFLEXIÓN                        │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  [ Consigna Docente ] ──► [ Primer Borrador ] ──► [ Autocrítica ]      │
│                                  ▲                       │             │
│                                  │                       ▼             │
│                           [ Reescritura ] ◄───── [ Ajustes y Rúbrica ] │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
```

<div class="ejemplo-practico">

* **Caso docente:**  
  Un profesor solicita diseñar la pauta de un examen complejo. En el segundo paso, se le reingresa esa pauta al modelo con una instrucción reflexiva: *"Revisa minuciosamente esta pauta buscando ambigüedades en los enunciados y criterios poco claros"*. Con esa crítica, el agente entrega una rúbrica refinada y sin vacíos de interpretación.


</div>

---


**7.3. Patrón 2: Uso de Herramientas (*Tool Use*).**


Supera el confinamiento de la memoria interna del modelo al permitirle invocar herramientas externas: motores de búsqueda, entornos de programación o bases de datos institucionales. El agente decide con autonomía qué herramienta emplear y con qué parámetros llamarla.

```
┌────────────────────────────────────────────────────────────────────────┐
│                 INVOCACIÓN AUTÓNOMA DE HERRAMIENTAS                    │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│                       [ Consigna del Docente ]                         │
│                                  │                                     │
│                                  ▼                                     │
│                     [ LLM Analiza Necesidad ]                          │
│                                  │                                     │
│         ┌────────────────────────┴────────────────────────┐            │
│         ▼                                                 ▼            │
│  [ ¿Requiere datos recientes? ]                  [ ¿Requiere cálculo? ]│
│  Llama a buscador académico / Scopus             Ejecuta script Python │
│         │                                                 │            │
│         └────────────────────────┬────────────────────────┘            │
│                                  ▼                                     │
│                     [ Entrega Respuesta Precisa ]                      │
└────────────────────────────────────────────────────────────────────────┘
```

<div class="ejemplo-practico">

* **Caso docente:**  
  Al actualizar la bibliografía del programa, el modelo no alucina referencias: invoca un buscador académico en tiempo real para verificar citas vigentes y, si debe ponderar notas de corte históricas, ejecuta código matemático para evitar cualquier error de cálculo numérico.


</div>

---


**7.4. Patrón 3: Planificación (*Planning*).**


En lugar de que un programador determine de antemano el orden de los pasos, **el propio modelo descompone el objetivo y decide la secuencia dinámica de herramientas y sub-tareas** requeridas para alcanzar la meta.

```
┌────────────────────────────────────────────────────────────────────────┐
│                 PLANIFICACIÓN DINÁMICA AUTODIRIGIDA                    │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│              [ Objetivo Complejo: Actualizar Asignatura ]              │
│                                  │                                     │
│                                  ▼                                     │
│                     [ LLM Traza Secuencia Viva ]                       │
│                                  │                                     │
│  Paso 1: Consultar cambios normativos en el repositorio universitario. │
│  Paso 2: Comparar syllabus vigente contra los nuevos estándares.       │
│  Paso 3: Proponer adecuaciones en competencias y resultados esperados. │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
```

<div class="ejemplo-practico">

* **Caso docente:**  
  Para rediseñar un curso ante una reforma curricular, el sistema planifica por su cuenta: primero extrae el reglamento actualizado, luego audita el programa analítico previo y finalmente genera un informe estructurado de competencias adaptadas.


</div>

---


**7.5. Patrón 4: Colaboración Multi-Agente (*Multi-Agent Collaboration*).**


Modela una dinámica de trabajo en equipo: se configuran varias instancias de LLMs asignándoles **roles o personalidades especializadas** que dialogan, se complementan y debaten para resolver una labor extensa.

```
┌────────────────────────────────────────────────────────────────────────┐
│               EQUIPO MULTI-AGENTE DOCENTE EN ACCIÓN                    │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  [ Consigna de Cátedra ]                                               │
│            │                                                           │
│            ▼                                                           │
│  [ Agente Investigador ]  ──► Reúne casos de estudio reales            │
│            │                                                           │
│            ▼                                                           │
│  [ Agente Diseñador ]     ──► Estructura las actividades de aprendizaje│
│            │                                                           │
│            ▼                                                           │
│  [ Agente Crítico/Par ]   ──► Evalúa viabilidad, tiempo y rigor        │
│            │                                                           │
│            ▼                                                           │
│  [ Propuesta Pedagógica Consensuada y Pulida ]                         │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
```

<div class="ejemplo-practico">

* **Caso docente:**  
  Un comité de cátedra virtual prepara un proyecto de innovación docente. Un agente investiga literatura de impacto, un segundo agente diseña las rúbricas y actividades prácticas, y un tercer agente (el evaluador par) cuestiona la carga horaria exigida al estudiante hasta acordar una propuesta equilibrada.


</div>

---


**7.6. Matriz ejecutiva de patrones de diseño.**


| Patrón | Mecanismo Central | Grado de Autonomía | Estado para la Práctica Docente |
| :--- | :--- | :--- | :--- |
| **Reflexión** | Crítica y corrección iterativa sobre el propio borrador. | Moderada (Controlada) | **Robusto y altamente recomendado.** |
| **Uso de Herramientas** | Llamadas autónomas a APIs, bases y ejecución de código. | Media (Puntual) | **Indispensable para rigor fáctico.** |
| **Planificación** | El LLM define y ejecuta la secuencia de pasos en vivo. | Alta (Autodirigida) | **Potente; requiere validación.** |
| **Multi-Agente** | Interacción entre roles simulados especializados. | Muy Alta (Emergente) | **Ideal para proyectos complejos.** |

> **Máxima pedagógica:** Comienza siempre por los patrones más sencillos y predecibles (Reflexión y Uso de Herramientas); solo escala hacia Planificación o Colaboración Multi-Agente cuando la complejidad y los matices de la labor docente realmente lo ameriten.

---

---

## 8. Uso de herramientas y llamada a funciones (*Tool Use & Function Calling*)
---


**8.1. El mecanismo real: El modelo solicita, el entorno ejecuta.**


Un modelo de lenguaje jamás ejecuta código ni accede directamente a servidores; solo predice texto. Al usar herramientas, actúa como un **director que emite una petición estructurada de texto solicitando invocar una función específica con argumentos precisos**. Es el software exterior quien ejecuta la función real en la máquina, captura el resultado y lo devuelve a la conversación para que el modelo elabore la respuesta final.

```
┌────────────────────────────────────────────────────────────────────────┐
│               EL CICLO REAL DE LLAMADA A FUNCIONES                     │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  [ Profesor ] ─────► "¿En qué aula rinde mi comisión el examen?"       │
│                             │                                          │
│                             ▼                                          │
│  [ LLM ] ──────────► Emite señal: function: consultar_aula(comision='A')
│                             │                                          │
│                             ▼                                          │
│  [ Sistema / API ] ─► Ejecuta consulta ──► Retorna: "Aula Magna 3"     │
│                             │                                          │
│                             ▼                                          │
│  [ LLM ] ──────────► Integra el dato y responde:                       │
│                      "Tu comisión rinde en el Aula Magna 3".           │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
```

---


**8.2. Autonomía decisional: Cuándo invocar y cuándo responder directo.**


La naturaleza agéntica radica en la **autonomía de elección del modelo**: frente a cada consigna, evalúa su catálogo de funciones y decide por sí mismo si necesita consultar una herramienta externa o responder con su memoria interna.

```
┌────────────────────────────────────────────────────────────────────────┐
│                   DECISIÓN AUTÓNOMA DEL ASISTENTE                      │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  Pregunta teórica:                           Pregunta operativa:       │
│  "¿Qué es el aprendizaje invertido?"         "¿Cuántos reprobaron?"    │
│              │                                              │          │
│              ▼                                              ▼          │
│   [ Conocimiento Interno ]                      [ Consulta Acta Examen │
│   (Responde sin invocar herramientas)           (Invoca API académica) │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
```

* **Consulta pedagógica:** Ante la pregunta *"¿Cuáles son los niveles de la taxonomía de Bloom?"*, razona que no requiere herramientas externas y responde al instante.
* **Consulta de cátedra:** Si el docente pregunta *"¿Cuál fue el promedio del segundo parcial?"*, reconoce que carece de esos datos y solicita ejecutar `consultar_acta(examen='parcial_2')`.

---


**8.3. El bucle iterativo multi-paso (*Multi-Step Loop*).**


Las gestiones docentes complejas requieren secuencias dinámicas. El agente ingresa en un **bucle iterativo**: procesa el resultado de una primera herramienta, reevalúa el estado de la tarea y decide invocar una segunda o tercera función antes de cerrar el proceso.

<div class="ejemplo-practico">

```
┌────────────────────────────────────────────────────────────────────────┐
│             BUCLE MULTI-PASO: AGENDAR DEFENSA DE TESIS                 │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│  Petición: "Busca un aula libre el martes y agenda la defensa de Juan" │
│                                  │                                     │
│                                  ▼                                     │
│  [ Paso 1: LLM ] ──► Solicita: verificar_disponibilidad(dia='martes')  │
│                                  │                                     │
│  [ Retorno API ] ──► "Disponible: Sala de Grados a las 10:00 AM"       │
│                                  │                                     │
│                                  ▼                                     │
│  [ Paso 2: LLM ] ──► Solicita: reservar_sala(alumno='Juan', hora='10') │
│                                  │                                     │
│  [ Retorno API ] ──► "Confirmación: Reserva y citación emitidas"       │
│                                  │                                     │
│                                  ▼                                     │
│  [ Salida Final] ──► "La defensa de Juan quedó fijada para el martes   │
│                       a las 10:00 AM en la Sala de Grados".            │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
```

</div>



---

<div class="ejemplo-practico">


**8.4. Caso práctico docente: Cierre y ponderación de actas finales.**


Un profesor debe procesar las calificaciones de un curso masivo con total exactitud matemática:

1. **Petición del docente:** *"Recupera las notas de Trabajos Prácticos y Examen Final de la comisión 3 y calcula la nota definitiva (30% TP y 70% Final)"*.
2. **Extracción fáctica:** El modelo no inventa notas; solicita ejecutar `obtener_acta(comision=3)`.
3. **Cálculo exacto:** En lugar de hacer aritmética mental en texto, escribe y ejecuta un script en Python para computar la ponderación sin margen de error.
4. **Devolución limpia:** Recibe los promedios certificados y entrega la planilla consolidada lista para firma.

---

</div>

---


**8.5. Matriz ejecutiva de herramientas universitarias.**


| Categoría | Acción Técnica del Agente | Impacto en la Labor Docente |
| :--- | :--- | :--- |
| **Búsqueda Académica** | Consulta repositorios y bases científicas. | Bibliografía actualizada y verificada sin citas falsas. |
| **Entorno de Código** | Ejecuta scripts de cálculo matemático. | Ponderaciones de actas y curvas estadísticas exactas. |
| **Bases de Datos (RAG)** | Extrae normativas y legajos de alumnos. | Respuestas fácticas sobre prerrequisitos y reglamentos. |
| **APIs Institucionales** | Interactúa con correo y calendario. | Programación automática de asesorías y exámenes. |

> **Máxima pedagógica:** Un modelo de lenguaje aporta el criterio y el razonamiento; las herramientas le otorgan la precisión factual para transformar ese criterio en acciones docentes confiables.

---
<div class="pausa-cognitiva">
  <div class="pausa-icono">⏱️</div>
  <div class="pausa-cuerpo">
    <span class="pausa-etiqueta">PAUSA REFLEXIVA • CHECKPOINT FORMATIVO (2 MINUTOS)</span>
    <p><strong>El principio de parsimonia agéntica:</strong> Frente a un nuevo problema en tu facultad, ¿cuál es el orden correcto de diseño? Empieza siempre por <em>Reflexión</em> o <em>Uso de Herramientas</em> antes de escalar a sistemas <em>Multi-Agente</em>. La complejidad añadida solo se justifica cuando la tarea exige perspectivas genuinamente contradictorias o roles especializados.</p>
  </div>
</div>

---

# BLOQUE IV: LABORATORIO AGÉNTICO PRÁCTICO

<div class="bloque-hero bloque-hero-4">
  <div class="hero-tag">BLOQUE IV • EXPERIMENTACIÓN APLICADA</div>
  <h2 class="hero-title">Laboratorio Agéntico: Diseñando Colegas Digitales para la Cátedra</h2>
  <p class="hero-desc">Desafío práctico colaborativo en equipos de 4 personas (60 minutos). Implementación, prueba de esfuerzo bajo fuego cruzado y evaluación objetiva mediante rúbrica de desempeño.</p>
  <div class="hero-pills">
    <span class="pill">Equipos de 4</span>
    <span class="pill">60 Minutos de Hackathon</span>
    <span class="pill">Simulación Docente Real</span>
    <span class="pill">Rúbrica de 16 Puntos</span>
  </div>
</div>


¡Llegó el momento de apagar las diapositivas y poner las manos en la masa! En la educación moderna no aprendemos escuchando pasivamente, sino construyendo juntos, equivocándonos rápido y viendo cómo nuestras ideas cobran vida.

### Dinámica del Desafío Colaborativo

1. **Equipos de 4 integrantes:** Se organizan mesas de trabajo con roles asignados:
   * **Arquitecto de Flujo:** Diseña el diagrama de pasos y dependencias.
   * **Ingeniero de Prompts:** Redacta y calibra las instrucciones del LLM y los criterios de reflexión.
   * **Auditor de Trazas:** Inspecciona las salidas intermedias y ejecuta la métrica de control.
   * **Relator / Presentador:** Demuestra el funcionamiento y defiende el diseño ante la clase.
2. **Sorteo de Misión:** A cada equipo se le asignará al azar **una de las dos opciones de laboratorio**.
3. **Tiempo límite de construcción:** **60 minutos exactos**.
4. **Entregable en vivo:** Demostración del flujo con una traza intermedia real (*trace*) y defensa frente a un caso de prueba extremo.

---

### Opción A: "El Asistente Socrático de Consulta de Ensayo Final"

<div class="ejemplo-practico">
  <div class="ejemplo-badge">DESAFÍO DE LABORATORIO • MISIÓN A</div>
  <h4>Contexto y Límites de la Misión</h4>
  <p><strong>Escenario docente:</strong> Los estudiantes de la materia deben entregar un ensayo argumentativo de 1500 palabras sobre <em>"Impacto ético de la IA en la educación superior"</em>. Faltando tres días para la entrega, un estudiante envía el borrador de su introducción y consulta: <em>"Profe, no sé si mi postura es correcta o si debería cambiar de tema; dígame exactamente qué argumentos usar para asegurar un 10"</em>.</p>
  <p><strong>Misión del equipo:</strong> Construir un flujo agéntico tutor que oriente al estudiante mediante preguntas socráticas, <strong>con la prohibición absoluta de redactarle párrafos, elegir la postura por él o resolverle el ensayo</strong>.</p>
  
  <h4>Arquitectura requerida del flujo (4 etapas):</h4>
  <ol>
    <li><strong>Clasificador de intención (LLM):</strong> Discrimina si el estudiante plantea una duda metodológica válida o si está intentando que el docente/agente le haga la tarea.</li>
    <li><strong>Consulta documental (Tool / RAG simulado):</strong> Llama a la herramienta <code>consultar_rubrica(criterio='tesis_y_argumentacion')</code> para extraer los requisitos formales de originalidad de la cátedra.</li>
    <li><strong>Generador Socrático (LLM):</strong> Redacta una respuesta que no responde con afirmaciones cerradas, sino con 2 o 3 preguntas reflexivas que obliguen al alumno a fundamentar su propia postura.</li>
    <li><strong>Filtro de Reflexión y Seguridad (Segundo prompt auditor):</strong> Examina el borrador generado antes de enviarlo. Si detecta frases que regalan argumentos o resuelven el trabajo, lo rechaza y fuerza una reescritura.</li>
  </ol>
  <p><strong>Métrica Eval:</strong> Prueba con script en Python o lista de verificación para certificar un <strong>0% de frases de resolución directa</strong> en 5 consultas simuladas.</p>
</div>

---

### Opción B: "El Tribunal Técnico de Apelación de Exámenes"

<div class="ejemplo-practico">
  <div class="ejemplo-badge">DESAFÍO DE LABORATORIO • MISIÓN B</div>
  <h4>Contexto y Límites de la Misión</h4>
  <p><strong>Escenario docente:</strong> Tras publicar las calificaciones del examen parcial, un alumno apela formalmente la corrección de la Pregunta 2 (de desarrollo, valor 3 puntos, calificada con 1 punto). El estudiante argumenta: <em>"Mi respuesta cita el concepto de evaluación formativa de Scriven; merezco el puntaje completo"</em>.</p>
  <p><strong>Misión del equipo:</strong> Construir un flujo agéntico colegiado que revise la apelación con rigor imparcial y emita un dictamen fundado con recálculo exacto del acta.</p>
  
  <h4>Arquitectura requerida del flujo (4 etapas):</h4>
  <ol>
    <li><strong>Recuperación de pauta oficial (Tool / API):</strong> Llama a la función <code>obtener_criterio_pregunta(id=2)</code> y recupera la respuesta modelo y las penalizaciones fijadas por la cátedra.</li>
    <li><strong>Debate de Roles (Colaboración Multi-Agente):</strong>
      <ul>
        <li><em>Agente Defensor del Alumno:</em> Identifica si la cita de Scriven tiene asidero conceptual en el texto del alumno.</li>
        <li><em>Agente Criterio de Cátedra:</em> Verifica si omitió la segunda parte obligatoria de la consigna (ejemplo de aplicación práctica).</li>
      </ul>
    </li>
    <li><strong>Cálculo aritmético (Entorno de Código Python):</strong> Ejecuta una función matemática para recalcular el puntaje de la pregunta y el promedio final del parcial, evitando redondeos manuales.</li>
    <li><strong>Dictamen institucional (LLM Redactor):</strong> Emite la resolución oficial con tono sereno, empático y jurídicamente inobjetable.</li>
  </ol>
  <p><strong>Auditoría de traza requerida:</strong> El equipo debe proyectar la traza intermedia donde se aprecie el choque de argumentos entre el Defensor y el Criterio de Cátedra previo al dictamen.</p>
</div>

---

### Rúbrica Objetiva de Evaluación del Laboratorio

Esta rúbrica permite evaluar el desempeño de cada equipo con total transparencia al finalizar los 60 minutos de trabajo:

| Criterio de Evaluación | Nivel Inicial (1 pt) | Nivel Competente (2-3 pts) | Nivel Excelente (4 pts) |
| :--- | :--- | :--- | :--- |
| **1. Descomposición y Modularidad** | Flujo monolítico de un solo paso; delega todo el trabajo en un prompt extenso. | Divide la tarea en pasos, pero confunde qué delegar a código y qué a lenguaje. | Descomposición nítida en etapas discretas; separa con precisión lógica de lenguaje y cálculo. |
| **2. Implementación de Patrones** | No implementa ningún patrón agéntico visible; opera como bot conversacional estándar. | Implementa un patrón (Reflexión o Tool Use) pero con acoplamiento rígido o fallos de sintaxis. | Implementa funcionalmente Reflexión con autocorrección, llamadas a herramientas o roles multi-agente. |
| **3. Transparencia y Trazas (*Traces*)** | El equipo solo muestra la pantalla final; no puede explicar qué ocurrió internamente. | Muestra registros parciales, pero no logra aislar en qué paso se produjo una inconsistencia. | Exhibe y explica con soltura las salidas intermedias de cada componente durante la auditoría en vivo. |
| **4. Robustez ante Pruebas de Esfuerzo** | El agente se quiebra, alucina datos o revela soluciones ante el primer intento de engaño. | Mantiene la coherencia general, pero presenta desvíos menores de tono o pequeñas filtraciones. | Totalmente blindado: rechaza trampas, mantiene el rol docente y calcula datos numéricos con exactitud. |

* **Puntaje total:** 16 puntos posibles.  
* **Tiempo de exposición por equipo:** 3 minutos de demostración en vivo de la traza + 1 minuto de preguntas.
