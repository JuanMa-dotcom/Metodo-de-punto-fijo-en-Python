#Valdez Lopez Juan Manuel
#219406415

import math

def punto_fijo(g, x0, tol=1e-6, max_iter=100):
    """
    Metodo de punto fijo.
    Resuelve x = g(x) partiendo de x0.
    """
    x = x0
    historial = []

    for i in range(max_iter):
        x_nuevo = g(x)
        error = abs(x_nuevo - x)

        historial.append({
            "n"    : i,
            "x_n"  : x,
            "g_xn" : x_nuevo,
            "error": error
        })

        if error < tol:
            return x_nuevo, i + 1, historial

        x = x_nuevo

    raise ValueError(f"No convergio despues de {max_iter} iteraciones.")


# ─── Ejemplo: resolver x³ - x - 1 = 0 ───────────────────────────────────────
# Despejamos: x = (x + 1)^(1/3)

g = lambda x: (x + 1) ** (1/3)

raiz, n_iter, hist = punto_fijo(g, x0=1.5, tol=1e-6)

print(f"Raiz aproximada : {raiz:.8f}")
print(f"Iteraciones     : {n_iter}")
print(f"Verificacion    : f(raiz) = {raiz**3 - raiz - 1:.2e}")

# Tabla de iteraciones
print(f"\n{'n':>3}  {'x_n':>14}  {'g(x_n)':>14}  {'error':>12}")
print("-" * 50)
for h in hist:
    print(f"{h['n']:>3}  {h['x_n']:>14.8f}  {h['g_xn']:>14.8f}  {h['error']:>12.2e}")