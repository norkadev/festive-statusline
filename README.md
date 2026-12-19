# festive-statusline

Barra animada de cinco líneas para Claude Code. Requiere Python 3.7 o posterior y una terminal UTF-8 con color de 24 bits y símbolos de ancho ambiguo configurados a una celda. No requiere paquetes externos.

## Instalación

En Claude Code 2.1.275 o posterior, instala el plugin desde el marketplace y ejecuta `/festive-statusline:setup` para configurar `~/.claude/settings.json`.

```sh
/plugin install festive-statusline --marketplace norkadev/festive-statusline
```

## Activación local

Desde la carpeta que contiene el directorio del plugin, inicia Claude Code con este comando.

```sh
claude --plugin-dir ./festive-statusline
```

En la sesión escribe `/festive-statusline:setup`. El comando configura `~/.claude/settings.json` para todas tus sesiones. Si ya usas otra barra, guarda su configuración para poder restaurarla. Repite el comando si mueves el plugin. En Windows verifica que `python3 --version` abre un intérprete real. Si solo tienes `py -3`, pide a Claude que sustituya `python3` por `py -3` durante la configuración.

## Calendario local

| Fecha          | Tema                  |
| -------------- | --------------------- |
| 1 de enero     | ¡Feliz Año Nuevo! 🎆  |
| 6 de enero     | Feliz Día de Reyes 👑 |
| Todo diciembre | Feliz Navidad 🎄      |
| Resto del año  | Claude Code           |

El reloj avanza un fotograma cada 500 ms. Cada ejecución imprime una sola imagen. [Claude Code](https://claude.com) solicita una actualización cada segundo y también ante eventos de la sesión.

## Vista previa

Desde la raíz del plugin, en Bash o Zsh, prueba las cuatro fechas.

```sh
for day in 2026-12-25 2026-01-01 2026-01-06 2026-06-15; do
  echo '{"model":{"display_name":"Claude"},"cwd":"/demo"}' | FESTIVE_DATE="\$day" python3 src/main.py
done
```

En PowerShell, prueba una fecha y quita la variable al terminar.

```powershell
\$env:FESTIVE_DATE = '2026-12-25'
'{"cwd":"C:/demo"}' | python3 src/main.py
Remove-Item Env:FESTIVE_DATE
```

Si la fecha falta o es inválida, se usa la fecha local. Para desactivar la barra, restaura el valor anterior de `statusLine` o elimina esa clave del archivo de configuración.

## Licencia

[MIT](LICENSE)
