[app]

# --- Informations application ---
title = Traducteur
package.name = traducteur
package.domain = com.example

# --- Sources ---
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,ttf
source.exclude_dirs = tests,bin,.buildozer
source.exclude_patterns = *.pyc,__pycache__/*,buildozer.spec

# --- Version ---
version = 1.0.0

# --- Dépendances Python ---
# requests tire automatiquement : certifi, charset-normalizer, idna, urllib3
requirements = python3,kivy,requests,urllib3,chardet,idna,certifi

# --- Configuration Android ---
android.permissions = INTERNET, ACCESS_NETWORK_STATE
android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.allow_backup = True

# Encodage & SSL (important pour requests + HTTPS LibreTranslate)
android.private_storage = True
android.release_artifact = apk

# --- Orientation & affichage ---
orientation = portrait
fullscreen = 0

# --- Icône & splash (décommentez si vous avez les fichiers) ---
# icon.filename = %(source.dir)s/assets/icon.png
# presplash.filename = %(source.dir)s/assets/splash.png

# --- Logs ---
log_level = 2
android.logcat_filters = *:S python:D

[buildozer]
log_level = 2
warn_on_root = 1
