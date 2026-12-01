#!/usr/bin/env bash
# Ajusta el proyecto Android generado por Capacitor: iconos, permisos de alarma y pantalla de inicio.
set -euo pipefail
RES=android/app/src/main/res
MAN=android/app/src/main/AndroidManifest.xml
# Iconos propios (PNG); quitamos el icono adaptativo por defecto de Capacitor
cp -r resources/android/* "$RES"/
rm -rf "$RES/mipmap-anydpi-v26"
find "$RES" -name "ic_launcher_foreground.png" -delete || true
find "$RES" -name "ic_launcher_background.xml" -delete || true
# Alarmas exactas sin pedir permiso (app de alarmas, instalación directa)
grep -q "USE_EXACT_ALARM" "$MAN" || sed -i 's#</manifest>#    <uses-permission android:name="android.permission.USE_EXACT_ALARM" />\n</manifest>#' "$MAN"
# Pantalla de arranque en blanco en lugar del logo de Capacitor
for f in $(grep -rl "@drawable/splash" "$RES/values" || true); do sed -i 's#@drawable/splash#@android:color/white#g' "$f"; done
find "$RES" -name "splash.png" -delete || true
# Firma fija: siempre la misma clave (keystore/debug.keystore del repo), para poder actualizar sin desinstalar
cat >> android/app/build.gradle <<'GRADLE'

android {
    signingConfigs {
        fija {
            storeFile rootProject.file('../keystore/debug.keystore')
            storePassword 'android'
            keyAlias 'androiddebugkey'
            keyPassword 'android'
        }
    }
    buildTypes {
        debug { signingConfig signingConfigs.fija }
    }
}
GRADLE
echo "Proyecto Android ajustado."
