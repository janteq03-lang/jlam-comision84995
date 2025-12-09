print ("BIENVENIDO A MI PRIMERA PRACTICA ")
print ("\n MENU ")

def panel():
    menu = {
        "1": "REGISTRARSE",
        "2": "INGRESAR",
        "3": "MOSTRAR REGISTROS",
        "0": "SALIR DEL PROGRAMA"
    }
    
    registrados = {}
    
    def registrarse():
        usuario = input ("INGRESE NOMBRE: ")
        if usuario in registrados:
            print ("USUARIO YA REGISTRADO")
            return
        contrasenna = input ("INGRESE CONTRASEÑA: ")
        registrados [usuario] = contrasenna
        print("REGISTRO COMPLETADO")    
        
        
    def ingresar():
        login = input ("USUARIO: ")
        if login not in registrados:
            print ("Usuario no Registrado")
            return
        
        password = input ("CONTRASEÑA: ")
        if registrados [login] == password:
            print (f"INGRESO EXITOSO, BIENVENIDO {login}")
        else: 
            print ("CONTRASEÑA INCORRECTA")
            return
        
        
    def mostrar_registros():
        print (registrados)
        return
        
    while True:
        for opcion, descripcion in menu.items():
            print (f"{opcion} - {descripcion} ")

        opcion = input ("INGRESE UNA OPCION: ")
        while not opcion.isdigit():
            print ("Digito Invalido")
            break

        if opcion in menu:
            if opcion == "1":
                registrarse()
                
            elif opcion == "2":
                ingresar()
                    
            elif opcion == "3":
                mostrar_registros()
                
                
            if opcion == "0":
                print ("Gracias, Hasta Luego")
                break
        else:
            print ("Opcion No Valida")
panel()
