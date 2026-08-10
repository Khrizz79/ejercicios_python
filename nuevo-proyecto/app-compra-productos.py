def registrar_compras():
    lista_compras = []
    total_a_pagar = 0.0

    print("=== REGISTRO DE COMPRA DE PRODUCTOS ===")
    print("Escribe 'fin' cuando hayas terminado de ingresar productos.\n")

    while True:
        nombre = input("Producto:").strip()
        if nombre.lower() == 'fin':
            break
        if not nombre:
            print("⚠️ El nombre del producto no puede estar vacío.")
            continue
        try:
            precio = float(input(f"Precio unitario de '{nombre}':$"))
            cantidad = int(input(f"Cantidad de '{nombre}':"))
            if precio < 0 or cantidad <= 0:
                print("⚠️ El precio y la cantidad deben ser valores positivos.\n")
                continue
            subtotal = precio * cantidad
            total_a_pagar += subtotal

            lista_compras.append(
                {"nombre": nombre,
                 "precio": precio,
                 "cantidad": cantidad,
                 "subtotal": subtotal}
            )
            print(
                f"✅ Agregado: {cantidad} x {nombre} (Subtotal: ${subtotal:.2f})\n")
        except ValueError:
            print(
                "❌ Entrada inválida. Por favor ingresa números para el precio y la cantidad.\n")

    print("\n" + "=" * 40)
    print("       TICKET DE COMPRA")
    print("=" * 40)

    if not lista_compras:
        print("No se registraron productos en la compra.")
    else:
        for item in lista_compras:
            print(
                f"·{item['nombre']:<15}x{item['cantidad']:<2}@ ${item['precio']:>6.2f}c/u = ${item['subtotal']:>7.2f}")
        print("=" * 40)
        print(f"TOTAL A PAGAR: ${total_a_pagar:.2f}.")
    print("=" * 40)


registrar_compras()
