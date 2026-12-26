# DemoBlaze · Ejecución con Docker

Las **17 pruebas automatizadas** verifican el inicio de sesión, la navegación, el catálogo, el carrito, la compra y el formulario de contacto.

### Requisitos previos

Necesitás conexión a Internet y Docker con contenedores Linux de 64 bits para procesadores Intel o AMD (amd64). La imagen incluye las herramientas de prueba. No necesitás clonar el proyecto ni iniciar sesión en GitHub.

- **Windows** — Seguí la [guía oficial de Docker Desktop](https://docs.docker.com/desktop/setup/install/windows-install/). Abrí Docker Desktop, seleccioná contenedores Linux y esperá a que termine de iniciar.
- **Linux** — Elegí tu distribución en la [guía oficial de Docker Engine](https://docs.docker.com/engine/install/). Iniciá el servicio según la guía y comprobá que tu usuario tenga [permisos para ejecutar Docker](https://docs.docker.com/engine/install/linux-postinstall/).

### 1. Descargar la imagen

[🐳 Descargar la imagen de DemoBlaze 1.0.1 desde GitHub Releases](https://github.com/martinrodrigogerez/qa-automation-images/releases/download/v1.0.1/demoblaze-qa-1.0.1.tar.gz)

Guardá `demoblaze-qa-1.0.1.tar.gz` en Descargas, sin descomprimirlo. Si elegís otra carpeta, abrí la terminal en esa ubicación y pasá al paso 3.

### 2. Abrir la carpeta de descarga

Elegí el comando según tu sistema y la terminal que uses.

**Windows · PowerShell**

```powershell
cd "$HOME\Downloads"
```

**Windows · Símbolo del sistema (CMD)**

```cmd
cd /d "%USERPROFILE%\Downloads"
```

**Linux · Terminal**

```bash
cd ~/Descargas
```

Si tu carpeta se llama Downloads, usá `cd ~/Downloads`.

### 3. Cargar la imagen en Docker

En la misma terminal, ejecutá este comando. Es igual en PowerShell, CMD y Linux.

```text
docker load -i demoblaze-qa-1.0.1.tar.gz
```

Esperá a que aparezca `Loaded image: martinrodrigogerez/demoblaze-qa:1.0.1`. Solo necesitás cargar la imagen una vez por versión.

### 4. Ejecutar las pruebas

```text
docker run --rm --shm-size=2g martinrodrigogerez/demoblaze-qa:1.0.1
```

Chromium se ejecuta en segundo plano para probar la tienda de demostración. Para repetir las pruebas, volvé a ejecutar únicamente el comando del paso 4. La opción `--rm` elimina el contenedor al finalizar y conserva la imagen.

### 5. Interpretar el resultado

El resumen aparece al final de la terminal. El resultado esperado es de **17 pruebas aprobadas**. Si aparece un fallo, revisá el nombre del caso y el mensaje de error. Un problema de conexión o un cambio en el sitio de demostración también puede afectar el resultado.
