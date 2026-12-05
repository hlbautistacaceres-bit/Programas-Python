# Nombre del estudiante : Héctor Leonel Bautista Cáceres
# Grupo: 213022_397
# Programa 213022A_2204
#Código Fuente: autoría propia

# Problema 2
# Un restaurante gestiona su menú mediante una matriz con el formato:
# [Nombre del producto, Categoría, Precio base]
#
# Objetivo:
# Aplicar un descuento del 15 % a los productos que:
# 1. Pertenezcan a una categoría objetivo previamente definida.
# 2. Tengan un precio base mayor a un umbral establecido.
#
# Salida:
# Mostrar el nombre del producto, su precio base
# y el precio final luego de aplicar la promoción.


# Matriz con los productos del menú
# [Nombre del producto, Categoría, Precio base]
menu_productos = [
    ["Hamburguesa Especial", "Comida Rápida", 18000],
    ["Pizza Familiar", "Comida Rápida", 32000],
    ["Jugo Natural", "Bebidas", 7000],
    ["Limonada de Coco", "Bebidas", 12000],
    ["Helado Artesanal", "Postres", 10000],
    ["Torta de Chocolate", "Postres", 15000]
]

# Categoría que recibirá la promoción
categoria_objetivo = "Comida Rápida"

# Umbral mínimo para aplicar descuento
umbral_precio = 20000

# Descuento del 15 %
descuento = 0.15


def calcular_precio_final(categoria, precio_base):
    """
    Calcula el precio final de cada producto.
    """

    # Verifica si el producto cumple las condiciones
    if categoria == categoria_objetivo and precio_base > umbral_precio:

        # Aplica el descuento
        precio_final = precio_base - (precio_base * descuento)

    else:

        # Conserva el precio original
        precio_final = precio_base

    return precio_final


print("=" * 70)
print("INFORME DE PROMOCIONES DEL MENÚ")
print("=" * 70)

# Recorre todos los productos de la matriz
for producto in menu_productos:

    # Obtiene los datos de cada producto
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Calcula el precio final
    precio_final = calcular_precio_final(
        categoria,
        precio_base
    )

    # Muestra el resultado
    print(f"Producto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio base: ${precio_base:,.0f}")
    print(f"Precio final: ${precio_final:,.0f}")
    print("-" * 70)
