print("Evaluación N°1 Redes Avanzadas I")
print("Integrantes: Joseph Ortiz - Benjamin Zapata")

nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
seccion = input("Ingrese su Código-sección: ")
sede = input("Ingrese su sede: ")

print("\n---Información del Estudiante---")
print(f"Nombre Completo: {nombre} {apellido}")
print(f"Sección: {seccion}")
print(f"Sede: {sede}")

acl_num = int(input("\n Introduzca el número de ACL IPv4: "))

if 1 <= acl_num <= 99 or 1300 <= acl_num <= 1999:
    print("Es una ACL Estándar.")
elif 100 <= acl_num <= 199 or 2000 <= acl_num <= 2699:
    print("Es una ACL Extendida.")
else:
    print("El número no corresponde a una lista de acceso (ACL) estándar o extendida.")
