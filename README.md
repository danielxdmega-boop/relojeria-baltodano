# Relojería Baltodano: agentes de IA

Este repositorio tiene el sistema de agentes de Relojería Baltodano: las reglas del negocio, los prompts de cada agente y los scripts que usan. Los agentes corren en la nube de Claude Code como tareas programadas. Todos leen este repo, así que **para cambiar cómo trabaja un agente se cambia el archivo aquí**, no el prompt de la tarea.

## Piezas

| Pieza | Dónde vive | Qué hace |
|---|---|---|
| Reglas del negocio | `CLAUDE.md`, `reglas/` | Precios, tono, qué se puede prometer. Todas las sesiones las cargan. |
| Base de datos | Sheet «Pedidos y audios desde el viernes» (ver `datos/hojas.md`) | La fuente de verdad de pedidos, la lista de Chris y los pagos. |
| Agente de operaciones | `agentes/operaciones.md` | Cada hora, de 8 a 20 y de lunes a sábado: revisa el Sheet (y WhatsApp si la compu está conectada) y avisa qué falta. |
| Agente de redes | `agentes/redes.md` | Métricas de TikTok, Instagram y Facebook en Metricool y plan de contenido. |
| Scripts | `scripts/` | Cálculo de precios y utilidades. |

## Cómo corre

```
Tarea programada (nube, cada hora)
   └─ sesión nueva con este repo
        ├─ lee CLAUDE.md + agentes/<agente>.md
        ├─ lee/escribe el Sheet (conector Claude Docs)
        ├─ lee Metricool (agente de redes)
        ├─ WhatsApp Web: solo si la compu de Daniel está conectada por Remote Control
        └─ notificación al celular con el resumen
```

## WhatsApp

WhatsApp Web vive en el Chrome de la compu de Daniel. Una sesión en la nube solo lo alcanza si esa compu está conectada por **Remote Control**: en la app de escritorio de Claude, Settings → Claude Code → Remote Control, con una carpeta compartida. Si la compu está apagada o desconectada, los agentes trabajan solo con el Sheet y lo dicen en el resumen.

## Fases

1. **Ahora**: repo, agente de operaciones (solo lectura y avisos) y agente de redes.
2. **Cuando la compu esté conectada**: operaciones lee los chats de WhatsApp y actualiza el Sheet.
3. **Después** (según la auditoría): CRM mayorista, entregas, cotizador JPEG, finanzas y dashboard.

## Tareas programadas (claude.ai/code/routines)

| Tarea | Horario (Costa Rica) | Archivo |
|---|---|---|
| Agente de operaciones | :07 de cada hora, 8–20, lun–sáb | `agentes/operaciones.md` |
| Agente de redes (ronda corta) | :37 de cada hora, 8–20, lun–sáb | `agentes/redes.md` |
| Agente de redes (ronda semanal) | domingo 17:23 | `agentes/redes.md` |

Cada ronda abre una sesión nueva, clona este repo y sigue sus archivos. Necesitan los conectores **Claude Docs** (Sheet) y **Metricool**, que se agregan en la página de cada tarea.
