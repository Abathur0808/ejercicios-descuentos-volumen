def calcular_precio_total(cantidad_licencias):
    """Calcula el precio total con descuento por la cantidad de licencias."""
    precio_base = 50000  # Precio por licencia en CLP
    descuento_por_licencia = 0

    if cantidad_licencias >= 5:
        descuento_por_licencia = 15000
    elif cantidad_licencias >= 3:
        descuento_por_licencia = 10000

    precio_con_descuento = precio_base - descuento_por_licencia
    total_descuento = descuento_por_licencia * cantidad_licencias
    total_a_pagar = precio_con_descuento * cantidad_licencias

    return {
        "precio_base": precio_base,
        "descuento": descuento_por_licencia,
        "precio_con_descuento": precio_con_descuento,
        "total_descuento": total_descuento,
        "total_a_pagar": total_a_pagar
    }


def calcular_volumen_esfera(radio):
    """Calcula el volumen de una esfera dado su radio."""
    pi = 3.1416
    volumen = (4 / 3) * pi * (radio ** 3)
    return volumen


def menu_descuento():
    """Maneja la opción 1: cálculo de descuento."""
    try:
        cantidad = int(input("Ingrese la cantidad de licencias a comprar: "))
        if cantidad <= 0:
            print("La cantidad debe ser mayor a cero.\n")
            return

        resultado = calcular_precio_total(cantidad)

        print("\n===== DETALLE DE LA COMPRA =====")
        print(f"Cantidad de licencias: {cantidad}")
        print(f"Precio base por licencia: ${resultado['precio_base']:,} CLP")

        if resultado["descuento"] > 0:
            print(f"Descuento por licencia: ${resultado['descuento']:,} CLP")
            print(f"Precio con descuento por licencia: ${resultado['precio_con_descuento']:,} CLP")
            print(f"Descuento total aplicado: ${resultado['total_descuento']:,} CLP")
        else:
            print("No se aplica descuento.")

        print(f"Total a pagar: ${resultado['total_a_pagar']:,} CLP\n")

    except ValueError:
        print("Error: Debe ingresar un número entero.\n")


def menu_volumen():
    """Maneja la opción 2: cálculo de volumen de una esfera."""
    try:
        radio = float(input("Ingrese el radio de la esfera: "))
        if radio <= 0:
            print("El radio debe ser mayor que cero.\n")
            return

        volumen = calcular_volumen_esfera(radio)
        print(f"\nEl volumen de la esfera es: {volumen:.2f} unidades cúbicas\n")

    except ValueError:
        print("Error: Ingrese un número válido.\n")


def mostrar_menu():
    """Despliega el menú principal y controla la navegación del programa."""
    while True:
        print("=== MENÚ PRINCIPAL ===")
        print("1. Calcular descuento en compras de software")
        print("2. Calcular el volumen de una esfera")
        print("3. Salir del programa")

        opcion = input("Seleccione una opción (1, 2 o 3): ")

        if opcion == "1":
            menu_descuento()
        elif opcion == "2":
            menu_volumen()
        elif opcion == "3":
            print("\nGracias por usar el programa. ¡Hasta luego!\n")
            break
        else:
            print("Opción no válida. Ingrese solo 1, 2 o 3.\n")


# Ejecutar el programa
mostrar_menu()
