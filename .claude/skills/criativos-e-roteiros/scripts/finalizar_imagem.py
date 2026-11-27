#!/usr/bin/env python3
"""Finaliza uma imagem (ex.: gerada manualmente no ChatGPT) para os formatos de anúncio, aplicando texto.
Gratuito: Pillow (licença MIT-CMU), sem rede, sem API.

Uso:
  python finalizar_imagem.py ORIGINAL.png PASTA_FINAIS NOME --titulo "..." [--sub "..."] [--cta "..."]
         [--selo "Ad · Affiliate link"] [--foco 0.5,0.4] [--formatos 1x1,4x5,9x16]

- Recorta pelo ponto focal (x,y em 0..1) para 1080x1080, 1080x1350 e 1080x1920.
- Texto dentro das áreas seguras: no 9:16 evita ~14% do topo e ~20% da base (interface de Stories/Reels).
- Faixa escura atrás do texto para legibilidade no celular.
- Grava NOME_<formato>.png e um NOME_ficha.txt com origem e parâmetros (para o registro de cada peça).
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FORMATOS = {"1x1": (1080, 1080), "4x5": (1080, 1350), "9x16": (1080, 1920)}
SEGURO = {"1x1": (0.06, 0.06), "4x5": (0.06, 0.06), "9x16": (0.14, 0.20)}  # (topo, base)
FONTES = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]


def fonte(tam, negrito=True):
    for caminho in (FONTES if negrito else FONTES[::-1]):
        if Path(caminho).exists():
            return ImageFont.truetype(caminho, tam)
    return ImageFont.load_default()


def recorta(img, w, h, foco):
    escala = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * escala), round(img.height * escala)), Image.LANCZOS)
    fx, fy = foco
    x = min(max(int(img.width * fx - w / 2), 0), img.width - w)
    y = min(max(int(img.height * fy - h / 2), 0), img.height - h)
    return img.crop((x, y, x + w, y + h))


def quebra(draw, texto, fnt, largura):
    linhas, atual = [], ""
    for p in texto.split():
        teste = (atual + " " + p).strip()
        if draw.textlength(teste, font=fnt) <= largura:
            atual = teste
        else:
            linhas.append(atual)
            atual = p
    return linhas + ([atual] if atual else [])


def compoe(img, fmt, a):
    w, h = img.size
    topo, base = SEGURO[fmt]
    margem = int(w * 0.07)
    d = ImageDraw.Draw(img, "RGBA")
    blocos = []
    ft, fs, fc = fonte(int(w * 0.075)), fonte(int(w * 0.042), False), fonte(int(w * 0.045))
    for texto, fnt in ((a.titulo, ft), (a.sub, fs)):
        if texto:
            blocos.append((quebra(d, texto, fnt, w - 2 * margem), fnt))
    alt_txt = sum(len(l) * int(f.size * 1.2) for l, f in blocos) + (int(w * 0.13) if a.cta else 0)
    y0 = int(h * (1 - base)) - alt_txt - int(w * 0.05)
    y0 = max(y0, int(h * topo))
    d.rectangle([0, y0 - int(w * 0.04), w, int(h * (1 - base)) + int(w * 0.02)], fill=(0, 0, 0, 150))
    y = y0
    for linhas, fnt in blocos:
        for l in linhas:
            d.text((margem, y), l, font=fnt, fill=(255, 255, 255, 255))
            y += int(fnt.size * 1.2)
    if a.cta:
        y += int(w * 0.02)
        tw = d.textlength(a.cta, font=fc)
        d.rounded_rectangle([margem, y, margem + tw + 2 * int(w * 0.04), y + int(w * 0.09)], radius=int(w * 0.02),
                            fill=(217, 164, 65, 255))
        d.text((margem + int(w * 0.04), y + int(w * 0.018)), a.cta, font=fc, fill=(20, 20, 20, 255))
    if a.selo:
        fsel = fonte(int(w * 0.026), False)
        d.text((margem, int(h * topo)), a.selo, font=fsel, fill=(255, 255, 255, 230))
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("original")
    ap.add_argument("pasta")
    ap.add_argument("nome")
    ap.add_argument("--titulo", required=True)
    ap.add_argument("--sub", default="")
    ap.add_argument("--cta", default="")
    ap.add_argument("--selo", default="")
    ap.add_argument("--foco", default="0.5,0.45")
    ap.add_argument("--formatos", default="1x1,4x5,9x16")
    a = ap.parse_args()
    foco = tuple(float(v) for v in a.foco.split(","))
    Path(a.pasta).mkdir(parents=True, exist_ok=True)
    base = Image.open(a.original).convert("RGB")
    saidas = []
    for fmt in a.formatos.split(","):
        img = compoe(recorta(base, *FORMATOS[fmt], foco), fmt, a)
        caminho = Path(a.pasta) / f"{a.nome}_{fmt}.png"
        img.save(caminho, optimize=True)
        saidas.append(str(caminho))
        print("ok", caminho, img.size)
    Path(a.pasta, f"{a.nome}_ficha.txt").write_text(
        f"origem: {a.original}\ntitulo: {a.titulo}\nsub: {a.sub}\ncta: {a.cta}\nselo: {a.selo}\nfoco: {a.foco}\n"
        f"arquivos: {', '.join(saidas)}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
