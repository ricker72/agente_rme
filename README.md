<div align="center">

![RME Agente AI](assets/images/rme_agent_ai_banner.png)

# 🧠 RME Agente AI Alpha

**Plataforma de planificación, generación y edición asistida de mapas OpenTibia**

[![Estado](https://img.shields.io/badge/estado-alpha-FF6B6B?style=for-the-badge)](#-estado-del-proyecto)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](#-lenguajes-y-tecnologías)
[![Tibia](https://img.shields.io/badge/tibia-13.20_→_15.33-FFD700?style=for-the-badge)](#-novedades)
[![MCP](https://img.shields.io/badge/MCP-ready-9C27B0?style=for-the-badge)](#-mcp--cli-núcleo-certificado)
[![Secret guard](https://img.shields.io/badge/secret_guard-PASS-00C853?style=for-the-badge)](#-contribuciones)
[![OTBM](https://img.shields.io/badge/formato-OTBM-C96F26?style=for-the-badge)](#-compatibilidad)

[Desarrollador](https://github.com/ricker72) · [Portafolio y noticias](https://ricker72.github.io/) · [App de escritorio](https://github.com/ricker72/RME-Alpha-AI/releases)

</div>

## Qué es RME Agente AI

RME Agente AI es un proyecto orientado a crear el sucesor asistido por inteligencia artificial de los flujos de trabajo de Remere's Map Editor. Su objetivo no es producir dibujos aproximados ni colocar IDs inventados: busca construir mapas OpenTibia originales mediante materiales oficiales, reglas reales de brushes, edición transaccional y validación OTBM.

El proyecto está formado por dos partes que trabajan en conjunto:

- **Agente RME** (este repositorio): núcleo de planificación, conocimiento, materiales, brushes, OTBM, render, decoder y control de calidad.
- **RME Workspace / RME Alpha AI** ([releases](https://github.com/ricker72/RME-Alpha-AI/releases)): aplicación de escritorio que funciona como editor visual y como interfaz del agente, con viewport, paletas, historial, metadatos y propuestas de IA revisables.

El proyecto se encuentra en fase **Alpha**. La compatibilidad, el renderizado y las herramientas de edición continúan evolucionando y se verifican contra Canary's Map Editor y sus fuentes.

## ✨ Novedades

<details open>
<summary><b>🖥️ Soporte híbrido de cliente (cualquier <code>appearances-*.dat</code>)</b></summary>

- Se acepta la **carpeta completa del cliente** (`client.exe` + `cache/` o `assets/`); el payload se resuelve dentro de `assets/`, `cache/` o subcarpetas.
- Paletas y brushes **filtrados por el cliente real**: un brush solo se muestra si al menos uno de sus IDs existe en el `appearances-*.dat` activo; los tilesets vacíos se ocultan.
- 🚫 **Cero IDs inventados**: sin pack configurado, best-effort completo.
- Módulo único de resolución en el core: `core/editor/appearances_location.py` (antes había rutas con el nombre del `.dat` de 15.24 fijo en el código).

</details>

<details open>
<summary><b>🌐 10 versiones dudantas soportadas (13.20 → 15.25)</b></summary>

| Tag | Tag | Tag |
|:---:|:---:|:---:|
| `15.25.0a00a0` | `15.13.02dfc3` | `15.11.c9d1cf` |
| `15.00.249ccc` | `14.12.95abf3` | `14.05.70ce66` |
| `13.40.93b0a1` | `13.32.14520` | `13.21.13839` |
| `13.20.13560` | — | — |

> Fuente: [dudantas/tibia-client releases](https://github.com/dudantas/tibia-client/releases).
> Solo mapeo tag→fallback (base 15.24 + filtro híbrido): **sin hashes ni items inventados**; la versión autoritativa sigue siendo el fingerprint del `.dat` propio.

</details>

<details>
<summary><b>🤖 Planner e IAs 100% híbridos + casas construidas por IA</b></summary>

- El planner, AI Studio y el materializador semántico resuelven contra la **vista híbrida** del pack activo (`BrushDatabase.version_brush_definitions()`); el bridge del planner versiona su caché por fingerprint del pack (`rebind_pack`) y el servicio agente expone `rebind_materials()`.
- Nueva capa `houses` en `apply_semantic_plan`: la IA manda `layers: ["houses"]` + `house: {name, rent?}` y **el core genera el ID** (los IDs de la IA se rechazan: `DIRECT-HOUSE-ID`), con validación de solape, un solo piso, entrada transitable, auditoría y rollback total. En el core: `GameplayP1System.create_house()` con los mismos gates.
- 🐉 **Respawns en áreas**: el core decide los monstruos desde el catálogo oficial (`suggest_monster_spawns`) con validación de accesibilidad antes de aplicar.

</details>

<details>
<summary><b>🔓 Decoder híbrido + MCP/CLI en el núcleo</b></summary>

- `core/opentibia/assets/client_pack_decoder.py`: inventario y decodificación de **cualquier** pack cliente (fail-closed `BLOCKED` si hay cero o varios `.dat`); `AppearanceLoader` acepta nombres modernos sin hash.
- `core/mcp/`: contratos de las 14 tools semánticas + guard multi-cliente (`RME-AI-PROPOSAL-OWNED`). El transporte STDIO/IPC sigue en el desktop, que es quien tiene los documentos vivos.
- `core/cli/batch_spec.py`: validación de specs y generación de `.bat` seguros con los mismos límites del desktop.
- Selección geométrica en el core (`select_rect`, `extend_rect`, `subtract_rect`, `select_polygon`) con paridad exacta del selector del workspace.

</details>

<details>
<summary><b>🏷️ Versionado y updater automático</b></summary>

```
v1.0.0-alpha.2 → v1.0.1-alpha → v1.0.2-alpha → …
```

- `scripts/bump_version.py <tag> --rev <N> --summary "…"` sincroniza `CURRENT_RELEASE` y sella las notas; `build_release.py --deploy-user` compila y refresca usuarios en la misma corrida.
- El updater compara contra el tag publicado, descarga el `.zip` + `.sha256` del Release y actualiza solo vía `RMEUpdater.exe`.

</details>

## Objetivo principal

Permitir que una persona describa una ciudad, hunt, isla, cueva o región jugable y que el sistema pueda:

1. Interpretar la intención sin convertir texto directamente en IDs.
2. Diseñar una geometría nueva y jugable mediante el Planner semántico.
3. Seleccionar materiales, grounds, borders, walls y doodads oficiales del pack activo.
4. Materializar el diseño con brushes compatibles con la gramática de RME.
5. Mostrar la construcción en un viewport editable con sprites reales.
6. Detectar defectos visuales, repeticiones y problemas de jugabilidad.
7. Aplicar reparaciones mediante transacciones con undo y rollback.
8. Exportar un OTBM compacto y validado para abrirlo en Canary/RME.

## Arquitectura actual

```text
Prompt o edición humana
        |
        v
Mapper Planner + Scene Graph semántico (vista híbrida del pack)
        |
        v
Contextual Material Resolver + bridge con fingerprint por pack
        |
        v
Ground / Border / Wall / Doodad / House Brush Engines
        |
        v
Editable Map + transacciones atómicas (+ GameplayP1: casas, spawns, zonas)
        |
        v
OTBM lossless + roundtrip validator
        |
        v
Render sprite-backed + Visual QA + Gameplay QA
        |
        v
Revisión humana y exportación
```

Accesos certificados al núcleo: `WorkspaceAgentService` (`rebind_materials`), `WorkspacePlannerBridge` (`rebind_pack`), `client_pack_decoder`, MCP contracts y CLI kernel. La UI nunca muta tiles directamente.

### Núcleo certificado

- Lectura, mutación copy-on-write y serialización OTBM.
- Preservación de payloads OTBM desconocidos durante la edición.
- Catálogo de materiales compilado desde definiciones oficiales.
- Resolución contextual de GroundBrush, WallBrush y DoodadBrush contra el pack híbrido activo.
- Creación certificada de casas (`create_house`: nombre, un piso, sin solape, entrada con ground, ID del core).
- Decoder híbrido de packs cliente completos con evidencia de flags.
- AutoBorder basado en máscara completa de ocho vecinos.
- ItemType flags y stacks validados antes de exportar.
- Renderizado independiente de la UI mediante `rme_rendering`.
- QA visual para sprites ausentes, tiles negros, stacks y draw order.

### Planner y aprendizaje controlado

- Planner jerárquico para regiones, rutas, estructuras y gameplay.
- Scene Graph y máscaras semánticas por capas.
- Análisis abstracto de mapas de referencia sin copiar coordenadas.
- Base de conocimiento SQLite con procedencia verificable.
- Ecological Distribution Planner para distribuir familias naturales.
- Density Budget para limitar saturación y mantener zonas transitables.
- Repetition Critic para detectar dominancia, patrones repetidos y mala separación.
- Similarity Guard para proteger la originalidad de la geometría generada.
- Ciclo de propuesta, inspección, reparación y aprobación humana.

### RME Workspace

- Ciclo de vida de documentos y mapas editables.
- Viewport con sprites oficiales, pisos, zoom y navegación.
- Paletas de terreno, doodads, items, casas, criaturas y RAW (filtradas por pack híbrido).
- Selección, copy/paste, fill, replace, undo y redo transaccionales.
- Edición de towns, houses, zones, waypoints, spawns, NPCs y propiedades.
- Panel AI Studio para generar propuestas y revisar diferencias antes de aplicar cambios.
- Servidor MCP (14 tools semánticas), CLI/batch seguro e historial de acciones.

## Fuentes de verdad

RME Agente AI no permite que un modelo invente materiales o IDs. La autoridad técnica se consulta en este orden:

1. Sources y materiales de Canary/RME.
2. `appearances-*.dat` y `catalog-content.json` del cliente compatible (cualquier versión).
3. OTB, ItemType flags y estructura OTBM.
4. Métricas abstractas de `world.otbm` y mapas de referencia autorizados.
5. Reglas del Planner con procedencia almacenada.
6. Sugerencias de modelos locales o cloud.

La salida de una IA es intención semántica. Solo el Material Resolver y los Brush Engines certificados pueden escoger items concretos.

## Lenguajes y tecnologías

| Área | Tecnologías |
|---|---|
| Núcleo y Planner | Python 3.10+ |
| Aplicación de escritorio | Python, PySide6 / Qt 6 |
| Persistencia | SQLite, SQL, JSON |
| Materiales OpenTibia | XML, OTB, DAT y catálogos JSON |
| Mapas y gameplay | OTBM, XML y Lua |
| Render | Sprites oficiales, Pillow y servicios `rme_rendering` |
| Contratos MCP/CLI | JSON-RPC STDIO, specs JSON validadas, `.bat` generados |
| Herramientas web locales | HTML, CSS y JavaScript |
| Automatización | PowerShell y shell scripts |
| Fuentes de referencia | C++ de Canary/RME y reglas auditadas de SharpMapTracker en C# |

## 🤖 Modelos de IA y uso responsable

El servidor local puede orquestar proveedores configurados por el usuario:

- Ollama local o cloud.
- OpenRouter.
- PaxSenix.
- Modo de consenso entre varios modelos cuando el equipo y la configuración lo permiten.

> [!IMPORTANT]
> **La IA asiste, no sustituye.** Toda propuesta de la IA requiere revisión y aprobación humana antes de tocar el mapa. Ningún modelo puede escribir directamente un ID al mapa ni saltarse los validadores.
>
> **Este proyecto no es ni incluye un bot.** No automatiza el juego, no interactúa con clientes oficiales en línea y no elude medidas técnicas de ningún servicio. Es una herramienta de edición de mapas offline para el ecosistema OpenTibia.
>
> Las credenciales no se incluyen en el repositorio. Se obtienen mediante variables de entorno o un almacén seguro del sistema operativo.

## Compatibilidad

El desarrollo está dirigido a flujos OpenTibia compatibles con:

- OTBM y mapas editables en Canary/RME.
- Materiales y brushes de Canary's Map Editor v4.
- Packs cliente 13.20 → 15.33 mediante soporte híbrido (packs dudantas incluidos).
- Assets oficiales proporcionados localmente por el usuario.
- Servidores OpenTibia que consuman mapas, spawns, NPCs y scripts compatibles.

Los assets del cliente, mapas de referencia, bases compiladas y builds no se distribuyen dentro del repositorio cuando exceden las políticas de GitHub o sus respectivas licencias.

## Ejecución para desarrollo

Clona el repositorio y prepara un entorno Python compatible. Los assets oficiales deben seleccionarse localmente; no se descargan ni se incluyen automáticamente.

```powershell
# Interfaz de Agente RME
python rme_ai_studio_launcher.py

# Superficie CLI disponible
python rme.py --help

# Diagnóstico del núcleo
python rme.py health
```

La arquitectura detallada y las reglas obligatorias se encuentran en [docs/wiki/README.md](docs/wiki/README.md).

## Estado del proyecto

**RME Agente AI Alpha** está en desarrollo activo. Ya cuenta con base funcional para lectura OTBM, materiales híbridos, brushes, Planner versionado, decoder de packs, render y edición asistida con casas y spawns.

- [x] Soporte híbrido de cliente (carpeta completa, cualquier versión)
- [x] Planner e IAs contra materiales del pack activo
- [x] Creación de casas por IA con gates certificados
- [x] Respawns en áreas decididos por el core
- [x] Contratos MCP + kernel CLI en el núcleo
- [ ] Paridad total interactiva con RME
- [ ] Generación autónoma consistente de mapas profesionales

No se considera terminada una función por mostrar una interfaz o producir un archivo. Cada bloque debe probarse contra datos oficiales, abrirse correctamente en Canary/RME y superar validaciones visuales, estructurales y de jugabilidad.

## Metas de desarrollo

### Corto plazo

- Completar la paridad interactiva de menús, shortcuts y herramientas RME restantes.
- Cerrar la orientación contextual de walls, mountains, roofs y doodads.
- Fortalecer la generación de biomas con familias y densidades coherentes.
- Ampliar los inventarios híbridos a criaturas y outfits por pack.

### Mediano plazo

- Generar ciudades, hunts, cuevas e islas pequeñas con calidad jugable repetible.
- Completar la simulación de rutas, spawns, zonas seguras y conectividad vertical.
- Ampliar el ciclo de aprendizaje con QA automática y validación humana.
- Alcanzar comparación visual consistente entre Workspace y Canary/RME.

### Visión

Construir un editor OpenTibia moderno donde el usuario y la IA trabajen sobre el mismo mapa en tiempo real: diseñar, observar, corregir, validar y exportar sin abandonar las reglas reales del ecosistema RME.

## Principios del proyecto

- Solo código funcional respaldado por fuentes OpenTibia y la wiki del proyecto.
- Prohibido inventar IDs, flags, brushes o resultados de validación.
- Los mapas de referencia enseñan estilo y métricas; nunca se copia su geometría.
- Toda mutación importante debe ser transaccional y reversible.
- Toda propuesta de IA requiere aprobación humana; ningún bot ni automatización del juego.
- Las credenciales y datos personales no se almacenan en Git.
- Ningún archivo normal de Git puede alcanzar 95 MiB.
- Los builds antiguos se reemplazan al producir una nueva versión válida.

## Desarrollo y autor

RME Agente AI es creado y desarrollado por **Ricker72**.

- GitHub: [github.com/ricker72](https://github.com/ricker72)
- Portafolio: [ricker72.github.io](https://ricker72.github.io/)

En el portafolio se publicarán noticias del desarrollo, futuros parches, herramientas adicionales y avances de RME Workspace.

## Contribuciones

Antes de modificar código es obligatorio leer [AGENTS.md](AGENTS.md) y la [wiki técnica](docs/wiki/README.md). Toda contribución debe:

1. Identificar la fuente oficial que define el comportamiento.
2. Trabajar sobre la ruta de runtime activa.
3. Evitar datos inventados y motores duplicados.
4. Ejecutar validaciones reales del subsistema modificado.
5. Pasar los controles de secretos y tamaño antes de publicar.

```powershell
python scripts/secret_guard.py --tracked --history
python scripts/github_size_guard.py --tracked --history
```

## Aviso legal

- Tibia es una marca de CipSoft GmbH. RME Agente AI es un proyecto independiente para el ecosistema OpenTibia y no está afiliado ni respaldado por CipSoft.
- Este software no distribuye assets oficiales de Tibia: cada usuario aporta su propia copia local del cliente.
- Las funciones de IA son de **asistencia a la edición offline**: generan propuestas que un humano revisa y aprueba. No automatizan el juego ni interactúan con servicios en línea.

<div align="center">

**Diseñar, observar, corregir y exportar mapas OpenTibia con conocimiento real de RME. 🤖🗺️✨**

</div>
