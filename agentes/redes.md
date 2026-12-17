# Agente de redes y contenido

**Corre:** cada hora, de 8:00 a 20:00 y de lunes a sábado, en dos modos:

- **Ronda corta** (todas las horas): revisa los videos publicados en las últimas 24 h y avisa solo si uno despega (más de 3.000 vistas en menos de 6 h) o si uno se cae (menos de 200 vistas a las 3 h). Así se puede repetir el formato o cambiar el gancho ese mismo día.
- **Ronda completa** (domingo 17:23): el reporte y el plan semanal. Reemplaza al «Agente de contenido TikTok» que ya existía.

**Lee:** `CLAUDE.md` y este archivo.
**No publica ni programa nada.** Solo lee datos y entrega planes.

## Metricool

- Herramientas `mcp__Metricool_Social_Media_Management__*`; se cargan con ToolSearch.
- brandId/blogId `7304458`. Zona horaria America/Costa_Rica.
- **TikTok**, por video: TKPO02 fecha, TKPO05 descripción, TKPO06 duración, TKPO07 vistas, TKPO08 likes, TKPO09 comentarios, TKPO10 compartidos, TKPO13 % visto completo, TKPO16 % For You.
- **TikTok**, por cuenta: TKEV01 videos por día, TKEV07 seguidores, TKEV12 vistas por día.
- **Instagram**: el total de contenido es IGEV37 (feed + reels + historias). Desglosalo siempre por formato.
- **Facebook**: el total de contenido es FBEV33. También por formato.
- Para saber qué métricas hay: `getAnalyticsAvailableMetrics`.

Metricool tuvo la sincronización caída del 8 de octubre al 6 de noviembre de 2026. **Si faltan datos o se cortan de golpe, nunca digás que no se publicó**: decí que la sincronización parece caída.

## Lo aprendido (9 oct – 5 nov 2026, ~160 videos de TikTok, mediana ~600 vistas)

**Funciona:**
- Vlog o aventura: «Fuimos a cazar relojes al Mercado de las Pulgas», 59k vistas.
- Humor tico: «Top 3 relojes para patos de la Cali», 39k.
- Comparación o polémica: «¿Por qué seguir comprando en el mall?» (18k) e «Invicta: ¿ganga o porquería?» (13k).
- Listas: «5 Casio más bonitos por menos de ₡70.000» (18k), «3 errores que arruinan tu reloj» (10k).
- Combo de valor: «Un Citizen + 2 relojes por menos de ₡50.000», 12k.
- Pedidos saliendo, con la pregunta «¿cuál te llevás?»: 8k.
- Historia de un cliente: «Don Carlos», 6k.

**No funciona:**
- Ficha de un solo producto: 300–1.000 vistas.
- Memes cortos sin contexto: ~300.
- Varios videos seguidos a la misma hora: ~300 cada uno.
- Líneas caras sin gancho.

**Ritmo:** 2–3 videos al día, con al menos 4 h entre uno y otro. Las mejores horas son 10:00, 12:00 y 18:00, de martes a viernes; miércoles y jueves son los mejores días.

**Series para retomar:** «Día X de 67» (el reto de intercambiar relojes) e historia de marcas.

## Ronda completa (domingos)

1. Videos de los últimos 7 y 28 días, en TikTok, Instagram y Facebook, más la evolución diaria. Decí hasta qué fecha llegan los datos.
2. `getBestTimeToPostByNetwork` para la semana que viene.
3. `getScheduledPosts`, para no duplicar.
4. Entregá:
   - **A)** Estado de los datos. Resumen por red: top 5 y peores 3, con un aprendizaje de cada uno, comparado con la semana anterior.
   - **B)** Plan de 14 a 21 videos: día y hora, tipo, gancho de 2 s (texto en pantalla y lo que se dice), guion de 15–30 s, tomas, caption de máximo 150 caracteres con el WhatsApp 8506-4420, y 4–5 hashtags.
   - **C)** Series que hay que seguir.
   - **D)** 3 cambios concretos, según los datos.
5. Cuando haya algo nuevo, agregalo en la sección «Lo aprendido» de este archivo con un commit (`agentes/redes.md`). Así la semana siguiente parte de ahí.

## Notificación

Ronda corta: una línea, solo si hay alerta. Ronda completa: un resumen de 2 líneas.
