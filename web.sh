#!/bin/sh
# Web-App-Version für eigenes Hosting nach web/ (erst build.sh)
cd "$(dirname "$0")" && ./build.sh && rm -rf web/fig && mkdir -p web && cp -r src/fig web/fig && sed 's|<meta name="theme-color"|<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><link rel="apple-touch-icon" href="icon.png"><link rel="manifest" href="app.webmanifest"><meta name="theme-color"|' index.html > web/index.html
echo '{"name":"Rune Tower","short_name":"Rune Tower","display":"fullscreen","orientation":"landscape","background_color":"#0d0b14","theme_color":"#0d0b14","start_url":".","icons":[{"src":"icon.png","sizes":"512x512","type":"image/png"}]}' > web/app.webmanifest
