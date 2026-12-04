# Pruebas de conectividad

## Infraestructura Docker

- Driver: bridge
- Red: red-fake-net
- Subred: 172.30.50.0/24
- Gateway: 172.30.50.1

## Pruebas realizadas

- Creación de la red virtual: correcta.
- Despliegue del servidor de prueba: correcto.
- Acceso HTTP desde localhost: correcto.
- Resolución DNS interna: correcta.
- Comunicación entre contenedores: correcta.
- Pérdida de paquetes: 0%.

## Pruebas pendientes

- Integración de los servicios definitivos.
- Validación de la red física de laboratorio.
- Comprobación del aislamiento del entorno.
