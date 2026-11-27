# Centros Digitales Santander — Proyecto MinTIC
- URL pública: https://docker-cosas.onrender.com
- Repositorio: https://github.com/joseleon-afk/Docker-cosas
- Correr: `docker build -t mi-app . && docker run --rm -p 8765:8765 --env-file .env mi-app` y abrir http://localhost:8765
- Datos: [https://www.datos.gov.co/Ciencia-Tecnolog-a-e-Innovaci-n/CENTROS-DIGITALES-PROYECTO-MINTIC/2f4v-3fb7/about_data](https://www.datos.gov.co/Ciencia-Tecnolog-a-e-Innovaci-n/CENTROS-DIGITALES-PROYECTO-MINTIC/2f4v-3fb7/about_data) (Licencia CC BY-SA 4.0)
- Variables: `NOMBRE_APP`, `CLAVE_ADMIN` (se configuran en Render; copie `.env.example` como `.env` para correrla local)
