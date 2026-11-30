import numpy as np
import matplotlib.pyplot as plt
from scipy import interpolate, optimize, integrate

hours_raw = np.array([0, 3, 6, 9, 12, 15, 18, 21])
temp_raw = np.array([16.5, 15.2, 18.1, 24.5, 28.0, 26.3, 21.0, 17.5])
# 2. Восстановление данных (Интерполяция)
f_temp = interpolate.CubicSpline(hours_raw, temp_raw)

res_min = optimize.minimize_scalar(f_temp, bounds=(0, 23), method="bounded")
res_max = optimize.minimize_scalar(lambda x: -f_temp(x), bounds=(0, 23), method="bounded")

integral_value, _ = integrate.quad(f_temp, 0, 23)
avg_temp = integral_value / 23

norm_temp = 22.0
crossings = []

for h in range(23):
    if (f_temp(h) - norm_temp) * (f_temp(h+1) - norm_temp) <= 0:
        root = optimize.root_scalar(lambda x: f_temp(x) - norm_temp, bracket=[h, h+1])
        if root.converged:
            crossings.append(root.root)

plt.figure(figsize=(10, 6))

t_smooth = np.linspace(0, 23, 200)
plt.plot(t_smooth, f_temp(t_smooth), label="Кривая температуры", color="blue", linewidth=2)

plt.scatter(hours_raw, temp_raw, color="black", zorder=5, label="Данные датчика")

plt.scatter(res_min.x, res_min.fun, color="yellow", edgecolor="black", s=100, zorder=6, label="Минимум")
plt.scatter(res_max.x, -res_max.fun, color="red", s=100, zorder=6, label="Максимум")

plt.axhline(norm_temp, color="green", linestyle="--", linewidth=2, label="Норма (22 °C)")

if len(crossings) > 0:
    plt.scatter(crossings, np.full(len(crossings), norm_temp), color="green", s=80, zorder=6, label="Пересечение нормы")

plt.title("Температура воздуха за сутки")
plt.xlabel("Время суток")
plt.ylabel("Температура C")
plt.xticks(range(0, 24))
plt.grid(True, alpha=0.5)
plt.legend()
plt.tight_layout()
plt.show()