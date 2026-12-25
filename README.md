# QA Automation

Imágenes de las pruebas de mi [portafolio](https://martinrodrigogerez.github.io). Descargá la imagen del proyecto que quieras probar. No hace falta clonar el repositorio ni instalar las herramientas de testing.

## FakeStore API

Ejecuta 12 solicitudes y 29 validaciones con Newman. Necesitás Docker con contenedores Linux amd64 y conexión a Internet para acceder al sitio de demostración. El proceso termina con código 0 si pasan todas las pruebas.

```bash
curl -fL --retry 3 -o fakestore-qa-1.0.1.tar.gz https://github.com/martinrodrigogerez/qa-automation-images/releases/download/v1.0.1/fakestore-qa-1.0.1.tar.gz
docker load -i fakestore-qa-1.0.1.tar.gz
docker run --rm martinrodrigogerez/fakestore-qa:1.0.1
```

En Windows PowerShell usá `curl.exe` en lugar de `curl`.

## SauceDemo

Ejecuta 5 pruebas de inicio de sesión y compra con TestNG. Necesitás Docker con contenedores Linux amd64 y conexión a Internet para acceder al sitio de demostración. El proceso termina con código 0 si pasan todas las pruebas.

```bash
curl -fL --retry 3 -o saucedemo-qa-1.0.0.tar.gz https://github.com/martinrodrigogerez/qa-automation-images/releases/download/v1.0.0/saucedemo-qa-1.0.0.tar.gz
docker load -i saucedemo-qa-1.0.0.tar.gz
docker run --rm --shm-size=2g martinrodrigogerez/saucedemo-qa:1.0.0
```

En Windows PowerShell usá `curl.exe` en lugar de `curl`.

## OrangeHRM

Ejecuta 6 escenarios de Cucumber con 65 pasos, incluido el alta de un empleado de prueba. Necesitás Docker con contenedores Linux amd64 y conexión a Internet para acceder al sitio de demostración. El proceso termina con código 0 si pasan todas las pruebas.

```bash
curl -fL --retry 3 -o orangehrm-qa-1.0.0.tar.gz https://github.com/martinrodrigogerez/qa-automation-images/releases/download/v1.0.0/orangehrm-qa-1.0.0.tar.gz
docker load -i orangehrm-qa-1.0.0.tar.gz
docker run --rm --shm-size=2g martinrodrigogerez/orangehrm-qa:1.0.0
```

En Windows PowerShell usá `curl.exe` en lugar de `curl`.

## DemoBlaze

Ejecuta 17 pruebas con .NET 10, Reqnroll y NUnit. Necesitás Docker con contenedores Linux amd64 y conexión a Internet para acceder al sitio de demostración. El proceso termina con código 0 si pasan todas las pruebas.

```bash
curl -fL --retry 3 -o demoblaze-qa-1.0.1.tar.gz https://github.com/martinrodrigogerez/qa-automation-images/releases/download/v1.0.1/demoblaze-qa-1.0.1.tar.gz
docker load -i demoblaze-qa-1.0.1.tar.gz
docker run --rm --shm-size=2g martinrodrigogerez/demoblaze-qa:1.0.1
```

En Windows PowerShell usá `curl.exe` en lugar de `curl`.
