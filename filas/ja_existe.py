#!/usr/bin/env python3
"""Diz se uma foto ou um video ja existe na fila ou no site (mesmo conteudo, outro nome).
Uso: python3 filas/ja_existe.py <arquivo>   -> imprime "NOVO" ou "REPETIDO: <arquivo igual>"
Precisa de Pillow (pip install --break-system-packages pillow) e, para video, de ffmpeg/ffprobe."""
import os, sys, subprocess, tempfile
from PIL import Image
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTAS = [os.path.join(RAIZ, "public_html/assets/fila"), os.path.join(RAIZ, "site/assets/img"), os.path.join(RAIZ, "site/assets/video")]
VID = (".mp4", ".mov", ".m4v"); IMG = (".jpg", ".jpeg", ".png", ".webp")

def dhash(im, n=16):
    im = im.convert("L").resize((n + 1, n), Image.LANCZOS); p = list(im.tobytes())
    return [p[r * (n + 1) + c] > p[r * (n + 1) + c + 1] for r in range(n) for c in range(n)]

def quadro(video):
    t = tempfile.mktemp(suffix=".jpg")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-i", video, "-frames:v", "1", t], check=False)
    if not os.path.exists(t):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-frames:v", "1", t], check=False)
    return t

def dur(video):
    try:
        return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video], capture_output=True, text=True).stdout.strip())
    except Exception:
        return -1.0

def assinatura(f):
    e = os.path.splitext(f)[1].lower()
    if e in VID:
        q = quadro(f); h = dhash(Image.open(q)); os.remove(q); return ("v", h, dur(f))
    if e in IMG:
        return ("i", dhash(Image.open(f)), 0.0)
    return None

def main():
    alvo = sys.argv[1]; a = assinatura(alvo)
    if a is None: print("NOVO"); return
    for pasta in PASTAS:
        if not os.path.isdir(pasta): continue
        for nome in sorted(os.listdir(pasta)):
            f = os.path.join(pasta, nome)
            if os.path.abspath(f) == os.path.abspath(alvo): continue
            try: b = assinatura(f)
            except Exception: continue
            if b is None or b[0] != a[0]: continue
            dif = sum(x != y for x, y in zip(a[1], b[1]))
            if dif <= 12 and (a[0] == "i" or abs(a[2] - b[2]) <= 6):
                print("REPETIDO:", os.path.relpath(f, RAIZ)); return
    print("NOVO")

if __name__ == "__main__":
    main()
