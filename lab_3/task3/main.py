import numpy as np
import matplotlib.pyplot as plt
from scipy import interpolate, optimize, integrate

hours = np.array([0, 3, 6, 9, 12, 15, 18, 21])
temps = np.array([16.5, 15.2, 18.1, 24.5, 28.0, 26.3, 21.0, 17.5])
NORM = 22.0
f = interpolate.CubicSpline(hours, temps)

t_min = optimize.minimize_scalar(f, bounds=(0, 23), method="bounded")
t_max = optimize.minimize_scalar(lambda x: -f(x), bounds=(0, 23), method="bounded")

avg_temp = integrate.quad(f, 0, 23)[0] / 23

xs = np.linspace(0, 23, 1000)
sign = np.sign(f(xs) - NORM)
idx = np.where(np.diff(sign) != 0)[0]

crossings = [
    optimize.root_scalar(lambda x: f(x) - NORM, bracket=[xs[i], xs[i + 1]]).root
    for i in idx
]

plt.figure(figsize=(10, 6))
grid = np.linspace(0, 23, 200)

plt.plot(grid, f(grid), "b-", lw=2, label="Кривая температуры")
plt.scatter(hours, temps, c="k", zorder=5, label="Данные датчика")

for x, y, color, name in [
    (t_min.x, t_min.fun, "yellow", "Минимум"),
    (t_max.x, -t_max.fun, "red", "Максимум"),
]:
    plt.scatter(x, y, c=color, ec="black", s=100, zorder=6, label=name)

plt.axhline(NORM, c="green", ls="--", lw=2, label="Норма (22 °C)")
plt.scatter(crossings, [NORM] * len(crossings), c="green", s=80, zorder=6,
            label="Пересечение нормы")

plt.title("Температура воздуха за сутки")
plt.xlabel("Время суток")
plt.ylabel("Температура, °C")
plt.xticks(range(24))
plt.grid(alpha=0.5)
plt.legend()
plt.tight_layout()
plt.show()