usuario = {}

def ingresar():
    nombre = input("Ingrese nombre de usuario: ")

    if nombre in usuario:
        print("El usuario ya existe.")
        return

    sexo = input("Ingrese sexo (F/M): ").upper()

    while sexo != "F" and sexo != "M":
        print("Debe ingresar F o M.")
        sexo = input("Ingrese sexo (F/M): ").upper()

    contraseña = input("Ingrese contraseña: ")

    while True:
        if len(contraseña) < 8:
            print("La contraseña debe tener al menos 8 caracteres.")
        elif " " in contraseña:
            print("La contraseña no puede tener espacios.")
        else:
            tiene_letra = False
            tiene_numero = False

            for i in contraseña:
                if i.isalpha():
                    tiene_letra = True
                if i.isdigit():
                    tiene_numero = True

            if tiene_letra and tiene_numero:
                break
            else:
                print("La contraseña debe tener al menos una letra y un numero.")

        contraseña = input("Ingrese contraseña: ")

    usuario[nombre] = [sexo, contraseña]
    print("Usuario ingresado exitosamente.")


def buscar():
    nombre = input("Ingrese nombre de usuario: ")

    if nombre in usuario:
        print("Usuario encontrado")
        print("Sexo:", usuario[nombre][0])
        print("Contraseña:", usuario[nombre][1])
    else:
        print("El usuario no se encuentra.")


def eliminar():
    nombre = input("Ingrese nombre de usuario: ")

    if nombre in usuario:
        del usuario[nombre]
        print("¡Usuario eliminado!")
    else:
        print("No se pudo eliminar usuario!")



while True:

    print("\nMENU PRINCIPAL")
    print("1.- Ingresar usuario.")
    print("2.- Buscar usuario.")
    print("3.- Eliminar usuario.")
    print("4.- Salir.")

    opcion = input("Ingrese opcion: ")

    if opcion == "1":
        ingresar()

    elif opcion == "2":
        buscar()

    elif opcion == "3":
        eliminar()

    elif opcion == "4":
        print("Programa terminado.")
        break

    else:
        print("Debe seleccionar una opción valida.")   

    

