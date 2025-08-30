import productos
import proveedores

def menu():
    print("=== Sistema de Gestión de Stock ===")
    print("1. Alta de producto")
    print("2. Listar productos")
    print("3. Alta de proveedor")
    print("4. Listar proveedores")
    print("0. Salir")

    opcion = input("Elija una opción: ")

    if opcion == "1":
        productos.alta_producto()
    elif opcion == "2":
        productos.listar_productos()
    elif opcion == "3":
        proveedores.alta_proveedor()
    elif opcion == "4":
        proveedores.listar_proveedores()
    elif opcion == "0":
        print("Saliendo del sistema...")
    else:
        print("Opción no válida.")

if __name__ == "__main__":
    menu()
