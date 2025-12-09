
class Cliente:
    def __init__(self, usuario, contrasenna, nombre_apellido, dni):
        self.usuario = usuario
        self.contrasenna = contrasenna
        self.nombre_apellido = nombre_apellido
        self.dni = dni

    def __str__(self):
        return f"Usuario: {self.usuario}, Nombre y Apellido: {self.nombre_apellido}, DNI: {self.dni}"

    def validar_password(self, password):
        return self.contrasenna == password

    def pedir_usuario(self):
        nuevo_usuario = input("INGRESE NUEVO NOMBRE DE USUARIO: ")
        if nuevo_usuario:
            self.usuario = nuevo_usuario
            print("Nombre de usuario actualizado correctamente.")


class Sistema:
    def __init__(self):
        self.registrados = {}

    def __str__(self):
        return f"CLIENTES REGISTRADOS: {len(self.registrados)}"

    def registrarse(self):
        print("\n--- REGISTRO ---")
        usuario = input("INGRESE NOMBRE DE USUARIO: ")

        if usuario in self.registrados:
            print("USUARIO YA REGISTRADO")
            return

        contrasenna = input("INGRESE CONTRASEÑA: ")
        nombre_apellido = input("NOMBRE Y APELLIDO: ")
        dni = input("DNI: ")

        nuevo_cliente = Cliente(usuario, contrasenna, nombre_apellido, dni)
        self.registrados[usuario] = nuevo_cliente

        print("REGISTRO COMPLETADO")

    def ingresar(self):
        print("\n--- INGRESO ---")
        login = input("USUARIO: ")

        if login not in self.registrados:
            print("Usuario no Registrado")
            return None

        password = input("CONTRASEÑA: ")

        cliente = self.registrados[login]

        if cliente.validar_password(password):
            print(f"INGRESO EXITOSO. BIENVENIDO {cliente.nombre_apellido}")
            return cliente
        else:
            print("CONTRASEÑA INCORRECTA")
            return None
        
        