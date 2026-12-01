# Preparación Parcial de Sistemas Operativos (Batch en Windows 10 Pro)

Carpeta dedicada para preparar el parcial práctico de **Sistemas Operativos**, enfocado en el desarrollo de un script `.bat` en una **máquina virtual con Windows 10 Pro** que integra el diagnóstico de 7 grupos, la auditoría de 30 controles de seguridad y la entrega automática al servidor FTP del curso.

## Estructura del proyecto

```text
so-parcial-batch/
├── README.md                              # Documentación del proyecto
├── DEFENSA-HOST.md                        # Protección contra ejecución accidental en el host
├── guia-batch-w10.md                      # Chuleta rápida de Batch para Windows 10 Pro
├── referencias/                           # Copias seguras (.txt) de los insumos base
│   ├── Diagnostico_7_Grupos_Basico.bat.txt
│   ├── Auditoria_Windows10_30.bat.txt
│   └── Controles_Windows10_30.ps1.txt
├── src/
│   └── vm-guard-snippet.bat.txt           # Plantilla reutilizable de guardia anti-host
└── entrega/                               # Paquete listo para llevar a la VM Windows 10 Pro
    ├── Entrega_GR01_Cabarcas_VM.zip       # ZIP con el .bat y .ps1 listos para descomprimir en la VM
    ├── Parcial_SO_W10.bat.txt             # Copia inerte en el host (personalizada GR01 - Keiner Cabarcas)
    ├── Controles_Windows10_30_Aux.ps1.txt # Copia inerte en el host del auxiliar de 30 controles
    ├── 30_Puntos_Indexados.txt            # Los 30 puntos indexados listos para copiar y pegar
    ├── Aux_Preparar_y_Limpiar_VM.txt      # Comandos de activación y limpieza en la VM
    └── Explicación.txt                    # Explicación técnica, comandos del tablero y sustentación
```

## Seguridad en la máquina real (Host)

- `Parcial_SO_W10.bat` incluye la **Guardia Anti-Host activa por defecto** (`MODO_SOLO_VM=1` y `EXIGIR_BANDERA_VM=1`): si se ejecuta por accidente en tu PC real, aborta de inmediato antes de crear carpetas o subir nada al FTP.
- Consulta [DEFENSA-HOST.md](DEFENSA-HOST.md) para más detalles.

## Uso rápido en la VM Windows 10 Pro

1. Copia la carpeta `entrega/` a tu máquina virtual Windows 10 Pro.
2. En la VM, abre CMD como Administrador y ejecuta:
   ```cmd
   echo VM_AUTORIZADA > C:\SO_VM_OK.flag
   ```
3. Edita `GRUPO`, `APELLIDO` y `ESTUDIANTE` al inicio de `entrega/Parcial_SO_W10.bat`.
4. Ejecuta `Parcial_SO_W10.bat` como Administrador dentro de la VM.
