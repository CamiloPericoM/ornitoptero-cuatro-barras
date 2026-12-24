"""Cinematica del 4 barras del ornitoptero (lado izquierdo). Ejecutar: python cinematica_4barras.py
Genera cinematica_v1.csv y cinematica_v2.csv con angulo de manivela, angulo del balancin y angulo de transmision."""
import math, csv
VERSIONES = {
    "v1": dict(O2=(-10.0, 0.0), O4=(-22.0, 42.0), a=6.0, b=42.0, c=13.0),
    "v2": dict(O2=(-15.0, 0.0), O4=(-33.0, 63.0), a=9.0, b=63.87, c=19.5),
}
for nombre, p in VERSIONES.items():
    (x2, y2), (x4, y4), a, b, c = p["O2"], p["O4"], p["a"], p["b"], p["c"]
    filas = []
    for k in range(361):
        t = math.radians(k)
        ax, ay = x2 + a*math.cos(t), y2 + a*math.sin(t)
        dx, dy = ax - x4, ay - y4; r = math.hypot(dx, dy)
        beta = math.acos((c*c + r*r - b*b) / (2*c*r))
        phi = math.degrees(math.atan2(dy, dx) + beta)
        phi = (phi + 180) % 360 - 180
        gamma = math.degrees(math.acos((b*b + c*c - r*r) / (2*b*c)))
        filas.append((k, round(phi, 3), round(gamma, 3)))
    with open(f"cinematica_{nombre}.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["theta_manivela_deg", "phi_balancin_deg", "gamma_transmision_deg"]); w.writerows(filas)
    ph = [f[1] for f in filas]; ga = [f[2] for f in filas]
    print(f"{nombre}: carrera {max(ph)-min(ph):.1f} deg, gamma {min(ga):.1f}-{max(ga):.1f} deg")
