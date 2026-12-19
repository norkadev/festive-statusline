---
description: Configura la barra festiva de Claude Code para el usuario actual.
---

Ejecuta estos pasos al recibir `/festive-statusline:setup`.

1. Resuelve la raíz de este plugin, `${CLAUDE_PLUGIN_ROOT}`, y comprueba que existe `src/main.py`. Verifica que `python3` funciona. En Unix y macOS asegura los permisos de ejecución con `chmod +x "${CLAUDE_PLUGIN_ROOT}/src/main.py"`.
2. Lee `~/.claude/settings.json`. Si falta, crea su directorio y parte de un objeto vacío. Si existe y contiene JSON inválido o la raíz no es un objeto, detente sin sobrescribirlo y explica el problema.
3. Fusiona esta plantilla con el objeto leído. Conserva las demás claves, incluso los campos adicionales de `statusLine` si ya es un objeto.

```json
{
  "statusLine": {
    "type": "command",
    "command": "python3 \"${CLAUDE_PLUGIN_ROOT}/src/main.py\"",
    "refreshInterval": 1
  }
}
```

4. Antes de guardar, sustituye el marcador de raíz por la ruta absoluta resuelta. Usa barras normales en Windows y escapa la ruta para el shell y JSON. No guardes un marcador sin resolver. Si no puedes identificar la ruta, detente e informa del error.
5. Prueba el comando con `{}` por stdin y comprueba que devuelve cinco líneas. Guarda el JSON fusionado en UTF-8, vuelve a leerlo y verifica que el resto de la configuración sigue intacto. Informa al usuario de la ruta configurada.
