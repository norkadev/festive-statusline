# festive-statusline

Barra animada de cinco líneas para Claude Code. Requiere Python 3.7 o posterior y una terminal UTF-8 con color de 24 bits y símbolos de ancho ambiguo configurados a una celda. No requiere paquetes externos.

[Ver las 15 animaciones](#calendario-y-animaciones)

## Instalación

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

En la sesión escribe `/festive-statusline:setup`. El comando configura `~/.claude/settings.json` para todas tus sesiones. Si ya usas otra barra, guarda su configuración para poder restaurarla. Repite el comando si mueves el plugin. En Windows verifica que `python3 --version` abre un intérprete real. Si solo tienes `py -3`, pide a Claude que sustituya `python3` por `py -3` durante la configuración.

## Calendario y animaciones

El plugin elige el tema según la fecha local. Los GIF muestran un ciclo completo de cada animación con el modelo y la carpeta de ejemplo.

| Fecha | Tema | Vista previa |
| --- | --- | --- |
| 1 de enero | Año Nuevo | ![Fuegos artificiales](docs/previews/new_year.gif) |
| 6 de enero | Día de Reyes | ![Corona con joyas brillantes](docs/previews/epiphany.gif) |
| 14 de febrero | San Valentín | ![Corazón que late](docs/previews/valentine.gif) |
| 14 de marzo | Día de Pi | ![Decimales de pi en movimiento](docs/previews/pi_day.gif) |
| 17 de marzo | San Patricio | ![Trébol con destellos](docs/previews/patrick.gif) |
| 1 de abril | April Fools | ![Error de compilación simulado](docs/previews/april_fools.gif) |
| 22 de abril | Día de la Tierra | ![Globo terráqueo en rotación](docs/previews/earth.gif) |
| 4 de mayo | May the Fourth be with you! | ![Sables de luz cruzados](docs/previews/may_fourth.gif) |
| 5 de mayo | Revenge of the Fifth | ![Rayos rojos](docs/previews/may_fifth.gif) |
| 13 de septiembre (12 en años bisiestos) | Día del Programador | ![Lluvia de código binario](docs/previews/programmer.gif) |
| 31 de octubre | Halloween | ![Calabaza que parpadea](docs/previews/halloween.gif) |
| 2 de noviembre | Día de Muertos | ![Calavera con flores de colores](docs/previews/dead.gif) |
| 1 al 30 de diciembre | Navidad | ![Árbol con luces y nieve](docs/previews/christmas.gif) |
| 31 de diciembre | Nochevieja | ![Cuenta regresiva de 10 a 0 en bucle](docs/previews/new_year_eve.gif) |
| Resto del año | Claude Code | ![Onda azul](docs/previews/default.gif) |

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

## Licencia

[MIT](LICENSE)
