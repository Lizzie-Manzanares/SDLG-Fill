peliculas_precio = {
    "El arqui Juve3D vs el boiler": 900,
    "La maravillosa vida de aimep3. Volumen 1: la saga de recetas": 100000000000,
    "La maravillosa vida de aimep3. Volumen 2: la saga del kbezuko": 10000000,
    "La vida de Chris-Chan director's cut": 9000000,
    "Lupita TikTok y sus 30 pesos: El origen": 50,
    "USB mágico": 90000000
}

peliculas_cantidad={
    "El arqui Juve3D vs el boiler": 9,
    "La maravillosa vida de aimep3. Volumen 1: la saga de recetas": 1,
    "La maravillosa vida de aimep3. Volumen 2: la saga del kbezuko": 1,
    "La vida de Chris-Chan director's cut": 9,
    "Lupita TikTok y sus 30 pesos: El origen": 5,
    "USB mágico": 9
}

carrito = {}

contraseña = "001122"
usuario="Pollito Pio"

def calcular_subtotal_compra(kilometros):
    if kilometros > 500: 
        resultado_distancia = kilometros * 0
    elif distancia < 500:
        resultado_distancia = kilometros * 10
    return ( sum(peliculas_precio[pelicula] * cantidad for pelicula, cantidad in carrito.items()) * 0.16) + sum(peliculas_precio[pelicula] * cantidad for pelicula, cantidad in carrito.items()) + resultado_distancia

# Comprador
while True:
    print("¿Eres admin o comprador?")
    print("Escribe 'admin' si eres admin o 'comprador' si eres comprador")
    user = input()

    if user == "comprador":
        while True:
            print("\nBienvenido a SDLG Films.\n" "\n¿Qué película desea comprar, distinguido caballero?")
            print("\nEste es nuestro catálogo:")
            for i in peliculas_precio:
                print("•",i)
            print("\nEscriba el nombre de la película que desee comprar, con mayúsculas.")
            print("O escriba <0> para salir de la tienda :[")
            opcion_pelicula = input()
            if opcion_pelicula == "0":
                print("Oh... Ok :(")
                break
            if opcion_pelicula in peliculas_precio:
                print("Este es el precio de su película:")
                print(peliculas_precio[opcion_pelicula])
                print("\n¿Desea comprar está obra audiovisual? Escriba <Y> para sí o <N> para no.")
                confirmacion_compra = input()
                if confirmacion_compra == "Y":
                    print("\n¿Cuántas copias de este producto calidad-precio desea comprar, caballero?")
                    cantidad = int(input())
                    if cantidad <= peliculas_cantidad[opcion_pelicula]:
                        carrito[opcion_pelicula] = carrito.get(opcion_pelicula, 0) + cantidad
                        print("Se han añadido al carrito.")
                        print("¿Desea realizar otra compra? Escriba <Y> para sí o <N> para no.")
                        confirmacion_compra_2 = input()
                        if confirmacion_compra_2 == "Y":
                            peliculas_cantidad[opcion_pelicula] -= cantidad
                            continue
                        peliculas_cantidad[opcion_pelicula] -= cantidad
                        if confirmacion_compra_2 == "N":
                            print("\nGracias por su confianza, distinguido caballero. :]")
                            print("\nEste es el total de su compra:", sum(peliculas_precio[pelicula] * cantidad for pelicula, cantidad in carrito.items()))
                            print("\n¿Desea confirmar la compra de está estimada obra audiovisual? Escriba <Y> para sí o <N> para no.")
                            confirmacion_compra_3 = input()
                            if confirmacion_compra_3 == "Y":
                                print("\nGracias por su compra, distinguido caballero. :]")
                                print("\n¿De cuánto es su distancia? Coloquelo en kilometros.")
                                distancia = int(input())
                                resultado = calcular_subtotal_compra(distancia)
                                print("\n¿Desea utilizar algún código de descuento? Escriba <Y> para sí o <N> para no.")
                                opcion_codigo = input()
                                if opcion_codigo == "Y":
                                   ## print("\n¿De cuánto es su distancia? Coloquelo en kilometros.")
                                    ##distancia = int(input())
                                    ##resultado = calcular_subtotal_compra(distancia)
                                                                    
                                    print("Ingrese el código de descuento:")
                                    codigo_descuento = input() 
                                    if codigo_descuento == "GRASA":
                                        total_descuento = resultado - (resultado * 0.10)
                                    else:
                                        total_descuento = resultado
                                
                                    print("\nResumen de compra:")
                                    for i, p in carrito.items():
                                        print(i, p)
                                    print("IVA: 16%")
                                    print("Su subtotal es de", total_descuento)
                                       

                                elif opcion_codigo == "N":
                                    print("\n¿De cuánto es su distancia? Coloquelo en kilometros.")
                                    distancia = int(input())
                                    resultado = calcular_subtotal_compra(distancia)
                                    for i, p in carrito.items():
                                        print(i,p)
                                    print("IVA: 16%")
                                    print("Su subtotal es de", resultado,"\n")
                                 
                            else:
                                print("Compra cancelada. :[")
                                continue
                    else:
                        print("No hay suficientes copias disponibles.")
                else:
                    print("Compra cancelada.")
            else: 
                print("No tenemos esa película disponible.")


    # Administrador
    elif user == "admin":
        while True:
            if user == 0:
                break
            print("Ingrese usuario: Pon <0> para cancelar")
            user_admin = input()
            print("Ingrese contraseña:")
            contraseña_admin = input()

            if user_admin == usuario and contraseña_admin == contraseña:
                while True:
                    print("Bienvenido a SDLG Films.\n¿Está interesado en modificar su repertorio de películas?\n\n ([1] Dar de alta nuevos artículos)\n ([2] Cambiar la cantidad de un artículo existente)\n ([3] Cambiar el precio de un artículo)\n ([0] ← Cerrar sesión)")
                    respuesta = input()

                    if respuesta == "1":
                        while True:
                            print("¿Cuál es el nombre del nuevo artículo? Cancelar con '0'")
                            nuevo_articulo = input()
                            if nuevo_articulo == "0":
                                break
                            peliculas_cantidad[nuevo_articulo] = "1"
                            print("¿Cuánto costará este artículo?")
                            precio = int(input())
                            peliculas_precio[nuevo_articulo] = precio

                    elif respuesta == "2":
                        while True:
                            print("¿Qué quieres hacer?\n\n ([1] Poner la cantidad de artículos existentes de una pelicula directamente)\n ([2] Restarle al total)\n ([3] Sumarle al total)\n ([4] Quitar un producto)\n ([0] ← Regresar)")
                            respuesta = input()

                            if respuesta == "1":
                                while True:
                                    print("Estas son las peliculas que tienes:")
                                    for i,j in peliculas_cantidad.items():
                                        print(i,": ",j)
                                    print("¿Cuál es la pelicula que quieres modificar? Cancelar con <0>")
                                    modificar_pelicula = input()
                                    if modificar_pelicula == "0":
                                        break
                                    if modificar_pelicula in peliculas_cantidad:
                                        print("¿Cuál es la cantidad que tienes en la tienda?")
                                        cantidad_producto = int(input())
                                        peliculas_cantidad[modificar_pelicula] = cantidad_producto
                                    else:
                                        print("La película que escribiste no está guardada. Tienes que iniciar esa película antes de modificarla. En caso contrario vuelva a intentarlo.")

                            elif respuesta == "2":
                                while True:
                                    print("Estás son las películas:")
                                    for i,j in peliculas_cantidad.items():
                                        print(i,": ",j)
                                    print("¿Cuál es la película que quieres modificar? Cancelar con '0'")
                                    modificar_pelicula = input()
                                    if modificar_pelicula == "0":
                                        break
                                    if modificar_pelicula in peliculas_cantidad:
                                        print("¿De cuánto es la cantidad que quieres restar a la cantidad original?")
                                        cantidad_producto = int(input())
                                        if cantidad_producto <= peliculas_cantidad[modificar_pelicula]:
                                            peliculas_cantidad[modificar_pelicula] -= cantidad_producto
                                        else:
                                            print("Error: No hay suficientes películas en inventario. Vuelve a intentar")
                                    else:
                                        print("La película que escribiste no está guardada. Tienes que iniciar esa película antes de modificarla. En caso contrario vuelva a intentar.")

                            elif respuesta == "3":
                                while True:
                                    print("Estás son las películas:")
                                    for i,j in peliculas_cantidad.items():
                                        print(i,": ",j)
                                    print("¿Cuál es la película que quieres modificar? Cancelar con '0'")
                                    modificar_pelicula = input()
                                    if modificar_pelicula == "0":
                                        break
                                    if modificar_pelicula in peliculas_cantidad:
                                        print("¿De cuánto es la cantidad que le deseas sumar a la cantidad original?")
                                        cantidad_producto = int(input())
                                        peliculas_cantidad[modificar_pelicula] += cantidad_producto
                                    else:
                                        print("La película que pusiste no está guardada. Tienes que iniciar esa película antes de modificarla. En caso contrario vuelva a intentar.")

                            elif respuesta == "4":
                                while True:
                                    print("Estás son las películas:")
                                    for i in peliculas_cantidad:
                                        print(i)
                                    print("¿Cuál es la película que deseas eliminar? Cancelar con <0>")
                                    eliminar_pelicula = input()
                                    if eliminar_pelicula == "0":
                                        break
                                    if eliminar_pelicula in peliculas_cantidad:
                                        peliculas_cantidad.pop(eliminar_pelicula)
                                        peliculas_precio.pop(eliminar_pelicula)
                                    else:
                                        print("La película que pusiste no está guardada. Tienes que iniciar esa pelicula antes de modificarla. En caso contrario vuelva a intentar.")
                            elif respuesta == "0":
                                break

                    elif respuesta == "3":
                        while True:
                            print("Estás son las películas:")
                            for i,j in peliculas_precio.items():
                                print(i,":   $",j)
                            print("¿Cuál es la película a la cual le deseas cambiar el precio? Cancelar con <0>")
                            modificar_pelicula = input()
                            if modificar_pelicula == "0":
                                break
                            if modificar_pelicula in peliculas_cantidad:
                                print("¿Cual es el nuevo precio?")
                                precio = int(input())
                                if precio > 0:
                                    peliculas_precio[modificar_pelicula] = precio
                                else:
                                    print("El número que ingresaste no es aceptable. Intenta con otro numero mayor a 0")
                            else:
                                print("La película que pusiste no esta guardada. Tienes que iniciar esa pelicula antes de modificarla. En caso contrario vuelva a intentar.")

                    elif respuesta == "0":
                        user = 0
                        break

                    else:
                        print("Error: El número que ingresaste no es válido. Intenta con otro número.")
            else:
                print("El usuario y/o contraseña está mal. Vuelva a intentar.")
    else: 
        print("Error: El tipo de usuario que ingresaste no es válido. Vuelve a intentar.")

