
# MASCHINE JAM Scripts para Ableton Live 9

Este proyecto contiene scripts en Python para integrar el controlador MASCHINE JAM con Ableton Live 9.

## Requisitos
- **Ableton Live 9** (imprescindible para utilizar estos scripts)
- Python 2.7 o 3.x (según la versión soportada por tu instalación de Ableton Live)
- MASCHINE JAM

## Instalación
1. Copia la carpeta de este proyecto en el directorio de scripts MIDI de Ableton Live. La ruta suele ser:
   - **Windows:** `C:\\ProgramData\\Ableton\\Live 9 Suite\\Resources\\MIDI Remote Scripts\\`
2. Reinicia Ableton Live.
3. En las preferencias de Ableton Live, selecciona "MASCHINE JAM" como superficie de control y asigna el script.

## Uso
Una vez instalado, el controlador MASCHINE JAM funcionará con las funcionalidades personalizadas definidas en estos scripts.

## Estructura del proyecto
- Scripts principales en Python para el manejo de modos, botones, escenas y parámetros.
- Carpeta `Stable/` para versiones estables de algunos módulos.
- Carpeta `utils/` para utilidades adicionales.


## Debugging remoto con remote_pdb.py

Este proyecto incluye `remote_pdb.py`, que permite hacer debug remoto usando telnet. Esto es útil para depurar scripts de Ableton Live.

### ¿Cómo usar remote_pdb?

1. **Agrega en tu código la siguiente línea donde quieras iniciar el debug:**
   ```python
   from remote_pdb import set_trace
   set_trace()
   ```
   Puedes pasar argumentos como `host` y `port` si lo necesitas, por ejemplo: `set_trace(host="127.0.0.1", port=4444)`

2. **Ejecuta Ableton Live y reproduce el flujo que activa el debug.**

3. **Conéctate vía telnet al puerto indicado:**
   - Abre una terminal y ejecuta:
     ```sh
     telnet 127.0.0.1 4444
     ```
   - Si no especificaste puerto, se usará uno aleatorio y se mostrará en la consola de Ableton Live.

4. **Usa los comandos estándar de pdb** para inspeccionar variables, avanzar paso a paso, etc.

5. **Para salir del debug**, usa el comando `quit` en la sesión telnet.

> Nota: Si tienes problemas de conexión, revisa firewalls o permisos de red en tu sistema.

---

Si tienes dudas o sugerencias, abre un issue o contacta al autor.

## RoadMap

- seleccionar varios mute o varios solo (DONE)
- Cambiar el color de los grupos de white a el color que se tenga el track (DONE)
- Cuando este en modo pat length si presiono la rueda de browser generar accion recortar clip
- Verificar bug de drum step pad, cuando este presionando lock para hacer cache de una nota, si la nota ya ha sido seleccioanda, entocnes deseleccionarla
- Cambiar button browser, para que permita navegar en el browser de ableton y enviar las funciones actuales a aglun otra acción o boton
- Cuando el jogwhell este en modo grupo cuando se presione permita ingresar un valor numerico positivo o negativo apretando cierta combinación de teclas
    en sintesis el objetivo es poder pasar la necesidad de dejar el fadder de volumen en un numero entero
- Mejorar la navegación entre devices???
- Cuando se seleccione shift y trackbutton y sea un group abrir/cerrar el track group
- Cuando se lance una nueva scene, no se van a quitar los que ya se estan reproducioendo antes (pensar)
- Clear + seleccionar nota de drum pad = limpiar todo el grid
