#!/usr/bin/env bash
# Monta vídeo vertical 9:16 (1080x1920) a partir de cenas PNG + locução + legendas SRT. Grátis (FFmpeg).
# Uso: scripts/montar_video.sh <pasta_cenas> <duracao_por_cena_s> <audio.(wav|mp3)|silencio> <legendas.srt|nenhuma> <saida.mp4>
# As cenas são lidas em ordem alfabética (cena01.png, cena02.png...).
set -euo pipefail
CENAS="$1"; DUR="$2"; AUDIO="$3"; SRT="$4"; SAIDA="$5"
LISTA="$(mktemp)"
for f in "$CENAS"/*.png; do printf "file '%s'\nduration %s\n" "$(realpath "$f")" "$DUR" >> "$LISTA"; done
N=$(ls "$CENAS"/*.png | wc -l); TOTAL=$(awk "BEGIN{print $N*$DUR}")

VF="scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,format=yuv420p"
if [ "$SRT" != "nenhuma" ]; then
  VF="$VF,subtitles=$(realpath "$SRT"):force_style='FontName=DejaVu Sans,FontSize=14,Bold=1,Outline=2,MarginV=70'"
fi

if [ "$AUDIO" = "silencio" ]; then
  ffmpeg -y -loglevel error -f concat -safe 0 -i "$LISTA" -f lavfi -i anullsrc=r=48000:cl=stereo \
    -vf "$VF" -r 30 -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 128k -t "$TOTAL" "$SAIDA"
else
  ffmpeg -y -loglevel error -f concat -safe 0 -i "$LISTA" -i "$AUDIO" \
    -vf "$VF" -r 30 -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 160k -t "$TOTAL" "$SAIDA"
fi
rm -f "$LISTA"
echo "ok $SAIDA"
