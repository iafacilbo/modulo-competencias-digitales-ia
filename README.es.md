🇺🇸 [English](README.md) | 🇪🇸 Español

# Módulo de posgrado: Competencias digitales docentes + IA en educación superior

> *EN: Complete teaching materials for a 21-hour master's module (UCB, Bolivia) on digital teaching competencies and AI in higher education: six interactive HTML sessions, example Python AI agents, figures and the authoring system used to build them.*

**Material completo del módulo ESD 527 de la Maestría en Educación Superior de la Universidad Católica Boliviana (UCB), sede Santa Cruz, dictado del 6 al 21 de noviembre de 2026.**

![HTML / CSS](https://img.shields.io/badge/HTML%20%2F%20CSS-E34F26?style=flat-square&logo=html5&logoColor=white) ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Gemini API](https://img.shields.io/badge/Gemini%20API-8E75B2?style=flat-square&logo=googlegemini&logoColor=white) ![Claude Code](https://img.shields.io/badge/Claude%20Code-D97757?style=flat-square&logo=anthropic&logoColor=white) ![DigCompEdu](https://img.shields.io/badge/DigCompEdu-1F4E79?style=flat-square) ![Moodle](https://img.shields.io/badge/Moodle-F98012?style=flat-square&logo=moodle&logoColor=white) ![Licencia MIT](https://img.shields.io/badge/Licencia%20MIT-yellow?style=flat-square)

---

## Problema

Los programas de formación docente suelen enseñar herramientas de IA de moda, que caducan en meses. Los participantes (profesionales que se preparan para la docencia universitaria) necesitan **criterio**: decidir qué tareas se delegan a la máquina y qué funciones se protegen como humanas, y poder defender esa postura con evidencia.

## Solución

Un módulo de **21 horas en 6 sesiones** con una tesis central:

> La competencia digital docente se define por el criterio para decidir qué se delega a la máquina y qué se protege como función humana, no por el dominio de las herramientas.

Arco del módulo: **usar → entender → decidir → liderar**, con criterios éticos, didácticos y tecnológicos (marcos DigCompEdu, UNESCO ICT-CFT e ISTE).

| Sesión | Título |
|---|---|
| 1 | La IA responde. Usted decide. |
| 2 | Funcionó una vez. Ahora hágalo verificable. |
| 3 | Inteligencia artificial agéntica |
| 4 | El laboratorio agéntico |
| 5 | Evaluación automatizada y juicio docente |
| 6 | Evaluación final |

**Producto integrador:** *Portafolio de Criterio Digital Docente* (autodiagnóstico DigCompEdu, dossier "qué delego / qué protejo", política personal de uso de IA y plan a 12 meses), con rúbrica publicada en Moodle.

### Contenido del repositorio

| Carpeta | Contenido |
|---|---|
| `clases-html/` | Las 6 sesiones y la portada del módulo como páginas HTML autónomas e interactivas (guardables en PDF) |
| `contenido/` | Malla, guías docentes y fichas de contenido por sesión |
| `sesion-03-ia-agentica/` | Estructura de la sesión de IA agéntica en 5 unidades (descomposición, *reflection*, *tool use* y MCP, evaluaciones, planificación multiagente) + datos de ejemplo sintéticos |
| `agentes/` | Agentes de ejemplo en Python usados en clase: lector de ensayos/creador de diapositivas, investigador multifuente (Wikipedia, OMS) que redacta ensayo y fábula, y búsqueda con evidencia académica |
| `figuras/` | 17 figuras didácticas en SVG y PNG |
| `proyectar/` | Generadores de las diapositivas de proyección |
| `programa/` | Programa oficial del módulo (HTML/PDF) y sus generadores |
| `moodle/` | Rúbrica del portafolio |
| `.claude/` | Reglas y skills de autoría (tono, sistema visual, línea técnica, construir y auditar clases) con las que se produjo el material junto con Claude Code |

## Arquitectura del sistema de autoría

```mermaid
flowchart LR
    REF["referencia/<br/>programa oficial"] --> CL["CLAUDE.md + reglas<br/>tono · visual · línea técnica"]
    CL --> SK["Skills: diseñar-sesion ·<br/>construir-clase · auditar-frontera"]
    SK --> CT["contenido/ (fichas)"]
    CT --> H["clases-html/ sesiones"]
    FIG["figuras/ SVG"] --> H
    H --> PR["proyectar/ diapositivas"]
    H --> MO["Moodle: rúbrica y entregas"]
```

## Capturas

| Sesión 1 | Sesión 3 |
|---|---|
| ![Sesión 1](docs/capturas/sesion-01.png) | ![Sesión 3](docs/capturas/sesion-03.png) |

## Resultados

- Módulo dictado completo: **21 horas, 6 sesiones presenciales** (3 viernes y 3 sábados) en la UCB Santa Cruz, noviembre de 2026.
- 17 de 21 bloques operan con IA; la IA agéntica se enseña **sin código** para participantes no programadores, con los agentes Python como demostración.
- Resultados cualitativos: los participantes cerraron un portafolio con el programa de una materia, el diseño de una sesión y un instrumento de evaluación, hechos en clase con herramientas de IA verificadas.

## Mi rol

Docente del módulo. Diseño curricular, redacción de todo el material, figuras, agentes de demostración y sistema de autoría con IA.

## Cómo ejecutarlo

Las sesiones se abren directamente en el navegador: `clases-html/sesion-01.html`.

Agentes de ejemplo (funcionan en modo sin conexión; con clave usan Gemini):

```bash
pip install google-genai python-pptx beautifulsoup4 pillow
export GEMINI_API_KEY="tu_clave"     # opcional
python3 agentes/agente-2-investigador/orquestador.py
```

> Las claves se leen solo de variables de entorno; el repositorio no contiene credenciales ni datos de estudiantes. Los datos de `sesion-03-ia-agentica/datos_ejemplo/` son sintéticos.

## Autor

**Ivan Fabricio Pedraza Araujo** — IA aplicada a educación y automatización · [IA FACIL BOLIVIA](https://github.com/iafacilbo) · Docente de posgrado UCB.

Licencia del código: [MIT](LICENSE). Material didáctico © 2026 Ivan Fabricio Pedraza Araujo.
