# =========================================================
# PROBLEMA 2 - MENÚ DE RESTAURANTE
# Gestión de promociones utilizando matrices y funciones
# =========================================================

# MATRIZ DEL MENÚ
# [Nombre del producto, Categoría, Precio base]

menu = [
    ["Hamburguesa", "Comida Rápida", 18000],
    ["Pizza", "Comida Rápida", 32000],
    ["Ensalada César", "Saludable", 22000],
    ["Sushi", "Oriental", 45000],
    ["Pasta Alfredo", "Italiana", 28000],
    ["Tacos Mexicanos", "Mexicana", 26000]
]

# =========================================================
# FUNCIÓN PARA CALCULAR EL PRECIO FINAL
# =========================================================

def calcular_precio_final(categoria, precio_base):

    categoria_objetivo = "Comida Rápida"
    umbral_precio = 20000

    # Aplicar descuento del 15%
    if categoria == categoria_objetivo and precio_base > umbral_precio:

        descuento = precio_base * 0.15
        precio_final = precio_base - descuento

    else:
        precio_final = precio_base

    return precio_final


# =========================================================
# MOSTRAR RESULTADOS
# =========================================================

print("==========================================")
print("      MENÚ DEL RESTAURANTE")
print("==========================================")

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(
        categoria,
        precio_base
    )

    print(f"\nProducto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio Base: ${precio_base}")

    # Mostrar promoción
    if precio_base != precio_final:

        print("Promoción aplicada: 15% de descuento")

    else:

        print("Promoción aplicada: No")

    print(f"Precio Final: ${precio_final}")

print("\n==========================================")
print("    FIN DEL PROGRAMA")
print("==========================================")