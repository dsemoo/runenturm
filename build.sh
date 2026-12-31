#!/bin/sh
# Baut alles zu einer einzigen index.html zusammen
cd "$(dirname "$0")" && npx esbuild src/main.js --bundle --minify --format=iife --target=es2021,safari15 --outfile=.build/app.js --log-level=warning "$@" && node -e '
const f=require("fs"),b=p=>f.readFileSync("node_modules/@fontsource/"+p).toString("base64"),art=(p,t)=>`data:image/${t};base64,`+f.readFileSync("src/art/"+p).toString("base64");
const css=f.readFileSync("src/style.css","utf8").replace("/*FONTS*/",[["Grenze","grenze-gotisch/files/grenze-gotisch-latin-600-normal.woff2",600],["Alegreya","alegreya-sans/files/alegreya-sans-latin-700-normal.woff2",700],["Alegreya","alegreya-sans/files/alegreya-sans-latin-800-normal.woff2",800]].map(([n,p,w])=>`@font-face{font-family:${n};font-weight:${w};font-display:block;src:url(data:font/woff2;base64,${b(p)})}`).join(""));
const js=f.readFileSync(".build/app.js","utf8").replace(/<\/script/g,"<\\/script");
f.writeFileSync("index.html",f.readFileSync("src/index.html","utf8").replace("/*CSS*/",()=>css).replace("/*BG*/",()=>art("bg.jpg","jpeg")).replace("/*MID*/",()=>art("mid.webp","webp")).replace("/*FG*/",()=>art("fg.webp","webp")).replace("/*JS*/",()=>js));console.log("index.html",(f.statSync("index.html").size/1024|0)+" KB")'
