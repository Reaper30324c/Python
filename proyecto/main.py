empleados = []

while True:
    print("\n--- Menu ---")
    print("1. Agregar empleado")
    print("2. Ver empleados")
    print("3. Ver total de nomina")
    print("4. Eliminar empleado por ID")
    print("5. Salir")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        id = input("ID: ")
        nombre = input("Nombre: ")
        correo = input("Correo: ")
        telefono = input("Telefono: ")
        valor_hora = float(input("Valor por hora: "))
        horas = float(input("Horas trabajadas: "))
        cargo = input("Cargo: ")

        empleados.append([id, nombre, correo, telefono, valor_hora, horas, cargo])
        print("Empleado agregado correctamente")

    elif opcion == "2":
        if not empleados:
            print("No hay empleados registrados")
        else:
            for emp in empleados:
                salario = emp[4] * emp[5]
                print(f"ID: {emp[0]}| {emp[1]} | Cargo: {emp[6]} | Salario: ${salario}")

    elif opcion == "3":
        total = sum(emp[4] * emp[5] for emp in empleados)
        print(f"Total de la nomina: ${total}")

    elif opcion == "4":
        id_eliminar = input("ID del empleado a eliminar: ")
        antes = len(empleados)
        empleados = [emp for emp in empleados if emp[0] != id_eliminar]
        if len(empleados) < antes:
            print("Empleado eliminado.")
        else:
            print("No se encontro ningun empleado con ese ID")

    elif opcion == "5":
        print("Gracias por usar el sistema, Hasta pronto")
        break

    else:
        print("Opcion invalida, Intenta de nuevo")