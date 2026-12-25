<p align="center">
  <img src="./assets/banner.png" alt="MUSE — The AI Coding Governance System" width="100%">
</p>

# 🎭 MUSE

**El sistema de gobernanza para programación con IA: roles, memoria y skills, en Markdown sencillo**

<p align="center">

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/myths-labs/muse/blob/main/LICENSE)
[![Version](https://img.shields.io/badge/version-3.10.0-blue.svg)](https://github.com/myths-labs/muse/blob/main/CHANGELOG.md)
[![Stars](https://img.shields.io/github/stars/myths-labs/muse?style=social)](https://github.com/myths-labs/muse)
[![Markdown + Python](https://img.shields.io/badge/Markdown-Python-green.svg)](#)
[![Continuity Runtime](https://img.shields.io/badge/continuity-Python_3.7%2B-blue.svg)](docs/CONTINUITY.md)

</p>

<p align="center">

[![Website](https://img.shields.io/badge/Website-muse.mythslabs.ai-C9A84C?logo=safari&logoColor=white)](https://muse.mythslabs.ai)
[![X @MythsLabs](https://img.shields.io/badge/X-@MythsLabs-black?logo=x)](https://x.com/MythsLabs)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Myths_Labs-0A66C2?logo=linkedin)](https://linkedin.com/company/MythsLabs)
[![Myths Labs](https://img.shields.io/badge/GitHub-Myths_Labs-181717?logo=github)](https://github.com/myths-labs)
[![X Creator](https://img.shields.io/badge/X_Creator-@SunshiningDay-black?logo=x)](https://x.com/sunshiningday)

</p>

> *Las nueve Musas de la mitología griega eran hijas de **Mnemosyne**, la titánide de la Memoria. Transformaron el don de la memoria total de su madre en maestría en las artes y las ciencias.*
>
> *MUSE hereda ese linaje. Ayuda a preservar decisiones y evidencia entre conversaciones con IA, con límites explícitos cuando el historial de origen está incompleto.*

**Novedades en 3.10.0:** iterar en tu propio servidor. Una nueva skill principal y un principio de ETHOS dicen que, mientras una funcionalidad esté sin terminar, debes cambiarla y probarla en entornos de tu propiedad, y ejecutar la PR, la CI, la revisión y la publicación una sola vez, cuando esté terminada. También son nuevas cinco reglas para cualquier puerta automatizada (conjunto de examen congelado, fallos y bloqueos falsos reportados por separado, etiquetas ciegas, todo veredicto registrado); `recall.py` clasifica primero los recuerdos actuales, de últimos los archivos puntero y en el medio los recuerdos con `superseded_by:`, con `--why` para explicar una clasificación; el relevo de cuentas ahora vuelve a comprobar las tareas programadas después de cada cambio. [Guía completa de uso y actualización](docs/CONTINUITY.md).

## ¿Eres nuevo en MUSE? Empieza aquí

**Piensa en MUSE como el cuaderno de proyecto de tu IA: decisiones, avance y un siguiente paso al que volver.**

Tú explicas lo que quieres; la IA planifica, trabaja, comprueba y registra el avance. Recuerda: **Resume para retomar el trabajo · Save para guardar el avance · Bye para cerrar formalmente**. Para detenerte por hoy, guarda y pausa.

**[Lee la guía para principiantes →](docs/QUICKSTART.md)** · [Guía web para compartir](https://muse.mythslabs.ai/guide-en.html) · [简体中文](docs/QUICKSTART_CN.md)

**Herramientas opcionales:** [Selección de herramientas Jev y límites de datos](docs/OPTIONAL_TOOLS.md) cubre decisiones de navegador, revisión, enrutamiento y recuperación bajo demanda. Esos proyectos de terceros no vienen incluidos con MUSE; Resume y Save ordinarios no los requieren.

MUSE es un sistema de gobernanza basado en Markdown para programar en pareja con IA, con un entorno de ejecución en Python para una continuidad protegida. Va más allá de las especificaciones de formato (como AGENTS.md o .cursorrules) al ofrecer un **sistema completo** —aislamiento de roles, memoria persistente, 68 skills, directivas entre roles y tableros visuales— con herramientas locales portables para los clientes compatibles.

```
┌─────────────────────────────────────────────────────┐
│ L3  Memory Infrastructure   mem0 · MemOS · memsearch│  ← MUSE no compite aquí
├─────────────────────────────────────────────────────┤
│ L2  Governance System       🎭 MUSE                 │  ← Único jugador en esta capa
│     Roles · Memory · Skills · Directives · Dashboard│
├─────────────────────────────────────────────────────┤
│ L1  Workflow Kits           Spec Kit · sudocode      │  ← MUSE cubre esto y más
├─────────────────────────────────────────────────────┤
│ L0  Format Specs            AGENTS.md · .cursorrules │  ← MUSE es compatible
└─────────────────────────────────────────────────────┘
```

> **AGENTS.md define el formato. MUSE construye el sistema encima de él.**

Inspirado en [LCM (Lossless Context Management)](https://papers.voltropy.com/LCM) + [lossless-claw](https://github.com/Martian-Engineering/lossless-claw). MUSE adapta esas ideas a flujos de trabajo en Markdown y a un entorno de ejecución en Python para actualizaciones de punto de control protegidas.

[📖 中文文档 / Chinese Docs](./README_CN.md) · [Español](./README.es.md)

---

## ✨ ¿Por qué MUSE?

**Problema**: los asistentes de programación con IA tienen límites de ventana de contexto. Las especificaciones de formato como `.cursorrules` o `AGENTS.md` le dan instrucciones a tu IA, pero no pueden gestionar la **memoria**, los **roles** ni el conocimiento **entre sesiones**. Las conversaciones largas olvidan el contenido inicial. Las conversaciones nuevas empiezan desde cero.

**Solución**: MUSE envuelve a tu IA con un **protocolo de gobernanza**: aislamiento de roles, memoria persistente de doble capa, 68 skills reutilizables, cola de directivas entre roles y tableros visuales. Todo en Markdown sencillo.

| Sin MUSE | Con MUSE |
|---------|---------|
| La IA olvida el contexto inicial en conversaciones largas | Los protocolos previos y posteriores a la compactación preservan la información crítica |
| Las conversaciones nuevas necesitan configuración manual del contexto | `/resume` ensambla automáticamente el contexto en 5 pasos |
| Una sola personalidad para todas las tareas | Aislamiento de roles: build / QA / growth ven solo su contexto |
| Sin memoria entre sesiones | Doble capa: `memory/` (corto plazo) + `MEMORIES.md` (largo plazo) |
| Se repiten los mismos errores | `/distill` destila lecciones → `/search` las encuentra después |
| Sin visibilidad del estado del proyecto | Tablero web + extensión de VS Code |

> 🎯 **Benchmark** (ejecuta `./scripts/benchmark.sh` en tu propio proyecto):
> - `/resume` carga **16,9× más contexto** que un arranque en frío con un `.cursorrules` pelado
> - **15/15** funcionalidades de gobernanza frente a **0/15** en configuraciones solo de especificación de formato
> - 344 líneas de conocimiento acumulado del proyecto frente a 0 retenidas entre sesiones

<p align="center">
  <img src="./assets/demo.webp" alt="MUSE Demo — /resume → boot → work → /ctx → /bye" width="100%">
</p>

<p align="center">
  <img src="./assets/before-after.png" alt="Without MUSE vs With MUSE" width="100%">
</p>

## Opcional

- [Documentación completa](https://github.com/myths-labs/muse/blob/main/README.md)
- [Especificación del protocolo MUSE v1.0](https://github.com/myths-labs/muse/blob/main/docs/PROTOCOL.md)
- [Documentación en chino](https://github.com/myths-labs/muse/blob/main/README_CN.md)
- [Registro de cambios](https://github.com/myths-labs/muse/blob/main/CHANGELOG.md)
- [Índice de skills](https://github.com/myths-labs/muse/blob/main/SKILL_INDEX.md)

**Funciona con**: Claude Code · OpenClaw · OpenCode · Cursor · Windsurf · Gemini CLI · Codex CLI · Copilot · Aider · Antigravity, o cualquier herramienta de IA que admita prompts de sistema.

| Herramienta | Comando de instalación | Formato |
|------|----------------|--------|
| Claude Code / OpenClaw | `./scripts/install.sh --tool claude` | `.agent/skills/` + `CLAUDE.md` |
| OpenCode | `./scripts/install.sh --tool opencode` | `.agents/skills/` + `CLAUDE.md` |
| Cursor | `./scripts/install.sh --tool cursor` | `.cursor/rules/*.mdc` |
| Windsurf | `./scripts/install.sh --tool windsurf` | `.windsurf/rules/*.md` |
| Gemini CLI | `./scripts/install.sh --tool gemini` | `.gemini/skills/` + `GEMINI.md` |
| Codex | `./scripts/install.sh --tool codex` | Entrada `AGENTS.md` + enlaces de skills + entorno de continuidad |
| Copilot | `./scripts/install.sh --tool copilot` | `.github/copilot-instructions.md` |
| Aider | `./scripts/install.sh --tool aider` | `CONVENTIONS.md` |
| Antigravity | `./scripts/install.sh --tool antigravity` | `.gemini/antigravity/skills/` |

**Complemento recomendado**: [**nah**](https://github.com/manuelscgipper/nah), guardián de permisos sensible al contexto para Claude Code. Clasificador determinista que permite automáticamente las operaciones seguras, pregunta por las ambiguas y bloquea patrones peligrosos (por ejemplo, `curl | bash`). Elimina la fatiga de permisos sin sacrificar seguridad. `pip install nah && nah install`

---

## 🚀 Inicio rápido (5 minutos)

### Opción A: configuración interactiva (recomendada)

```bash
# Clona MUSE
git clone https://github.com/myths-labs/muse.git

# Ejecuta la configuración interactiva: configura idioma, modelo y preferencias
cd muse && ./setup.sh
```

El asistente de configuración te preguntará tu idioma, tu modelo de IA y tus preferencias de documentación, y luego configurará todo automáticamente.

### Opción B: instalación multiherramienta (Cursor / Windsurf / Gemini CLI / Codex CLI)

```bash
# Clona MUSE
git clone https://github.com/myths-labs/muse.git

# Instala para tu herramienta (convierte automáticamente al formato correcto)
cd muse && ./scripts/install.sh --tool cursor --target /path/to/your-project

# O detecta automáticamente las herramientas instaladas
./scripts/install.sh --target /path/to/your-project
```

Compatibles: `claude`, `openclaw`, `opencode`, `cursor`, `windsurf`, `gemini`, `codex` o `all`.

### Opción C: configuración manual

```bash
# Clona MUSE
git clone https://github.com/myths-labs/muse.git

# Copia las plantillas a tu proyecto
cp muse/templates/CLAUDE.md your-project/CLAUDE.md
cp muse/templates/USER.md your-project/USER.md
cp muse/templates/MEMORIES.md your-project/MEMORIES.md
mkdir -p your-project/memory your-project/.muse

# Copia las skills y los flujos de trabajo
cp -r muse/skills your-project/.agent/skills
cp -r muse/workflows your-project/.agent/workflows

# Añade las entradas de MUSE a tu .gitignore
cat muse/templates/.gitignore-template >> your-project/.gitignore
```

Tu proyecto debería verse así:

```
your-project/
├── CLAUDE.md              # 📜 Constitución (reglas de hierro de la IA)
├── ETHOS.md               # 💡 Filosofía del constructor (6 principios)
├── USER.md                # 👤 Tus preferencias
├── MEMORIES.md            # 🧠 Lecciones a largo plazo
├── .muse/                 # 🎭 Estados de rol
│   └── build.md           # ⚙️ Ejecución de desarrollo
├── memory/                # Memoria a corto plazo
│   └── YYYY-MM-DD.md
├── .agent/
│   ├── skills/            # Biblioteca de skills
│   └── workflows/         # resume/bye/sync/distill/ctx/sprint/retro
└── [tu código]
```

### 2. Personaliza `CLAUDE.md`

Este es el núcleo de MUSE, la «constitución» de la IA. Edítala para que se ajuste a tu proyecto:

```markdown
# Reglas de hierro
1. Toda la comunicación en [tu idioma]
2. Revisa las Skills antes de CUALQUIER tarea
3. Archivos grandes: ver ≤300 líneas a la vez
4. Contexto ≥ 80%: salir de inmediato
5. Verificar antes de afirmar que está terminado
6. Terminar las conversaciones con /bye
```

### 3. Empieza a usarlo

```
You: /resume strategy Lane A  ← Recupera tu rol y tu línea de trabajo reales
     ... trabajo ...
You: /save                    ← Guarda el avance y sigue trabajando
You: Save and pause for today. ← Una parada diaria normalmente no necesita Bye
You: /bye                     ← Revisa formalmente y cierra una etapa
```

`strategy Lane A` es un ejemplo; conserva el rol y la Lane de tu proyecto. En la misma conversación, simplemente di «continúa».

**Flujo de trabajo sprint** (v2.29+):

```
You: /sprint           ← Pensar → Planificar → Construir → Revisar → Probar → Publicar → Reflexionar
You: /retro            ← Estadísticas semanales desde el registro de git + memoria (commits, publicado, lecciones)
```

---

## 🏛 Arquitectura

```mermaid
graph TB
    subgraph "🏛 Capa de constitución"
        A["CLAUDE.md"] --> B["Reglas de hierro + Seguridad"]
        A --> C["ETHOS.md<br/>Filosofía del constructor"]
    end

    subgraph "🎭 Capa de roles"
        R[".muse/*.md<br/>build · qa · growth"] --> S["Aislamiento de roles"]
        R --> T["📡 Cola de directivas<br/>mensajería entre roles"]
    end

    subgraph "🧠 Capa de memoria"
        D["memory/*.md<br/>corto plazo"] -->|"/distill"| E["MEMORIES.md<br/>largo plazo"]
        D --> D1["Detección de deriva<br/>obsoleto >7d se marca automáticamente"]
        E --> E1["4 categorías<br/>preferencia · retroalimentación<br/>proyecto · referencia"]
    end

    subgraph "🤖 Coordinador"
        CO["coordinator-mode"] --> CO1["Entender → Despachar"]
        CO --> CO2["Síntesis de subagentes"]
    end

    subgraph "⚡ Capa de skills (68)"
        G["Skills de activación<br/>bajo demanda"]
        H["Skills de ciclo de vida<br/>strategic-compact"]
    end

    subgraph "🔄 Capa de flujos de trabajo"
        I["/resume"] --> J["Trabajo"]
        J -->|"/sprint"| SP["Pensar→Planificar→Construir<br/>→Revisar→Probar→Publicar"]
        J -->|"/ctx"| K{"¿Sano?"}
        K -->|"🟢"| J
        K -->|"🔴"| L["/bye"]
        L --> D
        L --> L1["Gemelo digital<br/>actualización de perfil"]
    end
```

### Correspondencia de conceptos LCM

| Concepto LCM | Implementación en MUSE | Descripción |
|---------|----------|------|
| Persistencia en SQLite | `memory/` + `MEMORIES.md` | Markdown como base de datos |
| Nodos hoja | `memory/YYYY-MM-DD.md` | Instantáneas diarias de conversación |
| Nodos condensados | `MEMORIES.md` | Lecciones destiladas entre días |
| Condensación | `/distill` | Hoja → memoria a largo plazo |
| Ensamblador | `/resume` | Ensamblaje de contexto |
| lcm_grep | `./scripts/search.sh` (TF-IDF) | Búsqueda semántica clasificada |
| compact:before | Protocolo previo a la compactación | Guardar antes de comprimir |
| contextThreshold | Línea roja del 80% en `/ctx` | Comprobación automática de salud |

---

## 📖 Comandos

| Comando | Descripción | Entrada |
|---------|------------|:-----:|
| `/start` | Configuración inicial: configura proyecto, roles e idioma | Ninguna (interactivo) |
| `/resume [scope]` | Arranque: restaurar contexto y empezar a trabajar | `build`, `growth`, etc. |
| `/sprint` | Sprint de funcionalidad: Pensar → Planificar → Construir → Revisar → Probar → Publicar → Reflexionar | Ninguna (guiado) |
| `/retro` | Retrospectiva semanal: estadísticas desde el registro de git + memoria | Ninguna |
| `/settings` | Cambiar idioma, modelo de IA o preferencias | Subcomando (opcional) |
| `/ctx` | Comprobación de salud del contexto (🟢🟡🔴) | Ninguna |
| `/bye` | Cierre en un clic: guardar, sincronizar, archivar | Ninguna |
| `/distill` | Condensar `memory/` → `MEMORIES.md` | Ninguna |
| `/search` | Búsqueda TF-IDF en memoria, roles y skills | Cadena de consulta |
| `/sync [direction]` | Sincronización entre archivos en configuración multirrol | Dirección (opcional) |
| `/sync receive` | Traer actualizaciones de otros roles en mitad de la conversación | Ninguna |
| `/resume [project] qa` | Iniciar verificación de QA (independiente de build) | Nombre del proyecto (opcional) |
| `/resume crash` | Recuperarse de una explosión de contexto | Ninguna |
| `/handoff save` · `/handoff <lane>` · `/handoff status` | Relevo de cuentas multilínea: guardar antes de cambiar de cuenta y continuar con la nueva | Id de Lane desde `.muse/orchestration.json` |
| `/away` (`/托`) · `/back` (`/回`) | Modo ausente: los agentes deciden lo que pueden y ponen el resto en cola; al volver, una sola lista | Ninguna |

### Guardado automático defensivo (defensa L0)

MUSE no espera a que el contexto se agote. Cada **10 rondas de interacción**, actualiza en silencio `memory/CRASH_CONTEXT.md`. Si ocurre una explosión repentina, se pierden como máximo 10 rondas de avance.

| Capa | Activador | Fiabilidad |
|:----:|------|:------:|
| L0 | Cada 10 rondas (silencioso) | ⭐⭐⭐ |
| L1 | Detección de contexto 🔴 | ⭐⭐ |
| L2 | `/resume crash` escanea `convo/` | ⭐ |

### Detección de destilación automática

Cada `/bye` comprueba automáticamente la acumulación en `memory/`. Te recuerda hacer `/distill` cuando:
- Hay ≥ 7 días de registros sin destilar
- Hay ≥ 5 archivos de registro nuevos desde la última destilación
- Hay ≥ 15 archivos en total y nunca se ha destilado

---

## 🧩 Sistema de skills

### Comportamiento de carga

| Tipo | Cuándo se carga | Ejemplos |
|------|---------|------|
| **Siempre activa** | Cada turno, automáticamente | Reglas de hierro de `CLAUDE.md`, Seguridad |
| **De activación** | Cuando la tarea coincide | `git-commit`, `systematic-debugging` |
| **De ciclo de vida** | En eventos específicos | `strategic-compact` (compresión), `verification` (finalización) |

### Clasificación por niveles

| Nivel | Descripción | ¿Viene con MUSE? | Ejemplos |
|:----:|------|:-------------:|------|
| **🏛 Principal** | Necesaria para que MUSE funcione | ✅ Integrada | `context-health-check`, `strategic-compact`, `verification-before-completion`, `using-superpowers` |
| **🔧 Caja de herramientas** | Herramientas generales de desarrollo, recomendadas | ✅ Incluida | `git-commit`, `systematic-debugging`, `security-review`, `tdd-workflow`, `frontend-design`, `ui-ux-pro-max`, +19 más |
| **🎯 De dominio** | Creada por el usuario, específica de un dominio | ❌ Privada | Tus propias skills personalizadas |

### Ciclo de vida de una skill

```
las lecciones de memory/ se repiten → /distill encuentra el patrón → escribir en MEMORIES.md
→ aparece ≥3 veces → ascender a la constitución CLAUDE.md
→ la metodología es lo bastante genérica → crear una nueva Skill
→ útil en varios proyectos → contribuir a la caja de herramientas de MUSE
```

---

## 📁 Convención de directorios

### Estructura estándar del proyecto

```
project/
├── CLAUDE.md              # 📜 Constitución
├── README.md              # README público
├── LICENSE                # Licencia
├── USER.md                # Preferencias (privado)
├── MEMORIES.md            # Lecciones a largo plazo (privado)
├── assets/                # 🎨 Recursos del proyecto (público)
│   ├── logo.png           # Logo del proyecto
│   ├── banner.png         # Banner del README/social
│   ├── screenshots/       # Capturas de pantalla de la app
│   ├── diagrams/          # Diagramas de arquitectura
│   └── social/            # Recursos sociales (imágenes OG, vistas previas)
├── .muse/                 # 🎭 Estados de rol (privado)
│   ├── build.md / qa.md / growth.md / ...
├── memory/                # Memoria a corto plazo (privado)
│   └── YYYY-MM-DD.md
├── convo/                 # Archivos de conversación (privado)
│   └── YYMMDD/
├── docs/                  # Documentación
│   ├── [docs públicos]    # → git push ✅
│   └── internal/          # Estrategia/recaudación (privado)
├── src/ | packages/       # Código fuente
└── .agent/                # Skills + flujos de trabajo (privado)
```

### Convenciones de nombres

| Categoría | Patrón | Ejemplo |
|------|------|------|
| Registros de memoria | `YYYY-MM-DD.md` | `2026-03-12.md` |
| Conversaciones | `YYMMDD-NN-desc.md` | `260312-02-muse_setup.md` |
| Archivos de explosión | Sufijo `+_CRASH` | `260312-05-debug_CRASH.md` |
| Roles en .muse | `[role].md` en minúsculas | `build.md`, `qa.md` |

### Convención de recursos

| Subdirectorio | Propósito | Patrón de nombre |
|-------------|---------|---------------|
| `assets/` (raíz) | Logo, banner, favicon | `logo.png`, `banner.png`, `favicon.ico` |
| `assets/screenshots/` | Capturas de pantalla de funcionalidades | `feature-name.png` o `YYMMDD-feature.png` |
| `assets/diagrams/` | Arquitectura, diagramas de flujo | `component-name-diagram.png` |
| `assets/social/` | Imágenes OG, tarjetas sociales | `og-default.png`, `x-card.png` |

> **Consejo**: mantén `assets/` en git (público). Los archivos de video grandes (>10MB) deberían usar Git LFS o alojamiento externo.

---

## 🔧 Personalización

### Configuración mínima (proyecto personal)

Solo 3 cosas:
- `CLAUDE.md` — Constitución (obligatoria)
- `memory/` — Memoria a corto plazo (obligatoria)
- `MEMORIES.md` — Memoria a largo plazo (recomendada)

### Configuración estándar (desarrollador independiente)

Añade el sistema de roles:
- `.muse/build.md` — Estado de desarrollo
- `.muse/qa.md` — Verificación de calidad
- `USER.md` — Preferencias personales

### Configuración completa (equipo / multiproyecto)

Añade GM + todos los roles + sincronización:
- `.muse/strategy.md` — Estrategia (global, una por espacio de trabajo)
- `.muse/gm.md` — GM del proyecto (CEO a nivel de proyecto)
- `.muse/build.md` + `qa.md` + `growth.md` + `ops.md` + `research.md` + `fundraise.md`
- Flujo `/sync` — Sincronización entre roles

---

## 🔌 Servidor MCP (complemento de Claude)

MUSE incluye un **servidor MCP (Model Context Protocol)** integrado: una implementación en Bash sin dependencias que permite a Claude Code, Cursor y otras herramientas acceder a los archivos de rol, la memoria y las directivas de tu proyecto mediante un protocolo estándar.

### Configuración rápida

```bash
# Desde tu proyecto con MUSE activado
./scripts/mcp-server.sh --help
```

### Herramientas disponibles

| Herramienta | Descripción |
|------|-------------|
| `muse_get_status` | Leer todas las líneas L0 → vista general del proyecto (~400 tokens) |
| `muse_list_roles` | Listar todos los archivos de rol con resúmenes |
| `muse_get_role` | Leer en profundidad un archivo de rol específico |
| `muse_send_directive` | Enviar una directiva 📡 entre roles |
| `muse_write_memory` | Añadir al registro de memoria de hoy |
| `muse_search_memory` | Buscar en los archivos de memoria |

### Configuración

Añádelo a la configuración MCP de tu herramienta (por ejemplo, `~/.config/claude/claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "muse": {
      "command": "/path/to/muse/scripts/mcp-server.sh",
      "args": ["--project-root", "/path/to/your/project"]
    }
  }
}
```

> **Requiere**: `jq` (`brew install jq` en macOS, `apt install jq` en Linux)

---

## 🌐 Integraciones MCP opcionales de terceros

MUSE enlaza servidores MCP de terceros bien evaluados como complementos opcionales. Cada uno funciona de forma independiente, tiene su propio token y configuración, y es totalmente voluntario.

| MCP | Propósito | Costo | Configuración |
|-----|---------|------|-------|
| 🎨 **Lazyweb** | Búsqueda de referencias de diseño de UI · capturas de apps reales + descripciones semánticas (páginas de precios, incorporación, tableros, etc.) | Gratis (token por usuario) | [`/setup-lazyweb`](.agent/workflows/setup-lazyweb.md) — 3 pasos, ~2 min |

> **Cómo funciona**: abre la página de instalación del proveedor, copia el bloque de instrucciones de instalación generado (con el token incrustado), pégalo a tu agente de IA (Claude Code / Cursor / Codex / OpenClaw / Windsurf, etc.) y di «instala esto». El agente elige la ruta de instalación correcta para su cliente. Reinicia el cliente para cargar las herramientas.
>
> **Por qué enlazamos estos**: la calibración del gusto en diseño no es trivial sin referencias reales. Lazyweb da a los proyectos impulsados por MUSE acceso a una biblioteca de diseño curada, útil cuando un agente necesita asesorar sobre páginas de precios, flujos de incorporación, diseños de tablero o comparar una maqueta con patrones de la industria.

¿Quieres sugerir otro MCP para la lista? Abre una PR: evaluamos disponibilidad de nivel gratuito, seguridad sin facturación y aislamiento de token por usuario.

---

## 🤔 Preguntas frecuentes

**P: ¿MUSE requiere instalación?**
Las skills en Markdown pueden leerse directamente. Para la continuidad protegida, usa el instalador nativo con Python 3.7+ y Git; consulta docs/CONTINUITY.md.

**P: ¿Qué herramientas de IA admite?**
Diez herramientas con soporte nativo de instalación: **Claude Code**, **OpenClaw**, **OpenCode**, **Cursor**, **Windsurf**, **Gemini CLI**, **Codex CLI**, **Copilot**, **Aider** y **Antigravity**. Ejecuta `./scripts/install.sh --tool <name>` para instalar en el formato correcto de cada herramienta. Además, `./scripts/convert-skills.sh --tool <name>` exporta las 68 skills a cualquier formato compatible. Importa desde [agency-agents](https://github.com/msitarzewski/agency-agents) (35K+ ⭐) con `--import agency-agents`.

**P: ¿En qué se diferencia de lossless-claw?**
lossless-claw es un complemento de código (SQLite + DAG + subagentes) que requiere el entorno de OpenClaw. MUSE usa skills en Markdown y un entorno de continuidad en Python. Sus límites de fuentes registradas y sus clientes compatibles se describen en la guía de continuidad.

**P: ¿Qué pasa si los archivos de memory/ se acumulan?**
Archiva los archivos de más de 30 días en `memory/archive/`. Usa `/distill` primero para extraer las lecciones clave a `MEMORIES.md` y luego archiva los originales de forma segura.

**P: ¿Hay un tablero visual?**
¡Sí! Dos opciones:
- **En línea**: visita [muse.mythslabs.ai/dashboard](https://muse.mythslabs.ai/dashboard) y carga la carpeta de tu proyecto: 100 % en el cliente, los datos permanecen en tu navegador.
- **Local**: ejecuta `./scripts/dashboard.sh` para generar un tablero HTML autocontenido en `.muse/dashboard.html`.

**P: ¿Cómo descubro y comparto skills?**
Usa `./scripts/skill-discovery.sh` con comandos como `recommend "frontend"`, `categories`, `stats`, `export <name>` o `registry`. Consulta el [registro de cambios](CHANGELOG.md) para más detalles.

**P: ¿Hay una extensión de VS Code?**
Sí: `vscode-extension/` ofrece una barra de actividad con vistas en árbol de Roles, Skills y Memoria, además de tablero y búsqueda de skills en el editor. Ejecuta `cd vscode-extension && npm install && npm run compile` y luego pulsa F5.

## 💬 Síguenos

- 🌐 GitHub: [Myths Labs](https://github.com/myths-labs)
- 🐦 X (Twitter): [@MythsLabs](https://x.com/MythsLabs)
- 💼 LinkedIn: [Myths Labs](https://linkedin.com/company/MythsLabs)
- 👤 Creador: [@SunshiningDay](https://x.com/sunshiningday) — desarrollador independiente, construye MUSE en solitario

---

## 🙏 Créditos

- [gstack](https://github.com/garrytan/gstack) de Garry Tan — canalización sprint, ética del constructor y metodología de reencuadre (fábrica de software de código abierto del CEO de YC)
- [Artículo LCM](https://papers.voltropy.com/LCM) de Ehrlich y Blackman — fundamento teórico de la gestión de contexto sin pérdidas
- [lossless-claw](https://github.com/Martian-Engineering/lossless-claw) de Martian Engineering — implementación de LCM para OpenClaw
- [nah](https://github.com/manuelscgipper/nah) de Manuel Schipper — guardián de permisos sensible al contexto (complementa el protocolo de seguridad de MUSE)
- Mitología griega — Mnemosyne y sus nueve Musas, símbolos eternos de la memoria y la creación

---

## 📜 Licencia

MIT © [Myths Labs](https://github.com/myths-labs)

---

<p align="center">
  Construido con 🎭 por <a href="https://github.com/myths-labs">Myths Labs</a> — Desarrollado en solitario por <a href="https://github.com/jc-myths">JC</a>
</p>

<p align="center">
  <i>MUSE v3.10.0</i>
</p>
