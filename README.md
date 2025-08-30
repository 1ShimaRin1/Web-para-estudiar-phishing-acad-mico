# Proyecto de Simulación Académica de Phishing
Este proyecto fue desarrollado en el marco de la asignatura Hacking Ético (IEI-076), con fines exclusivamente educativos.
El objetivo es entender cómo funcionan los ataques de phishing, mediante una maqueta controlada, sin afectar a terceros ni usar marcas/servicios reales.

## Importante:

Este código no debe usarse en Internet ni contra personas reales.
Solo corre en entorno local de laboratorio.
No uses credenciales reales. Solo datos ficticios para pruebas.
## Funcionalidad
Página de login simulada (HTML).
Guarda localmente en SQLite los datos ingresados (usuario, “contraseña” de prueba y metadatos).
Muestra un panel (/dashboard) donde se listan los registros capturados.
## Instalación y ejecución
Clona el repositorio

Instala dependencias:

pip install flask
Ejecuta el servidor:

python app.py
