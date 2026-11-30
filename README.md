# Mi Rutina (Android)

App independiente con tu horario, alarmas que suenan con la app cerrada, checks diarios, calendario, registro de entrenos y gráficos de progreso. No necesita Notion, Google Calendar ni conexión a internet.

## Cómo se genera el .apk

GitHub lo compila solo cada vez que se sube un cambio a la rama `main` (pestaña **Actions**). Al terminar (unos 5–8 minutos) aparece en **Releases** una versión nueva con el archivo `MiRutina.apk`.

## Instalarla en el móvil

1. En el móvil, abre la página del repositorio → **Releases** → la última versión → descarga `MiRutina.apk`.
2. Ábrelo. Android pedirá permitir instalar apps de tu navegador: acepta.
3. Abre Mi Rutina y **permite las notificaciones** cuando lo pida. Las alarmas quedan programadas solas.
4. En Ajustes → Alarmas pulsa **Probar alarma**, bloquea el móvil y comprueba que suena a los 10 segundos.
5. Si tu móvil es Xiaomi, Samsung, Huawei u Oppo: Ajustes del móvil → Apps → Mi Rutina → Batería → **Sin restricciones**.

## Actualizar

Descarga e instala el `.apk` nuevo encima del anterior: se conservan tus datos (todas las versiones van firmadas con la misma clave, `keystore/debug.keystore`).

## Datos

Se guardan en el propio móvil. Haz copias desde Ajustes → Copia de seguridad (botón *Copiar mis datos*) y guárdalas donde quieras. Esa misma sección sirve para pasar los datos desde la versión web.

## Estructura

- `www/index.html` — la app completa (interfaz, datos, gráficos, alarmas).
- `capacitor.config.json` — configuración de Capacitor (contenedor nativo).
- `scripts/patch-android.sh` — iconos, permiso de alarmas exactas y pantalla de inicio.
- `resources/` — iconos generados con `scripts/make_icons.py`.
- `.github/workflows/build.yml` — compilación automática del `.apk`.

Para compilar en tu ordenador (Android Studio y JDK 21): `npm ci && npm run android:prepare && cd android && ./gradlew assembleDebug`.
