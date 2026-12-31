#!/usr/bin/env python3
"""Convierte un flyer/imagen en reel 9:16 de Dímelo Cegarra TV.

Uso:  python3 imagen_a_video.py FLYER.jpg SALIDA.mp4 [segundos=18]

Regla nueva (30 dic 2026): movimiento desde el primer segundo, nada de imagen quieta;
acercamiento suave (máx. 7 %), fondo desenfocado detrás, canción a 0.7, y al final el cierre oficial.
Se ejecuta desde la carpeta raíz del repositorio (usa marca/...).
"""
import sys, subprocess, os, cv2, numpy as np

src, out = sys.argv[1], sys.argv[2]
dur = float(sys.argv[3]) if len(sys.argv) > 3 else 18.0
W, H, FPS = 1080, 1920, 30
base = os.path.dirname(os.path.abspath(__file__))
musica = os.path.join(base, "..", "musica", "Cancion_Dimelo_Cegarra_TV.mp3")
cierre = os.path.join(base, "..", "cierre", "Cierre_Oficial_Vertical_9x16.mp4")

img = cv2.imread(src)
h, w = img.shape[:2]
s = min(W / w, H / h)
fg = cv2.resize(img, (int(w * s), int(h * s)), interpolation=cv2.INTER_LANCZOS4)
bs = max(W / w, H / h)
bg = cv2.resize(img, (int(w * bs) + 2, int(h * bs) + 2))
y0, x0 = (bg.shape[0] - H) // 2, (bg.shape[1] - W) // 2
bg = bg[y0:y0 + H, x0:x0 + W]
bg = cv2.GaussianBlur(cv2.resize(bg, (W // 4, H // 4)), (0, 0), 6)
bg = (cv2.resize(bg, (W, H)) * 0.55).astype(np.uint8)

tmp = out + ".tmp.mp4"
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
                      "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", musica,
                      "-filter_complex", f"[1:a]volume=0.7,afade=t=out:st={dur-1.5}:d=1.5[a]",
                      "-map", "0:v", "-map", "[a]", "-t", str(dur), "-c:v", "libx264",
                      "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                      "-c:a", "aac", "-ar", "48000", "-ac", "2", tmp], stdin=subprocess.PIPE)
for i in range(int(dur * FPS)):
    t = i / FPS
    k = min(1, t / dur)
    z = 1 + 0.07 * (k * k * (3 - 2 * k))
    fw, fh = int(fg.shape[1] * z), int(fg.shape[0] * z)
    f = cv2.resize(fg, (fw, fh), interpolation=cv2.INTER_LINEAR)
    frame = bg.copy()
    fx, fy = (W - fw) // 2, (H - fh) // 2
    sx, sy = max(0, -fx), max(0, -fy)
    dx, dy = max(0, fx), max(0, fy)
    cw, ch = min(fw - sx, W - dx), min(fh - sy, H - dy)
    frame[dy:dy + ch, dx:dx + cw] = f[sy:sy + ch, sx:sx + cw]
    p.stdin.write(frame.tobytes())
p.stdin.close(); p.wait()

lst = out + ".txt"
open(lst, "w").write(f"file '{os.path.abspath(tmp)}'\nfile '{os.path.abspath(cierre)}'\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-ar", "48000", "-ac", "2", out], check=True)
os.remove(tmp); os.remove(lst)
print("Listo:", out)
