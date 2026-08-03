def options():
    print("\n" + "=" * 35)
    print("Escoje una opción: ")
    print("1. Cálculo de cantidad por ml/gr/metros: ")
    print("2. Valor por metro: ")
    print("3. Valor por kilogramo: ")
    print("4. Valor por litro: ")
    print("5. Salir: ")
    print("(Escribe 'cancelar' o 'volver' durante cualquier ingreso)")
    print("=" * 35)


def pedir_numero_positivo(mensaje):
    while True:
        entrada = input(mensaje).strip().lower()
        if entrada in ["cancelar", "volver", "c", "v"]:
            print("--> Operación cancelada. Regresando al menú principal.")
            return None

        try:
            valor = float(entrada)
            if valor <= 0:
                print("¡Error! Debes ingresar un número mayor a 0.")
            else:
                return valor
        except ValueError:
            print("¡Error! Ingresa un número válido o escribe 'cancelar'.")


def main():
    while True:
        options()
        opciones = input("Opción > ").strip().lower()

        match opciones:
            case "1":
                c = pedir_numero_positivo("Ingrese cantidad de productos:\n> ")
                if c is None:
                    continue
                ml = pedir_numero_positivo(
                    "Ingrese cantidad de un producto en ml, gr o metros:\n> ")
                if ml is None:
                    continue
                print(f"\nResultado: {c * ml:.2f} ml/gr/metros")

            case "2":
                x = pedir_numero_positivo("Ingrese cantidad de metros:\n> ")
                if x is None:
                    continue
                y = pedir_numero_positivo("Ingrese precio:\n> ")
                if y is None:
                    continue
                print(f"\nEl precio de un metro es ${y / x:.2f} pesos.")

            case "3":
                a = pedir_numero_positivo("Ingrese cantidad en gramos:\n> ")
                if a is None:
                    continue
                b = pedir_numero_positivo("Ingrese precio:\n> ")
                if b is None:
                    continue
                print(
                    f"\nEl precio de un kilogramo es ${((b * 1000) / a):.2f} pesos.")

            case "4":
                n = pedir_numero_positivo("Ingrese cantidad ml/cc:\n> ")
                if n is None:
                    continue
                m = pedir_numero_positivo("Ingrese precio\n> ")
                if m is None:
                    continue
                print(
                    f"\nEl precio de un litro es ${((m * 1000) / n):.2f} pesos")

            case "5":
                print("\n****** Programa finalizado ******")
                break

            case _:
                print("\n¡¡¡¡ Comando inválido !!!!")


if __name__ == "__main__":
    main()
