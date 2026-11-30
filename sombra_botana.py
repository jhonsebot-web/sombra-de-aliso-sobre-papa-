import math
import matplotlib.pyplot as plt

# 1. Datos del problema (Alnus acuminata en Granja Botana)
altura_m = 10.5      # Altura total del aliso (m)
radio_copa_m = 2.1.   # Primera versión: Sin poda (3.2 m) -> Segunda versión: Con poda (2.1 m)
elevaciones = [20, 40, 60]

print(f"Aliso (H = {altura_m} m | Radio copa = {radio_copa_m} m)")
print("Elevación solar | Alcance sombra | Surcos cubiertos (cada 0.9 m)")

alcances = []
for ang in elevaciones:
    sombra = (altura_m / math.tan(math.radians(ang))) + radio_copa_m
    alcances.append(sombra)
    surcos = sombra / 0.9
    print(f"      {ang}°       |    {sombra:5.2f} m    |     {surcos:4.1f} surcos")

# 2. Gráfica de respuesta
plt.figure(figsize=(6.5, 4.5))
plt.plot(elevaciones, alcances, marker="o", linewidth=2, color="#175c53")
plt.title(f"Sombra proyectada de aliso (H = {altura_m} m, radio = {radio_copa_m} m)")
plt.xlabel("Elevación solar (grados)")
plt.ylabel("Alcance de la sombra en el callejón (m)")
plt.xticks(elevaciones)
plt.ylim(0, 35)
plt.grid(True, alpha=0.3)
plt.savefig("sombra_escenario.png", dpi=200, bbox_inches="tight")
plt.show()
