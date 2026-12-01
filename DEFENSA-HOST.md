# Defensa contra ejecución accidental de `.bat` en la máquina real (Host)

Como este proyecto involucra scripts `.bat` (incluyendo pruebas tipo *faux-malware* pensadas **exclusivamente** para una máquina virtual con Windows 10 Pro), aplicamos **3 capas de protección** para evitar cualquier ejecución accidental en tu equipo real.

---

## Capa 1: Extensión inerte en el Host (`.bat.txt`)

- Dentro de `referencias/` y mientras editamos en el equipo real, los archivos se guardan como **`.bat.txt`** (o `.bat.safe`).
- Al hacer doble clic por accidente, Windows solo abre el editor de texto y **nunca** ejecuta `cmd.exe`.
- Solo se renombran a `.bat` en la carpeta `entrega/` al momento de copiarlos hacia la VM (o mejor aún, se copian como `.bat.txt` y se renombran **dentro** de la VM).

---

## Capa 2: Kill-Switch / Guardia de VM dentro del `.bat`

Al inicio de cada script de prueba se incluye el bloque de [vm-guard-snippet.bat.txt](file:///c:/Users/Lenovo/Documents/antigravity/lucid-pascal/so-parcial-batch/src/vm-guard-snippet.bat.txt).

Este bloque exige **dos condiciones obligatorias** para continuar:

1. **Archivo bandera exclusivo de la VM:** debe existir `C:\SO_VM_OK.flag`.
   - En tu máquina real **nunca** crearás este archivo.
   - Dentro de tu VM con Windows 10 Pro, lo creas una sola vez ejecutando en CMD:
     ```cmd
     echo VM_AUTORIZADA > C:\SO_VM_OK.flag
     ```
2. **Verificación de hardware virtualizado:** consulta el fabricante/modelo del sistema (`VMware`, `VirtualBox`, `QEMU`, `KVM`, `Hyper-V`, `Virtual`, `Bochs`). Si no coincide, aborta con `exit /b 1`.

> **Nota para la entrega final:** Si el profesor va a ejecutar tu `.bat` en otra VM donde no exista `C:\SO_VM_OK.flag`, podemos dejar solo la detección automática de VM (o retirar la guardia en la versión final de entrega y mantenerla activa durante todo el desarrollo).

---

## Capa 3 (Opcional): Desactivar la ejecución por doble clic en tu máquina real

Si quieres que Windows en tu máquina real **abra los `.bat` en el Bloc de notas al hacer doble clic** (sin romper la ejecución manual desde consola), puedes ejecutar esto en CMD **como Administrador** (reversible en cualquier momento):

**Activar protección (doble clic abre Notepad):**
```cmd
reg add "HKCU\Software\Classes\batfile\shell\open\command" /ve /t REG_EXPAND_SZ /d "\"%SystemRoot%\System32\notepad.exe\" \"%1\"" /f
```

**Revertir al comportamiento normal de Windows:**
```cmd
reg delete "HKCU\Software\Classes\batfile\shell\open\command" /f
```

*(Este cambio NO se ha aplicado automáticamente; queda a tu elección ejecutarlo.)*
