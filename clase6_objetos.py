# """
# Consigna:
# En la función de nuestro ejercicio hay un fallo potencial, averigua cuándo sucede y retorna el valor None en ese caso especial, en cualquier otro caso devuelve el resultado normal de la función.
# >>> def dividir(a, b):
# return a/b
# Pista: Valor indeterminado
# """
# def dividir(a, b):
#     if b == 0:
#         return None
#     else:
#         return a / b
    
# def dividir_excep(a, b):
#     try:
#         return a / b
#     except ZeroDivisionError:
#         print ("No se puede dividir por cero")
#         return None



print("BIENVENIDO A MI PRIMERA PRÁCTICA")

def panel():
    menu = {
        "1": "REGISTRARSE",
        "2": "INGRESAR",
        "0": "SALIR DEL PROGRAMA"
    }

    registrados = {}  # se guarda fuera del bucle para no reiniciarse

    def registrarse():
        usuario = input("INGRESE NOMBRE: ")
        if usuario in registrados:
            print("❌ USUARIO YA REGISTRADO")
            return
        contrasenna = input("INGRESE CONTRASEÑA: ")
        registrados[usuario] = contrasenna
        print("✅ REGISTRO COMPLETADO")

    def ingresar():
        usuario = input("USUARIO: ")
        if usuario not in registrados:
            print("❌ USUARIO NO EXISTE")
            return
        contrasenna = input("CONTRASEÑA: ")
        if registrados[usuario] == contrasenna:
            print(f"✅ INGRESO EXITOSO, BIENVENIDO {usuario}")
        else:
            print("❌ CONTRASEÑA INCORRECTA")

    while True:
        print("\n--- MENÚ ---")
        for opcion, descripcion in menu.items():
            print(f"{opcion} - {descripcion}")

        opcion = input("INGRESE UNA OPCIÓN: ")

        if opcion not in menu:
            print("⚠️ OPCIÓN NO VÁLIDA")
            continue

        if opcion == "1":
            registrarse()
        elif opcion == "2":
            ingresar()
        elif opcion == "0":
            print("👋 GRACIAS, HASTA LUEGO")
            break

# Ejecutar el programa
panel()