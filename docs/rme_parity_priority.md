# Prioridad de paridad para SharpMapTracker vs RME

Este backlog ordena el trabajo por impacto real de paridad con `hampusborgos/rme/source`.
Las columnas extra apuntan al archivo local más probable a tocar, la dependencia previa
mínima y una estimación simple de esfuerzo:

- XS: horas
- S: 1-2 días
- M: varios días
- L: una semana o más

## P0 — Bloqueadores de paridad funcional

| Prioridad | Archivo RME | Estado actual | Archivo local exacto a tocar | Dependencia previa | Esfuerzo |
|---|---|---|---|---|---|
| P0 | `iomap_otbm.cpp` | falta | `SharpMapTracker/Share/MapShare.cs` | `Viewport/MapViewport.cs`, modelo de mapa estable | L |
| P0 | `iomap.cpp` | falta | `SharpMapTracker/Share/MapShare.cs` | `SharpMapTracker/Program.cs`, flujo de carga/guardado | L |
| P0 | `tile.cpp` | parcial | `SharpMapTracker/Viewport/MapOperations.cs` | `Viewport/Selection.cs`, `Viewport/CopyBuffer.cs` | L |
| P0 | `item.cpp` | falta | `SharpMapTracker/Brushes/BrushBase.cs` | catálogo de items/appearance estable | L |
| P0 | `items.cpp` | falta | `SharpMapTracker/Brushes/OfficialMaterials.cs` | carga de client data y catálogo oficial | L |
| P0 | `item_attributes.cpp` | parcial | `SharpMapTracker/ItemPropertiesEditor.cs` | `TilePropertiesEditor.cs`, `ClientResourceResolver.cs` | M |
| P0 | `complexitem.cpp` | falta | `SharpMapTracker/ItemPropertiesEditor.cs` | modelo de item y preservación de atributos | L |
| P0 | `map.cpp` | parcial | `SharpMapTracker/Viewport/MapViewport.cs` | `MapRenderer.cs`, `Selection.cs` | L |
| P0 | `editor.cpp` | falta | `SharpMapTracker/MainForm.cs` | `MapTabPage.cs`, `Commands/CommandRegistrar.cs` | L |
| P0 | `brush.cpp` | parcial | `SharpMapTracker/Brushes/BrushBase.cs` | `BrushRegistry.cs`, `CustomBrushCatalog.cs` | L |
| P0 | `ground_brush.cpp` | falta | `SharpMapTracker/Brushes/BrushBase.cs` | catálogo oficial de materiales | L |
| P0 | `wall_brush.cpp` | falta | `SharpMapTracker/Brushes/BrushBase.cs` | `BrushRegistry.cs`, reglas de vecinos | L |
| P0 | `doodad_brush.cpp` | falta | `SharpMapTracker/Brushes/BrushBase.cs` | selección/offsets de brush | M |
| P0 | `spawn_brush.cpp` | falta | `SharpMapTracker/Houses/SpawnXmlExporter.cs` | modelo de spawn editable | M |
| P0 | `house_brush.cpp` | falta | `SharpMapTracker/Houses/HouseManager.cs` | modelo de house y selección | M |
| P0 | `raw_brush.cpp` | falta | `SharpMapTracker/Brushes/BrushBase.cs` | pipeline de edición cruda | M |
| P0 | `eraser_brush.cpp` | falta | `SharpMapTracker/Viewport/MapOperations.cs` | mutación de stack y selección | M |

## P1 — Interacción del editor

| Prioridad | Archivo RME | Estado actual | Archivo local exacto a tocar | Dependencia previa | Esfuerzo |
|---|---|---|---|---|---|
| P1 | `selection.cpp` | cubierto | `SharpMapTracker/Viewport/Selection.cs` | `MapViewport.cs` | XS |
| P1 | `copybuffer.cpp` | cubierto | `SharpMapTracker/Viewport/CopyBuffer.cs` | `Selection.cs`, `MapOperations.cs` | XS |
| P1 | `map_display.cpp` | parcial | `SharpMapTracker/Viewport/MapViewport.cs` | `MapRenderer.cs` | L |
| P1 | `map_drawer.cpp` | parcial | `SharpMapTracker/Viewport/MapRenderer.cs` | `D3D11Renderer.cs`, `SpriteManager.cs` | L |
| P1 | `map_region.cpp` | falta | `SharpMapTracker/Viewport/MapViewport.cs` | caché de viewport y chunks | M |
| P1 | `map_window.cpp` | falta | `SharpMapTracker/MainForm.cs` | `MapTabPage.cs` | M |
| P1 | `map_tab.cpp` | parcial | `SharpMapTracker/MapTabPage.cs` | shell principal | S |
| P1 | `palette_window.cpp` | parcial | `SharpMapTracker/Viewport/PalettePanel.cs` | `BrushRegistry.cs` | M |
| P1 | `palette_brushlist.cpp` | parcial | `SharpMapTracker/Brushes/BrushRegistry.cs` | catálogo de brushes | M |
| P1 | `properties_window.cpp` | parcial | `SharpMapTracker/ItemPropertiesEditor.cs` | `TilePropertiesEditor.cs` | M |
| P1 | `browse_tile_window.cpp` | cubierto | `SharpMapTracker/BrowseTileWindow.cs` | `MapViewport.cs` | XS |
| P1 | `find_item_window.cpp` | parcial | `SharpMapTracker/FindItemDialog.cs` | índice de items y stack search | S |
| P1 | `replace_items_window.cpp` | parcial | `SharpMapTracker/ReplaceItemDialog.cs` | búsqueda/reemplazo de items | S |
| P1 | `actions_history_window.cpp` | cubierto | `SharpMapTracker/ActionsHistoryWindow.cs` | historial de comandos | XS |
| P1 | `minimap_window.cpp` | cubierto | `SharpMapTracker/MiniMap.cs` | `Viewport/MapViewport.cs` | XS |
| P1 | `positionctrl.cpp` | cubierto | `SharpMapTracker/PositionCtrl.cs` | `GoToPositionDialog.cs` | XS |
| P1 | `about_window.cpp` | falta | `SharpMapTracker/MainForm.cs` | branding/app metadata | XS |
| P1 | `welcome_dialog.cpp` | parcial | `SharpMapTracker/Branding/SplashForm.cs` | arranque de app | XS |
| P1 | `main_menubar.cpp` | parcial | `SharpMapTracker/MainForm.Designer.cs` | `Commands/CommandRegistrar.cs` | L |
| P1 | `main_toolbar.cpp` | parcial | `SharpMapTracker/MainForm.Designer.cs` | `Commands/CommandRegistrar.cs` | L |

## P2 — Catálogos, criaturas, casas y towns

| Prioridad | Archivo RME | Estado actual | Archivo local exacto a tocar | Dependencia previa | Esfuerzo |
|---|---|---|---|---|---|
| P2 | `creature.cpp` | falta | `SharpMapTracker/Creatures/CreatureAppearanceCatalog.cs` | catálogo oficial de apariencia | L |
| P2 | `creatures.cpp` | parcial | `SharpMapTracker/Creatures/CreatureAppearanceCatalog.cs` | `Viewport/IngameCreatureConfig.cs` | M |
| P2 | `creature_brush.cpp` | parcial | `SharpMapTracker/Brushes/CreatureData.cs` | catálogo de criaturas y brush registry | M |
| P2 | `palette_creature.cpp` | parcial | `SharpMapTracker/Viewport/PalettePanel.cs` | `CreatureAppearanceCatalog.cs` | M |
| P2 | `outfit.h` | parcial | `SharpMapTracker/Viewport/IngameCreatureConfig.cs` | `IngameCreatureState.cs` | M |
| P2 | `house.cpp` | parcial | `SharpMapTracker/Houses/HouseManager.cs` | `HouseEditDialog.cs` | M |
| P2 | `house_exit_brush.cpp` | falta | `SharpMapTracker/Houses/HouseManager.cs` | modelo de casa y spawn/exit | M |
| P2 | `palette_house.cpp` | falta | `SharpMapTracker/HouseEditDialog.cs` | `HouseManager.cs` | S |
| P2 | `town.cpp` | parcial | `SharpMapTracker/TownsDialog.cs` | `PositionCtrl.cs` | S |
| P2 | `waypoints.cpp` | falta | `SharpMapTracker/Planner/Core/PlannerBlueprint.cs` | modelo de waypoint persistente | M |
| P2 | `waypoint_brush.cpp` | falta | `SharpMapTracker/Brushes/BrushBase.cs` | soporte de waypoints | M |

## P3 — Render, sprites y cliente

| Prioridad | Archivo RME | Estado actual | Archivo local exacto a tocar | Dependencia previa | Esfuerzo |
|---|---|---|---|---|---|
| P3 | `graphics.cpp` | parcial | `SharpMapTracker/Viewport/D3D11Renderer.cs` | `D3D11TileBatcher.cs`, `SpriteManager.cs` | L |
| P3 | `sprites.h` / `pngfiles.cpp` | parcial | `SharpMapTracker/Viewport/SpriteManager.cs` | cliente y assets | L |
| P3 | `client_version.cpp` | parcial | `SharpMapTracker/ClientResourceResolver.cs` | `Constants.cs`, assets válidos | M |
| P3 | `light_drawer.cpp` | parcial | `SharpMapTracker/Viewport/GodModeSunlight.cs` | pipeline de render | M |
| P3 | `artprovider.cpp` | falta | `SharpMapTracker/Branding/SplashForm.cs` | recursos visuales y theme | S |
| P3 | `dcbutton.cpp` | falta | `SharpMapTracker/UI/LegacyXTheme.cs` | controles visuales propios | M |
| P3 | `dat_debug_view.cpp` | cubierto | `SharpMapTracker/DatDebugView.cs` | `ClientResourceResolver.cs` | XS |
| P3 | `templatemap76-74.cpp` | falta | `SharpMapTracker/AreaGen/Core/AreaGenGenerator.cs` | plantillas históricas | M |
| P3 | `templatemap81.cpp` | falta | `SharpMapTracker/AreaGen/Core/AreaGenGenerator.cs` | plantillas históricas | M |
| P3 | `templatemap854.cpp` | falta | `SharpMapTracker/AreaGen/Core/AreaGenGenerator.cs` | plantillas históricas | M |
| P3 | `templatemapclassic.cpp` | falta | `SharpMapTracker/AreaGen/Core/AreaGenGenerator.cs` | plantillas históricas | M |

## P4 — Red, live tools y extensibilidad

| Prioridad | Archivo RME | Estado actual | Archivo local exacto a tocar | Dependencia previa | Esfuerzo |
|---|---|---|---|---|---|
| P4 | `live_client.cpp` | parcial | `SharpMapTracker/Tracking/LiveMapTracker.cs` | protocolo live definido | L |
| P4 | `live_server.cpp` | parcial | `SharpMapTracker/Planner/PlannerLocalServer.cs` | protocolo live definido | L |
| P4 | `live_socket.cpp` | falta | `SharpMapTracker/Share/Connection.cs` | capa de socket/protocolo | L |
| P4 | `live_peer.cpp` | falta | `SharpMapTracker/Share/Connection.cs` | capa de peer/protocolo | L |
| P4 | `live_tab.cpp` | falta | `SharpMapTracker/MainForm.cs` | shell con pestaña live | M |
| P4 | `rme_net.cpp` | falta | `SharpMapTracker/Share/Connection.cs` | IPC/red estable | L |
| P4 | `process_com.cpp` | falta | `SharpMapTracker/Share/Connection.cs` | IPC de proceso | M |
| P4 | `extension.cpp` | parcial | `SharpMapTracker/Extensions/ExtensionsDialog.cs` | catálogo de extensiones | M |
| P4 | `extension_window.cpp` | parcial | `SharpMapTracker/Extensions/ExtensionsDialog.cs` | `BrushRegistry.cs` | S |
| P4 | `updater.cpp` | falta | `SharpMapTracker/Program.cs` | estrategia de update/deploy | M |

## Resumen corto

Si quieres maximizar paridad con el menor riesgo, el orden recomendado es:

1. `iomap_otbm.cpp`, `iomap.cpp`
2. `tile.cpp`, `item.cpp`, `items.cpp`, `item_attributes.cpp`, `complexitem.cpp`
3. `editor.cpp`, `map.cpp`, `brush.cpp` y brushes específicos
4. `map_display.cpp`, `map_drawer.cpp`, `palette_window.cpp`, `properties_window.cpp`
5. casas, criaturas, towns y waypoints
6. render/sprites/cliente
7. live, red y extensibilidad

## Observación importante

El proyecto local no parece un clon directo de RME, sino un editor/visor con planner,
generación y render propios. Por eso muchos archivos de RME no tienen equivalente
uno-a-uno; en esos casos el estado correcto sigue siendo `falta` o `parcial`.

