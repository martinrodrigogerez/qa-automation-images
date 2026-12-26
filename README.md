# QA Automation

[Portafolio de Martín Gerez](https://martinrodrigogerez.github.io/). Elegí un proyecto para descargar su imagen y ejecutar las pruebas en tu equipo.

[SauceDemo](#saucedemo) · [OrangeHRM](#orangehrm) · [DemoBlaze](#demoblaze) · [FakeStore API](#fakestore-api)

## SauceDemo

La ejecución incluye **5 casos de prueba automatizados** que verifican el inicio de sesión, el manejo de credenciales incorrectas y el proceso de compra.

### Requisitos previos

Necesitás conexión a Internet y Docker con contenedores Linux de 64 bits para procesadores Intel o AMD (amd64). La imagen incluye las herramientas de prueba. No necesitás clonar el proyecto ni iniciar sesión en GitHub.

- **Windows** — Seguí la [guía oficial de Docker Desktop](https://docs.docker.com/desktop/setup/install/windows-install/). Abrí Docker Desktop, seleccioná contenedores Linux y esperá a que termine de iniciar.
- **Linux** — Elegí tu distribución en la [guía oficial de Docker Engine](https://docs.docker.com/engine/install/). Iniciá el servicio según la guía y comprobá que tu usuario tenga [permisos para ejecutar Docker](https://docs.docker.com/engine/install/linux-postinstall/).

### 1. Descargar la imagen

[🐳 Descargar la imagen de SauceDemo 1.0.0 desde GitHub Releases](https://github.com/martinrodrigogerez/qa-automation-images/releases/download/v1.0.0/saucedemo-qa-1.0.0.tar.gz)

Guardá `saucedemo-qa-1.0.0.tar.gz` en Descargas, sin descomprimirlo. Si elegís otra carpeta, abrí la terminal en esa ubicación y pasá al paso 3.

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
docker load -i saucedemo-qa-1.0.0.tar.gz
```

Esperá a que aparezca `Loaded image: martinrodrigogerez/saucedemo-qa:1.0.0`. Solo necesitás cargar la imagen una vez por versión.

### 4. Ejecutar las pruebas

```text
docker run --rm --shm-size=2g martinrodrigogerez/saucedemo-qa:1.0.0
```

Chromium se ejecuta en segundo plano para probar el inicio de sesión y la compra. Para repetir las pruebas, volvé a ejecutar únicamente el comando del paso 4. La opción `--rm` elimina el contenedor al finalizar y conserva la imagen.

### 5. Interpretar el resultado

El resumen aparece al final de la terminal. El resultado esperado es de **5 pruebas aprobadas, sin fallos ni omisiones**. Si aparece un fallo, revisá el nombre del caso y el mensaje de error. Un problema de conexión o un cambio en el sitio de demostración también puede afectar el resultado.

## OrangeHRM

Los **6 escenarios de Cucumber** verifican el inicio de sesión, la navegación y el alta de un empleado de prueba en el sitio de demostración.

### Requisitos previos

Necesitás conexión a Internet y Docker con contenedores Linux de 64 bits para procesadores Intel o AMD (amd64). La imagen incluye las herramientas de prueba. No necesitás clonar el proyecto ni iniciar sesión en GitHub.

- **Windows** — Seguí la [guía oficial de Docker Desktop](https://docs.docker.com/desktop/setup/install/windows-install/). Abrí Docker Desktop, seleccioná contenedores Linux y esperá a que termine de iniciar.
- **Linux** — Elegí tu distribución en la [guía oficial de Docker Engine](https://docs.docker.com/engine/install/). Iniciá el servicio según la guía y comprobá que tu usuario tenga [permisos para ejecutar Docker](https://docs.docker.com/engine/install/linux-postinstall/).

### 1. Descargar la imagen

[🐳 Descargar la imagen de OrangeHRM 1.0.0 desde GitHub Releases](https://github.com/martinrodrigogerez/qa-automation-images/releases/download/v1.0.0/orangehrm-qa-1.0.0.tar.gz)

Guardá `orangehrm-qa-1.0.0.tar.gz` en Descargas, sin descomprimirlo. Si elegís otra carpeta, abrí la terminal en esa ubicación y pasá al paso 3.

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
docker load -i orangehrm-qa-1.0.0.tar.gz
```

Esperá a que aparezca `Loaded image: martinrodrigogerez/orangehrm-qa:1.0.0`. Solo necesitás cargar la imagen una vez por versión.

### 4. Ejecutar las pruebas

```text
docker run --rm --shm-size=2g martinrodrigogerez/orangehrm-qa:1.0.0
```

Chromium se ejecuta en segundo plano y crea un empleado ficticio en el sitio de demostración. Para repetir las pruebas, volvé a ejecutar únicamente el comando del paso 4. La opción `--rm` elimina el contenedor al finalizar y conserva la imagen.

### 5. Interpretar el resultado

El resumen aparece al final de la terminal. El resultado esperado es de **6 escenarios y 65 pasos aprobados**. Si aparece un fallo, revisá el nombre del caso y el mensaje de error. Un problema de conexión o un cambio en el sitio de demostración también puede afectar el resultado.

## DemoBlaze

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

## FakeStore API

La colección realiza **12 solicitudes y 29 validaciones** para comprobar las respuestas de la API al consultar y modificar productos, usuarios y carritos.

### Requisitos previos

Necesitás conexión a Internet y Docker con contenedores Linux de 64 bits para procesadores Intel o AMD (amd64). La imagen incluye las herramientas de prueba. No necesitás clonar el proyecto ni iniciar sesión en GitHub.

- **Windows** — Seguí la [guía oficial de Docker Desktop](https://docs.docker.com/desktop/setup/install/windows-install/). Abrí Docker Desktop, seleccioná contenedores Linux y esperá a que termine de iniciar.
- **Linux** — Elegí tu distribución en la [guía oficial de Docker Engine](https://docs.docker.com/engine/install/). Iniciá el servicio según la guía y comprobá que tu usuario tenga [permisos para ejecutar Docker](https://docs.docker.com/engine/install/linux-postinstall/).

### 1. Descargar la imagen

[🐳 Descargar la imagen de FakeStore API 1.0.1 desde GitHub Releases](https://github.com/martinrodrigogerez/qa-automation-images/releases/download/v1.0.1/fakestore-qa-1.0.1.tar.gz)

Guardá `fakestore-qa-1.0.1.tar.gz` en Descargas, sin descomprimirlo. Si elegís otra carpeta, abrí la terminal en esa ubicación y pasá al paso 3.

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
docker load -i fakestore-qa-1.0.1.tar.gz
```

Esperá a que aparezca `Loaded image: martinrodrigogerez/fakestore-qa:1.0.1`. Solo necesitás cargar la imagen una vez por versión.

### 4. Ejecutar las pruebas

```text
docker run --rm martinrodrigogerez/fakestore-qa:1.0.1
```

Newman envía solicitudes a la API de demostración sin abrir un navegador. Para repetir las pruebas, volvé a ejecutar únicamente el comando del paso 4. La opción `--rm` elimina el contenedor al finalizar y conserva la imagen.

### 5. Interpretar el resultado

El resumen aparece al final de la terminal. El resultado esperado es de **12 solicitudes y 29 validaciones, con cero fallos en la columna «failed»**. Si aparece un fallo, revisá el nombre del caso y el mensaje de error. Un problema de conexión o un cambio en el sitio de demostración también puede afectar el resultado.
