import numpy as np
import matplotlib.pyplot as plt

# Definicja funkcji i pochodnej
def f(x):
    return -2*x**5 + x**4 + 2*x**3 - 4

def df(x):
    return -10*x**4 + 4*x**3 + 6*x**2

# Zakres argumentów (x) dobrany tak, by pokazać wszystkie istotne punkty
x = np.linspace(-1.1, 1.3, 500)
y = f(x)
dy = df(x)

# Ustawienia wykresu
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 10), sharex=True)

# --- WYKRES 1: Funkcja f(x) ---
ax1.plot(x, y, label=r'$f(x) = -2x^5 + x^4 + 2x^3 - 4$', color='blue', linewidth=2)

# Zaznaczenie ekstremów
# Max lokalne x = 1
ax1.scatter([1], [f(1)], color='green', s=100, zorder=5, label='MAX lokalne (x=1)')
# Min lokalne x = -0.6 (-3/5)
ax1.scatter([-0.6], [f(-0.6)], color='red', s=100, zorder=5, label='MIN lokalne (x=-0.6)')
# Punkt x = 0 (brak ekstremum)
ax1.scatter([0], [f(0)], color='black', s=50, zorder=5, label='Brak ekstremum (x=0)')

ax1.set_title('Wykres funkcji f(x)', fontsize=14)
ax1.grid(True, linestyle='--', alpha=0.6)
ax1.legend()
ax1.set_ylabel('Wartość f(x)')

# --- WYKRES 2: Pochodna f'(x) ---
ax2.plot(x, dy, label=r"$f'(x)$ (Pochodna)", color='orange', linestyle='-', linewidth=2)
# Zaznaczenie miejsc zerowych pochodnej
ax2.scatter([-0.6, 0, 1], [0, 0, 0], color='black', s=50, zorder=5)

# Wypełnienie kolorami, aby pokazać znak pochodnej
ax2.fill_between(x, dy, 0, where=(dy > 0), color='green', alpha=0.1, label='Pochodna dodatnia (+) -> f rośnie')
ax2.fill_between(x, dy, 0, where=(dy < 0), color='red', alpha=0.1, label='Pochodna ujemna (-) -> f maleje')

ax2.set_title("Wykres pochodnej f'(x)", fontsize=14)
ax2.axhline(0, color='black', linewidth=1)
ax2.grid(True, linestyle='--', alpha=0.6)
ax2.legend(loc='lower center')
ax2.set_xlabel('x')
ax2.set_ylabel("Wartość f'(x)")

# Linie pomocnicze łączące oba wykresy
for xc in [-0.6, 0, 1]:
    ax1.axvline(x=xc, color='gray', linestyle=':', alpha=0.7)
    ax2.axvline(x=xc, color='gray', linestyle=':', alpha=0.7)

plt.tight_layout()
plt.show()