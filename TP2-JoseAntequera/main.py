from sistema_paquete import Sistema

def main():
    sistema = Sistema()

    def mostrar_registros():
        print("\n--- CLIENTES REGISTRADOS ---")
        for usuario, cliente in sistema.registrados.items():
            print(cliente)
        print("----------------------------\n")

    def panel():
        menu = {
            "1": "REGISTRARSE",
            "2": "INGRESAR",
            "3": "MOSTRAR REGISTROS",
            "0": "SALIR DEL PROGRAMA"
        }

        while True:
            print("\n--- MENU ---")
            for opcion, descripcion in menu.items():
                print(f"{opcion} - {descripcion}")

            opcion = input("INGRESE UNA OPCION: ")

        
            if not opcion.isdigit():
                print("Dígito inválido")
                continue

            if opcion in menu:

                if opcion == "1":
                    sistema.registrarse()

                elif opcion == "2":
                    cliente = sistema.ingresar()
                    if cliente:
                        print("\n MENU CLIENTE")
                        print(cliente) 

                elif opcion == "3":
                    mostrar_registros()

                elif opcion == "0":
                    print("Gracias, Hasta Luego")
                    break

            else:
                print("Opción no válida")

    panel()
    
if __name__ == "__main__":
    main()