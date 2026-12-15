🇺🇸 English | 🇪🇸 [Español](README.es.md)

# Postgraduate Module: Teachers' Digital Competencies + AI in Higher Education

> Complete teaching materials for a 21-hour master's module (UCB, Bolivia) on digital teaching competencies and AI in higher education: six interactive HTML sessions, example Python AI agents, figures and the authoring system used to build them.

**Complete materials for module ESD 527 of the Master's in Higher Education at the Universidad Católica Boliviana (UCB), Santa Cruz campus, taught November 6–21, 2026.**

![HTML / CSS](https://img.shields.io/badge/HTML%20%2F%20CSS-E34F26?style=flat-square&logo=html5&logoColor=white) ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Gemini API](https://img.shields.io/badge/Gemini%20API-8E75B2?style=flat-square&logo=googlegemini&logoColor=white) ![Claude Code](https://img.shields.io/badge/Claude%20Code-D97757?style=flat-square&logo=anthropic&logoColor=white) ![DigCompEdu](https://img.shields.io/badge/DigCompEdu-1F4E79?style=flat-square) ![Moodle](https://img.shields.io/badge/Moodle-F98012?style=flat-square&logo=moodle&logoColor=white) ![MIT License](https://img.shields.io/badge/MIT%20License-yellow?style=flat-square)

---

## Problem

Teacher-training programs tend to teach trendy AI tools that expire within months. Participants (professionals preparing for university teaching) need **judgment**: deciding which tasks to delegate to the machine and which functions to protect as human, and being able to defend that position with evidence.

## Solution

A **21-hour module in 6 sessions** with a central thesis:

> Digital teaching competence is defined by the judgment to decide what is delegated to the machine and what is protected as a human function, not by mastery of the tools.

Module arc: **use → understand → decide → lead**, with ethical, pedagogical and technological criteria (DigCompEdu, UNESCO ICT-CFT and ISTE frameworks).

| Session | Title |
|---|---|
| 1 | AI answers. You decide. |
| 2 | It worked once. Now make it verifiable. |
| 3 | Agentic artificial intelligence |
| 4 | The agentic lab |
| 5 | Automated assessment and teacher judgment |
| 6 | Final assessment |

**Capstone product:** *Teacher Digital Judgment Portfolio* (DigCompEdu self-assessment, a "what I delegate / what I protect" dossier, a personal AI-use policy and a 12-month plan), with a rubric published in Moodle.

### Repository contents

| Folder | Contents |
|---|---|
| `clases-html/` | The 6 sessions and the module cover as standalone, interactive HTML pages (savable as PDF) |
| `contenido/` | Curriculum map, teaching guides and content sheets per session |
| `sesion-03-ia-agentica/` | Structure of the agentic AI session in 5 units (decomposition, *reflection*, *tool use* and MCP, evaluations, multi-agent planning) + synthetic sample data |
| `agentes/` | Example Python agents used in class: essay reader/slide creator, multi-source researcher (Wikipedia, WHO) that writes an essay and a fable, and search with academic evidence |
| `figuras/` | 17 teaching figures in SVG and PNG |
| `proyectar/` | Generators for the projection slides |
| `programa/` | Official module syllabus (HTML/PDF) and its generators |
| `moodle/` | Portfolio rubric |
| `.claude/` | Authoring rules and skills (tone, visual system, technical line, build and audit classes) used to produce the material together with Claude Code |

## Authoring system architecture

```mermaid
flowchart LR
    REF["referencia/<br/>official syllabus"] --> CL["CLAUDE.md + rules<br/>tone · visual · technical line"]
    CL --> SK["Skills: diseñar-sesion ·<br/>construir-clase · auditar-frontera"]
    SK --> CT["contenido/ (content sheets)"]
    CT --> H["clases-html/ sessions"]
    FIG["figuras/ SVG"] --> H
    H --> PR["proyectar/ slides"]
    H --> MO["Moodle: rubric and submissions"]
```

## Screenshots

| Session 1 | Session 3 |
|---|---|
| ![Session 1](docs/capturas/sesion-01.png) | ![Session 3](docs/capturas/sesion-03.png) |

## Results

- Module fully delivered: **21 hours, 6 in-person sessions** (3 Fridays and 3 Saturdays) at UCB Santa Cruz, November 2026.
- 17 of 21 blocks work with AI; agentic AI is taught **without code** for non-programmer participants, with the Python agents as demonstration.
- Qualitative results: participants closed a portfolio with a course syllabus, a session design and an assessment instrument, all produced in class with verified AI tools.

## My role

Module instructor. Curriculum design, writing of all the material, figures, demonstration agents and AI-assisted authoring system.

## How to run it

The sessions open directly in the browser: `clases-html/sesion-01.html`.

Example agents (they work offline; with a key they use Gemini):

```bash
pip install google-genai python-pptx beautifulsoup4 pillow
export GEMINI_API_KEY="your_key"     # optional
python3 agentes/agente-2-investigador/orquestador.py
```

> Keys are read only from environment variables; the repository contains no credentials or student data. The data in `sesion-03-ia-agentica/datos_ejemplo/` is synthetic.

> **Note:** the course material itself (sessions, guides, rubric) is written in Spanish, the language of instruction.

## Author

**Ivan Fabricio Pedraza Araujo** — Applied AI for education and automation · [IA FACIL BOLIVIA](https://github.com/iafacilbo) · UCB postgraduate lecturer.

Code license: [MIT](LICENSE). Teaching material © 2026 Ivan Fabricio Pedraza Araujo.
