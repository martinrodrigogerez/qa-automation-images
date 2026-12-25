# QA Automation

Im?genes de las pruebas de mi [portafolio](https://martinrodrigogerez.github.io). Descarg? la imagen del proyecto que quieras probar. No hace falta clonar el repositorio ni instalar las herramientas de testing.

## FakeStore API

Ejecuta 12 solicitudes y 29 validaciones con Newman. Necesit?s Docker con contenedores Linux amd64 y conexi?n a Internet para acceder al sitio de demostraci?n. El proceso termina con c?digo 0 si pasan todas las pruebas.

```bash
curl -fL --retry 3 -o fakestore-qa-1.0.0.tar.gz https://github.com/martinrodrigogerez/qa-automation-images/releases/download/v1.0.0/fakestore-qa-1.0.0.tar.gz
docker load -i fakestore-qa-1.0.0.tar.gz
docker run --rm martinrodrigogerez/fakestore-qa:1.0.0
```

En Windows PowerShell us? `curl.exe` en lugar de `curl`.

## SauceDemo

Ejecuta 5 pruebas de inicio de sesi?n y compra con TestNG. Necesit?s Docker con contenedores Linux amd64 y conexi?n a Internet para acceder al sitio de demostraci?n. El proceso termina con c?digo 0 si pasan todas las pruebas.

```bash
curl -fL --retry 3 -o saucedemo-qa-1.0.0.tar.gz https://github.com/martinrodrigogerez/qa-automation-images/releases/download/v1.0.0/saucedemo-qa-1.0.0.tar.gz
docker load -i saucedemo-qa-1.0.0.tar.gz
docker run --rm --shm-size=2g martinrodrigogerez/saucedemo-qa:1.0.0
```

En Windows PowerShell us? `curl.exe` en lugar de `curl`.

## OrangeHRM

Ejecuta 6 escenarios de Cucumber con 65 pasos, incluido el alta de un empleado de prueba. Necesit?s Docker con contenedores Linux amd64 y conexi?n a Internet para acceder al sitio de demostraci?n. El proceso termina con c?digo 0 si pasan todas las pruebas.

```bash
curl -fL --retry 3 -o orangehrm-qa-1.0.0.tar.gz https://github.com/martinrodrigogerez/qa-automation-images/releases/download/v1.0.0/orangehrm-qa-1.0.0.tar.gz
docker load -i orangehrm-qa-1.0.0.tar.gz
docker run --rm --shm-size=2g martinrodrigogerez/orangehrm-qa:1.0.0
```

En Windows PowerShell us? `curl.exe` en lugar de `curl`.
