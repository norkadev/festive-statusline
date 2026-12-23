# [![Festive Statusline para Claude Code — Navidad, Año Nuevo, San Valentín, 4 de mayo y Halloween](docs/banner-es.gif)](#calendario-y-animaciones)

[![Publicado en ClaudePluginHub](https://www.claudepluginhub.com/badge/norkadev-festive-statusline)](https://www.claudepluginhub.com/plugins/norkadev-festive-statusline?ref=badge)
[![GitHub Release](https://img.shields.io/github/v/release/norkadev/festive-statusline?color=2ea44f)](https://github.com/norkadev/festive-statusline/releases/latest)
[![MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Claude Code 2.1.275+](https://img.shields.io/badge/Claude_Code-2.1.275%2B-d97757)](https://code.claude.com/docs/en/plugins)
[![Python 3.7+](https://img.shields.io/badge/Python-3.7%2B-3776ab)](https://www.python.org/downloads/)
[![Invítame un café en Ko-fi](https://img.shields.io/badge/Inv%C3%ADtame_un_caf%C3%A9-FF5E5B?logo=kofi&logoColor=white)](https://ko-fi.com/norkadev)
[![Patrocíname en GitHub](https://img.shields.io/badge/Patroc%C3%ADname_en_GitHub-24292f?logo=githubsponsors&logoColor=EA4AAA)](https://github.com/sponsors/norkadev)

[English](README.md) · **Español**

Una barra animada de cinco líneas para Claude Code. Sigue el calendario local o elige tu animación favorita para todo el año. El modelo y la carpeta del proyecto permanecen visibles junto a la animación.

[Instalar](#instalación) · [Ver las 15 animaciones](#calendario-y-animaciones) · [Personalizar la barra](#preferencias)

## Instalación

Requiere Python 3.7 o posterior y una terminal UTF-8 con color de 24 bits y símbolos de ancho ambiguo configurados a una celda. No requiere paquetes externos.

En Claude Code 2.1.275 o posterior, instala el plugin desde el marketplace y ejecuta `/festive-statusline:setup` para configurar `~/.claude/settings.json`.

```sh
/plugin install festive-statusline --marketplace norkadev/festive-statusline
```

## Actualización desde el marketplace

En PowerShell u otra terminal, fuera de Claude Code, ejecuta estos comandos en orden.

```sh
claude plugin marketplace update festive-plugins
claude plugin update festive-statusline@festive-plugins
```

Después, dentro de Claude Code, ejecuta cada comando por separado.

```text
/reload-plugins
/festive-statusline:setup
```

El último paso actualiza la ruta de la barra en `~/.claude/settings.json` para que use la versión recién instalada.

## Activación local

Desde la carpeta que contiene el directorio del plugin, inicia Claude Code con este comando.

```sh
claude --plugin-dir ./festive-statusline
```

En la sesión escribe `/festive-statusline:setup`. El comando configura `~/.claude/settings.json` para todas tus sesiones. Si ya usas otra barra, guarda su configuración para poder restaurarla. Repite el comando si mueves el plugin.

## Preferencias

El comando de configuración detecta Python 3.7 o posterior en Windows, macOS y Linux. Para personalizar la barra, crea el archivo opcional `~/.claude/festive-statusline.json` en UTF-8. Si usas `CLAUDE_CONFIG_DIR`, guárdalo en ese directorio. No hace falta editar el plugin ni volver a ejecutar la configuración.

```json
{
  "language": "auto",
  "theme": "auto",
  "disabled": ["april_fools", "halloween"]
}
```

- **Idioma.** Usa `es` o `en` para elegir el idioma de los saludos. Con `auto`, una configuración regional en español muestra los saludos en español. El resto usa inglés.
- **Tema fijo.** Cambia `theme` a `"may_fourth"` para ver los sables todo el año. Un tema fijo tiene prioridad sobre el calendario y la lista de exclusiones. Usa `"default"` para mantener la onda o `"auto"` para seguir el calendario.
- **Festividades.** En modo automático, los temas de `disabled` se sustituyen por la onda. Quita un identificador para reactivarlo o usa `[]` para activar todas las fechas.

Los cambios se aplican al actualizarse la barra. Si el archivo falta o contiene JSON inválido, se usan los valores automáticos con todas las fechas activas. La barra procesa el modelo y la carpeta en local, sin enviarlos a ningún servidor.

## Calendario y animaciones

El plugin elige el tema según la fecha local. Los GIF muestran un ciclo completo de cada animación con el modelo y la carpeta de ejemplo.

| Fecha | Tema | Vista previa |
| --- | --- | --- |
| 1 de enero | Año Nuevo<br>`new_year` | ![Fuegos artificiales](docs/previews/new_year.gif) |
| 6 de enero | Día de Reyes<br>`epiphany` | ![Corona con joyas brillantes](docs/previews/epiphany.gif) |
| 14 de febrero | San Valentín<br>`valentine` | ![Corazón que late](docs/previews/valentine.gif) |
| 14 de marzo | Día de Pi<br>`pi_day` | ![Decimales de pi en movimiento](docs/previews/pi_day.gif) |
| 17 de marzo | San Patricio<br>`patrick` | ![Trébol con destellos](docs/previews/patrick.gif) |
| 1 de abril | April Fools<br>`april_fools` | ![Error de compilación simulado](docs/previews/april_fools.gif) |
| 22 de abril | Día de la Tierra<br>`earth` | ![Globo terráqueo en rotación](docs/previews/earth.gif) |
| 4 de mayo | May the Fourth be with you!<br>`may_fourth` | ![Sables de luz cruzados](docs/previews/may_fourth.gif) |
| 5 de mayo | Revenge of the Fifth<br>`may_fifth` | ![Rayos rojos](docs/previews/may_fifth.gif) |
| 13 de septiembre (12 en años bisiestos) | Día del Programador<br>`programmer` | ![Lluvia de código binario](docs/previews/programmer.gif) |
| 31 de octubre | Halloween<br>`halloween` | ![Calabaza que parpadea](docs/previews/halloween.gif) |
| 2 de noviembre | Día de Muertos<br>`dead` | ![Calavera con flores de colores](docs/previews/dead.gif) |
| 1 al 30 de diciembre | Navidad<br>`christmas` | ![Árbol con luces y nieve](docs/previews/christmas.gif) |
| 31 de diciembre | Nochevieja<br>`new_year_eve` | ![Cuenta regresiva de 10 a 0 en bucle](docs/previews/new_year_eve.gif) |
| Resto del año | Claude Code<br>`default` | ![Onda azul](docs/previews/default.gif) |

El reloj avanza un fotograma cada 500 ms. Cada ejecución imprime una sola imagen. [Claude Code](https://claude.com) solicita una actualización cada segundo y también ante eventos de la sesión.

## Vista previa local

Desde la raíz del repositorio, abre una terminal de al menos 90 columnas y 19 filas. En Windows ejecuta `python src/preview.py` y en macOS o Linux usa `python3 src/preview.py`. No necesitas Claude Code.

Los 15 temas rotan en cinco páginas cada 12 segundos. En Windows pulsa una tecla del 1 al 5 para fijar una página y 0 para reanudar la rotación. La columna derecha simula el recorte de espacios iniciales y se oculta en terminales estrechas. Pulsa Ctrl+C para salir. Para ver un fotograma fijo, añade su número, por ejemplo `python src/preview.py 3`.

Desde la raíz del plugin, en Bash o Zsh, prueba estas cinco fechas.

```sh
for day in 2026-12-25 2026-01-01 2026-01-06 2026-05-04 2026-06-15; do
  echo '{"model":{"display_name":"Claude"},"cwd":"/demo"}' | FESTIVE_DATE="$day" python3 src/main.py
done
```

En PowerShell, prueba una fecha y quita la variable al terminar.

```powershell
$env:FESTIVE_DATE = '2026-12-25'
'{"cwd":"C:/demo"}' | python3 src/main.py
Remove-Item Env:FESTIVE_DATE
```

Si la fecha falta o es inválida, se usa la fecha local. Para desactivar la barra, restaura el valor anterior de `statusLine` o elimina esa clave del archivo de configuración.

## Tres ejemplos de uso

El plugin funciona sin cuenta ni servicio propio. Guarda cada ejemplo por separado en el archivo de preferencias y espera a que se actualice la barra. También puedes probarlos con la entrada de ejemplo del 25 de diciembre.

| Preferencias | Resultado esperado |
| --- | --- |
| `{"language":"en","theme":"christmas"}` | Árbol con «Merry Christmas» en cualquier fecha |
| `{"language":"es","theme":"valentine"}` | Corazón animado con «Feliz San Valentín» |
| `{"theme":"auto","disabled":["christmas"]}` | Onda habitual en lugar del árbol el 25 de diciembre |

## Solución de problemas y soporte

- **¿Desapareció la barra al actualizar?** Ejecuta `/reload-plugins` y `/festive-statusline:setup` para actualizar la ruta. Si falta Python, instala Python 3.7 o posterior y reinicia la terminal antes de configurar.
- **¿Aparece otro saludo o festividad?** Comprueba la sintaxis del JSON, el identificador del tema, el idioma del sistema y `FESTIVE_DATE`. Un tema fijo tiene prioridad sobre la fecha.
- **¿Se desalinean los símbolos?** Prueba una fuente monoespaciada con los caracteres ambiguos a una celda y compara con la vista previa local.

Para consultas de uso o seguridad, contacta con [norkadev](https://github.com/norkadev) mediante [GitHub Issues](https://github.com/norkadev/festive-statusline/issues). Evita publicar secretos, rutas privadas o detalles de explotación. Para asuntos sensibles, solicita una conversación privada.

**Privacidad.** La barra lee el JSON de sesión por la entrada estándar para mostrar el modelo y el nombre de la carpeta. Consulta las preferencias, la fecha y el idioma locales. No registra datos de sesión, accede al historial de conversaciones ni envía telemetría. La configuración lee y actualiza los ajustes locales de Claude Code.

## ☕ Invítame un café

Todo empezó con un arbolito de Navidad y ya van 15 animaciones. ¿Qué se me ocurrirá con otro café? 🎄

[Invítame un café en Ko-fi](https://ko-fi.com/norkadev) o [apoya mi trabajo en GitHub Sponsors](https://github.com/sponsors/norkadev) con un aporte único o mensual.

## Licencia

[MIT](LICENSE)
