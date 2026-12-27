#!/bin/bash
# Récupère les vidéos du Drive et les convertit dans v/. À lancer depuis outils/, après list.py. Nécessite ffmpeg.
mkdir -p vid
python3 -c "import json
for i,n in json.load(open('list.json'))['video']: print(i,n[4:8])" | while read -r id n; do
  curl -sSL -o "vid/$n.mov" "https://drive.usercontent.google.com/download?id=$id&export=download&confirm=t"
  ffmpeg -nostdin -v error -y -i "vid/$n.mov" -vf scale=960:540,format=yuv420p -c:v libx264 -preset fast -crf 26 -maxrate 820k -bufsize 1640k -c:a aac -b:a 96k -movflags +faststart "../v/$n.mp4"
  ffmpeg -nostdin -v error -y -ss 4 -i "vid/$n.mov" -frames:v 1 -vf scale=800:-1 -q:v 4 "../v/$n.jpg"
done
