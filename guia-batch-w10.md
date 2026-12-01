# Guía Rápida de Batch (`.bat`) para Windows 10 Pro

Referencia práctica para el parcial de Sistemas Operativos en `cmd.exe`.

---

## 1. Plantilla base recomendada

```bat
@echo off
setlocal EnableDelayedExpansion
chcp 65001 >nul
title Mi Script - Sistemas Operativos
color 0A

:menu
cls
echo ========================================
echo           MENU PRINCIPAL
echo ========================================
echo 1. Opcion 1
echo 2. Opcion 2
echo 0. Salir
echo ========================================
set /p "op=Seleccione una opcion: "

if "%op%"=="1" goto opcion1
if "%op%"=="2" goto opcion2
if "%op%"=="0" goto salir

echo Opcion no valida.
pause
goto menu

:opcion1
echo Ejecutando opcion 1...
pause
goto menu

:opcion2
echo Ejecutando opcion 2...
pause
goto menu

:salir
endlocal
exit /b 0
```

---

## 2. Comandos esenciales de sintaxis Batch

| Comando | Uso | Ejemplo |
| --- | --- | --- |
| `@echo off` | Oculta los comandos que se ejecutan | `@echo off` |
| `rem` o `::` | Comentarios (usa `rem` dentro de bloques `( ... )`) | `rem Esto es un comentario` |
| `set` | Define una variable de texto | `set "nombre=Juan"` |
| `set /p` | Pide un dato al usuario | `set /p "ruta=Ingrese ruta: "` |
| `set /a` | Operaciones aritméticas | `set /a suma=5+3` |
| `if` / `else` | Condicionales | `if exist "archivo.txt" (echo Existe) else (echo No existe)` |
| `for` | Bucles (`%i` en consola, `%%i` en `.bat`) | `for /L %%i in (1,1,5) do echo %%i` |
| `goto :etiqueta` | Salto a una etiqueta | `goto :menu` |
| `call :subrutina` | Llama a una subrutina y regresa con `exit /b` | `call :crear_log` |
| `errorlevel` | Código de salida del último comando (`0` = éxito) | `if errorlevel 1 echo Fallo` |
| `>` y `>>` | Redirección (sobrescribir / añadir al final) | `echo Hola >> log.txt` |
| `2>&1` | Redirige errores junto con la salida estándar | `dir C:\nada > out.txt 2>&1` |
| `>nul 2>&1` | Silencia completamente la salida y errores | `net session >nul 2>&1` |

### Ojo con `EnableDelayedExpansion`
Dentro de bloques `if (...)` o `for (...)`, `%var%` se evalúa **antes** de entrar al bloque. Si modificas la variable dentro del bloque, léela con `!var!` (activando previamente `setlocal EnableDelayedExpansion`).

---

## 3. Comandos típicos de Sistemas Operativos en Windows 10 Pro

### Archivos y directorios
- `md` / `mkdir "carpeta"` — Crear carpetas.
- `rd /s /q "carpeta"` — Eliminar carpetas y su contenido.
- `copy`, `xcopy /e /i /y`, `robocopy origen destino /e` — Copiar archivos/directorios (respaldos).
- `dir /b /s` — Listar archivos.
- `attrib +h +r archivo` — Cambiar atributos (oculto, solo lectura, sistema).
- `icacls "ruta" /grant Usuario:(OI)(CI)F` — Gestionar permisos NTFS.

### Usuarios y grupos locales (requiere Administrador)
- `net user` — Listar usuarios.
- `net user nombre clave /add` — Crear usuario local.
- `net user nombre /delete` — Eliminar usuario.
- `net localgroup Administradores nombre /add` — Agregar a un grupo.

### Procesos, servicios y tareas
- `tasklist` — Listar procesos activos.
- `taskkill /im notepad.exe /f` — Finalizar proceso por nombre (`/pid` por PID).
- `sc query` / `net start servicio` / `net stop servicio` — Consultar, iniciar o detener servicios.
- `schtasks /create ...` — Programar tareas.

### Red y sistema
- `ipconfig /all`, `ping -n 4 8.8.8.8`, `netstat -ano`, `tracert`, `nslookup` — Diagnóstico de red.
- `systeminfo`, `hostname`, `whoami`, `ver` — Información del sistema.
- `wmic` o `powershell -Command "..."` — Consultas avanzadas (disco, RAM, CPU).
- `shutdown /s /t 60` (apagar), `shutdown /r /t 0` (reiniciar), `shutdown /a` (cancelar).

### Verificar si el script se ejecuta como Administrador
```bat
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Ejecuta este script como Administrador.
    pause
    exit /b 1
)
```

---

## 4. Consejos clave para el parcial en VM (Windows 10 Pro)

1. **Snapshot antes de probar:** Si el script modifica usuarios, permisos, registro o servicios, toma un *snapshot* de la VM antes de ejecutar pruebas destructivas.
2. **Rutas con espacios:** Envuelve siempre rutas y variables entre comillas dobles (`"%ruta%"`).
3. **Permisos de Administrador:** Muchos comandos de SO (`net user`, `sc`, `netsh`, `icacls`) fallan sin elevación. Valídalo al inicio del `.bat`.
4. **Saltos de línea:** Guarda el `.bat` con finales de línea Windows (`CRLF`), no solo `LF`, porque `cmd.exe` puede fallar en etiquetas con `LF`.
5. **Logs con fecha y hora:** Si piden auditoría o registro, ten presente que `%date%` y `%time%` dependen del formato regional de Windows (en español suele tener `/` que no sirve para nombres de archivo; reemplázalos con `%date:/=-%`).
