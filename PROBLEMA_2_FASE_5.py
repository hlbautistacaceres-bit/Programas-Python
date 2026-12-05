
# Nombre del estudiante : Héctor Leonel Bautista Cáceres
# Grupo: 213022_397
# Programa 213022A_2204
#Código Fuente: autoría propia


# Matriz con la información de los productos
# Formato:
# [Nombre del producto, Categoría, Precio base]

menu_productos = [
    ["Hamburguesa Especial", "Comida Rápida", 18000],
    ["Pizza Familiar", "Comida Rápida", 32000],
    ["Jugo Natural", "Bebidas", 7000],
    ["Limonada de Coco", "Bebidas", 12000],
    ["Helado Artesanal", "Postres", 10000],
    ["Torta de Chocolate", "Postres", 15000]
]

# Categoría objetivo a la que se aplicará la promoción
categoria_objetivo = "Comida Rápida"

# Umbral de precio requerido para obtener el descuento
umbral_precio = 20000

# Porcentaje de descuento
descuento = 0.15


def calcular_precio_final(categoria, precio_base):
    """
    Calcula el precio final de un producto.

    Aplica el descuento cuando el producto
    pertenece a la categoría objetivo y su
    precio supera el umbral establecido.
    """

    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base - (precio_base * descuento)
    else:
        precio_final = precio_base

    return precio_final


print("=" * 70)
print("INFORME DE PROMOCIONES DEL MENÚ")
print("=" * 70)

# Recorre cada producto almacenado en la matriz
for producto in menu_productos:

    # Extrae la información de cada fila
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Calcula el precio final utilizando la función
    precio_final = calcular_precio_final(
        categoria,
        precio_base
    )

    # Muestra la información solicitada
    print(f"Producto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio base: ${precio_base:,.0f}")
    print(f"Precio final: ${precio_final:,.0f}")
    print("-" * 70)
    