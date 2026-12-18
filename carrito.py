# carrito.py

class Producto:
    def __init__(self, nombre, precio, categoria):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def __str__(self):
        return f"{self.nombre} - ${self.precio:.2f} ({self.categoria})"

class Carrito:
    def __init__(self):
        self.items = {}

    def agregar_producto(self, producto, cantidad):
        if producto.nombre in self.items:
            self.items[producto.nombre]['cantidad'] += cantidad
        else:
            self.items[producto.nombre] = {'producto': producto, 'cantidad': cantidad}
        print(f"Producto {producto.nombre} agregado. Cantidad: {cantidad}")

    def eliminar_producto(self, nombre, cantidad):
        if nombre in self.items:
            if self.items[nombre]['cantidad'] > cantidad:
                self.items[nombre]['cantidad'] -= cantidad
                print(f"{cantidad} unidad(es) de {nombre} eliminada(s).")
            elif self.items[nombre]['cantidad'] == cantidad:
                del self.items[nombre]
                print(f"Producto {nombre} eliminado del carrito.")
            else:
                print("No hay suficientes unidades para eliminar.")
        else:
            print("El producto no está en el carrito.")

    def mostrar_carrito(self):
        if not self.items:
            print("El carrito está vacío.")
        else:
            for nombre, detalle in self.items.items():
                print(f"Producto: {nombre}, Precio: {detalle['producto'].precio}, Cantidad: {detalle['cantidad']}")

    def total_carrito(self):
        total = sum(detalle['producto'].precio * detalle['cantidad'] for detalle in self.items.values())
        print(f"Total a pagar: {total:.2f}")
        return total

def mostrar_productos_por_categoria(productos, categorias):
    print("\nCategorías disponibles:")
    for i, categoria in enumerate(categorias, 1):
        print(f"{i}. {categoria}")
    cat_id = int(input("Ingresa el número de la categoría que deseas ver: ")) - 1
    if 0 <= cat_id < len(categorias):
        categoria_seleccionada = categorias[cat_id]
        print(f"\nProductos en la categoría '{categoria_seleccionada}':")
        for i, producto in enumerate(productos):
            if producto.categoria == categoria_seleccionada:
                print(f"{i + 1}. {producto.nombre} - ${producto.precio:.2f}")
    else:
        print("Categoría no válida.")

def agregar_producto_al_carrito(productos, carrito):
    producto_id = int(input("Ingresa el número del producto que deseas agregar: ")) - 1
    cantidad = int(input("Ingresa la cantidad: "))
    if 0 <= producto_id < len(productos):
        carrito.agregar_producto(productos[producto_id], cantidad)
    else:
        print("Producto no válido.")

def eliminar_producto_del_carrito(carrito):
    nombre_producto = input("Ingresa el nombre del producto que deseas eliminar: ")
    cantidad = int(input("Ingresa la cantidad: "))
    carrito.eliminar_producto(nombre_producto, cantidad)

def ver_carrito(carrito):
    print("\nCarrito de compras:")
    carrito.mostrar_carrito()

def ver_total_carrito(carrito):
    print("\nTotal del carrito:")
    carrito.total_carrito()

def mostrar_menu():
    print("\nOpciones:")
    print("1. Ver productos por categoría")
    print("2. Agregar producto al carrito")
    print("3. Eliminar producto del carrito")
    print("4. Ver carrito")
    print("5. Ver total a pagar")
    print("6. Salir")
    return input("Elige una opción: ")

def main():
    print("Bienvenido/as al restaurante de los ing")

    carrito = Carrito()

    productos = [
        Producto("Manzana", 0.5, "Frutas"),
        Producto("Banana", 0.3, "Frutas"),
        Producto("Naranja", 0.7, "Frutas"),
        Producto("Taco", 1.5, "Comida Mexicana"),
        Producto("Burrito", 2.0, "Comida Mexicana"),
        Producto("Hamburguesa", 3.0, "Comida Rápida"),
        Producto("Pizza", 2.5, "Comida Rápida"),
        Producto("Espagueti", 1.8, "Pasta"),
        Producto("Macarrones", 1.2, "Pasta"),
        Producto("Papas fritas", 1.0, "Aperitivos"),
        Producto("Galletas", 0.5, "Aperitivos"),
        Producto("Refresco", 1.0, "Bebidas"),
        Producto("Jugo", 1.2, "Bebidas")
    ]

    categorias = ["Frutas", "Comida Mexicana", "Comida Rápida", "Pasta", "Aperitivos", "Bebidas"]

    while True:
        opcion = mostrar_menu()

        if opcion == '1':
            mostrar_productos_por_categoria(productos, categorias)
        elif opcion == '2':
            agregar_producto_al_carrito(productos, carrito)
        elif opcion == '3':
            eliminar_producto_del_carrito(carrito)
        elif opcion == '4':
            ver_carrito(carrito)
        elif opcion == '5':
            ver_total_carrito(carrito)
        elif opcion == '6':
            print("Gracias por usar el carrito de compras. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Por favor, intenta de nuevo.")

if __name__ == "__main__":
    main()
