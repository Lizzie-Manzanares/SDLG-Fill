peliculas_precio = {
    "El arqui Juve3D vs el boiler": 900,
    "La maravillosa vida de aimep3 volumen 1 la saga de recetas": 100000000000,
    "La maravillosa vida de aimep3 volumen 2 la saga del kbezuko": 10000000,
    "La vida de Chris Chan director's cut": 9000000,
    "Lupita tiktok y sus 30 pesos": 50,
    "USB mágico": 90000000
}

peliculas_cantidad={
    "El arqui Juve3D vs el boiler": 9,
    "La maravillosa vida de aimep3 volumen 1 la saga de recetas": 1,
    "La maravillosa vida de aimep3 volumen 2 la saga del kbezuko": 1,
    "La vida de Chris Chan director's cut": 9,
    "Lupita tiktok y sus 30 pesos": 5,
    "USB mágico": 9
}

carrito = {}

contraseña = "001122"
usuario="Pollito Pio"

# Comprador
while True:
    print("¿Eres admin o comprador?")
    print("Escribe 'admin' si eres admin o 'comprador' si eres comprador")
    user = input()

    if user == "comprador":
        while True:
            print("Bienvenido a SDLG Films, ¿qué pelí quiere comprar, distinguido caballero?")
            for i in peliculas_precio:
                print(i)
            print("Escriba el nombre de la película que quiera comprar, con mayúsculas y todo.")
            print("O escriba '0' para salir de la tiendita :[")
            input_peli = input()
            if input_peli == "0":
                print("Oh... Ok :(")
                break
            if input_peli in peliculas_precio:
                print("Este es el precio de su película")
                print(peliculas_precio[input_peli])
                print("¿Desea comprar esta obra audiovisual? Escriba Y para sí o N para no.")
                confirmacion = input()
                if confirmacion == "Y":
                    print("¿Cuantas copias de este producto calidad-precio desea comprar, caballero?")
                    cantidad = int(input())
                    if cantidad <= peliculas_cantidad[input_peli]:
                        carrito[input_peli] = carrito.get(input_peli, 0) + cantidad
                        print("Se han añadido al carrito.")
                        print("¿Desea realizar otra compra? Escriba Y para sí o N para no.")
                        confirmacion2 = input()
                        if confirmacion2 == "Y":
                            continue
                        peliculas_cantidad[input_peli] -= cantidad
                        if confirmacion2 == "N":
                            print("Gracias por su confianza, distinguido caballero. :]")
                            print("Este es el precio total de su compra:", sum(peliculas_precio[peli] * cantidad for peli, cantidad in carrito.items()))
                            print("¿Desea confirmar la compra de esta obra audiovisual? Escriba Y para sí o N para no.")
                            confirmacion3 = input()
                            if confirmacion3 == "Y":
                                print("Gracias por su compra, distinguido caballero. :]")
                                break
                            else:
                                print("Compra cancelada. :[")
                                continue
                    else:
                        print("No hay suficientes copias disponibles, nimodo, pasas que cosan.")
                else:
                    print("Compra cancelada. :[")
            else: 
                print("No tenemos esa pelicula, nimodo.")

    # Administrador
    elif user == "admin":
        while True:
            if user==0:
                break
            print("Ingrese usuario")
            user_input=input()
            print("Ingrese contraseña")
            contraseña_input=input()

            if user_input == usuario and contraseña_input==contraseña:
                while True:
                    print("Bienvenido a SDLG Films, ¿Esta interesado en modificar su repertorio de peliculas?\n\n ([1] Dar de alta nuevos articulos)\n ([2] Cambiar la cantidad de un articulo existente)\n ([3] Cambiar el precio de un articulo)\n ([0] ← Cerrar sesion)")
                    respuesta = input()

                    if respuesta== "1":
                        while True:
                            print("¿Cual es el nombre del nuevo articulo? Cancelar con '0'")
                            input_peli = input()
                            if input_peli == "0":
                                break
                            peliculas_cantidad[input_peli] = "1"
                            print("¿Cuato dinero cuesta este articulo?")
                            precio=int(input())
                            peliculas_precio[input_peli]=precio

                    elif respuesta=="2":
                        while True:
                            print("¿Que quieres hacer?\n\n ([1] Poner la cantidad de articulos existentes de una pelicula directamente)\n ([2] Restarle al total)\n ([3] Sumarle al total)\n ([4] Quitar un producto)\n ([0] ← Regresar)")
                            respuesta= input()

                            if respuesta == "1":
                                while True:
                                    print("Estas son las peliculas que tienes:")
                                    for i,j in peliculas_cantidad.items():
                                        print(i,": ",j)
                                    print("¿Cual es la pelicula que quieres modificar? Cancelar con '0'")
                                    input_peli= input()
                                    if input_peli=="0":
                                        break
                                    if input_peli in peliculas_cantidad:
                                        print("¿Cual es la cantidad que tienes en la tienda?")
                                        cantidad_producto = int(input())
                                        peliculas_cantidad[input_peli] = cantidad_producto
                                    else:
                                        print("La pelicula que pusiste no esta guardada. Tienes que iniciar esa pelicula antes de modificarla. En caso contrario vuelva a intentar.")

                            elif respuesta == "2":
                                while True:
                                    print("Estas son las peliculas:")
                                    for i,j in peliculas_cantidad.items():
                                        print(i,": ",j)
                                    print("¿Cual es la pelicula que quieres modificar? Cancelar con '0'")
                                    input_peli= input()
                                    if input_peli=="0":
                                        break
                                    if input_peli in peliculas_cantidad:
                                        print("¿Cuanto es la cantidad que quieres restar de la cantidad original?")
                                        cantidad_producto = int(input())
                                        if cantidad_producto <= peliculas_cantidad[input_peli]:
                                            peliculas_cantidad[input_peli] -= cantidad_producto
                                        else:
                                            print("Error: No hay suficientes películas en inventario. Vuelve a intentar")
                                    else:
                                        print("La pelicula que pusiste no esta guardada. Tienes que iniciar esa pelicula antes de modificarla. En caso contrario vuelva a intentar.")

                            elif respuesta == "3":
                                while True:
                                    print("Estas son las peliculas:")
                                    for i,j in peliculas_cantidad.items():
                                        print(i,": ",j)
                                    print("¿Cual es la pelicula que quieres modificar? Cancelar con '0'")
                                    input_peli= input()
                                    if input_peli=="0":
                                        break
                                    if input_peli in peliculas_cantidad:
                                        print("¿Cuanto es la cantidad que quieres sumar de la cantidad original?")
                                        cantidad_producto = int(input())
                                        peliculas_cantidad[input_peli] += cantidad_producto
                                    else:
                                        print("La pelicula que pusiste no esta guardada. Tienes que iniciar esa pelicula antes de modificarla. En caso contrario vuelva a intentar.")

                            elif respuesta == "4":
                                while True:
                                    print("Estas son las peliculas:")
                                    for i in peliculas_cantidad:
                                        print(i)
                                    print("¿Cual es la pelicula que quieres eliminar? Cancelar con '0'")
                                    input_peli= input()
                                    if input_peli=="0":
                                        break
                                    if input_peli in peliculas_cantidad:
                                        peliculas_cantidad.pop(input_peli)
                                        peliculas_precio.pop(input_peli)
                                    else:
                                        print("La pelicula que pusiste no esta guardada. Tienes que iniciar esa pelicula antes de modificarla. En caso contrario vuelva a intentar.")
                            elif respuesta == "0":
                                break

                    elif respuesta=="3":
                        while True:
                            print("Estas son las peliculas:")
                            for i,j in peliculas_precio.items():
                                print(i,":   $",j)
                            print("¿Cual es la pelicula la cual le quieres cambiar el precio? Cancelar con 0")
                            input_peli= input()
                            if input_peli=="0":
                                break
                            if input_peli in peliculas_cantidad:
                                print("¿Cual es el nuevo precio?")
                                precio=int(input())
                                if precio>0:
                                    peliculas_precio[input_peli] = precio
                                else:
                                    print("El numero que ingresaste no es aceptable. Intenta con otro numero mayor a 0")
                            else:
                                print("La pelicula que pusiste no esta guardada. Tienes que iniciar esa pelicula antes de modificarla. En caso contrario vuelva a intentar.")

                    elif respuesta=="0":
                        user=0
                        break

                    else:
                        print("Error: El numero que ingresaste no es valido. Intenta con otro numero")
            else:
                print("El usuario y/o contraseña esta mal. Vuelva a intentar")
    else: 
        print("Error: El tipo de usuario que ingresaste no es valido. Vuelve a intentar")

