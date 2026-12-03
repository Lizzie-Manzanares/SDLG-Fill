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
codigo_descuento="m"
compra="k"
while True:
    try:
        def calcular_total_compra(kilometros):
            if kilometros > 500: 
                total_compra_distancia = kilometros * 0
            elif distancia <= 500:
                total_compra_distancia = kilometros * 10
            return ( sum(peliculas_precio[pelicula] * cantidad for pelicula, cantidad in carrito.items()) * 0.16) + sum(peliculas_precio[pelicula] * cantidad for pelicula, cantidad in carrito.items()) + total_compra_distancia
    
        def calcular_subtotal():
            return sum(
                peliculas_precio[pelicula] * cantidad
                for pelicula, cantidad in carrito.items()
            )
    
        def calcular_iva():
            subtotal = calcular_subtotal()
            return subtotal * 0.16
    
        def calcular_distancia(kilometros):
            if kilometros >= 500:
                total_compra_distancia = kilometros * 0
            else:
                total_compra_distancia = kilometros * 10
            return total_compra_distancia
    
        def calcular_precio_pelicula(pelicula):
            precio = peliculas_precio[pelicula]
            cantidad = carrito[pelicula]
            return precio * cantidad
    
        def calcular_descuento(total_compra,opcion_codigo,codigo_descuento):
            if opcion_codigo == "N" or codigo_descuento=="0":
                return 0
            else:
                return total_compra * 0.10
        # Comprador
        while True:
            print(r"""
        ========================================================================================================================
    
    
            ███████╗██████╗ ██╗      ██████╗ 
            ██╔════╝██╔══██╗██║     ██╔════╝ 
            ███████╗██║  ██║██║     ██║  ███╗
            ╚════██║██║  ██║██║     ██║   ██║
            ███████║██████╔╝███████╗╚██████╔╝
            ╚══════╝╚═════╝ ╚══════╝ ╚═════╝ 
    
            ███████╗██╗██╗     ███╗   ███╗███████╗
            ██╔════╝██║██║     ████╗ ████║██╔════╝
            █████╗  ██║██║     ██╔████╔██║███████╗
            ██╔══╝  ██║██║     ██║╚██╔╝██║╚════██║
            ██║     ██║███████╗██║ ╚═╝ ██║███████║
            ╚═╝     ╚═╝╚══════╝╚═╝     ╚═╝╚══════╝
    
                * . * . SDLG FILMS . * . *
                ==========================
        """)
            print("\n         ¿Eres admin o comprador?")
            print("\n*Escribe 'admin' si eres admin o 'comprador' si eres comprador")
            print("*------------------*")
            user = input()
            print("*------------------*")
            print("\n\n========================================================================================================================")
            if user == "comprador":
                while True:
                    print("\n========================================================================================================================")
                    print("\n\n         ◇ ◆ ◇ Bienvenido a SDLG Films ◇ ◆ ◇ \n\n" "\n¿Qué película desea comprar, distinguido caballero?")
                    print("\n    Este es nuestro catálogo:\n")
                    for i, j in peliculas_cantidad.items():
                        print("✦ ",i,"  ",j,"Unidades")
                    print("\n*Escriba el nombre de la película que desee comprar, con mayúsculas.")
                    print("O escriba <0> para salir de la tienda :[\n")
                    print("*------------------*")
                    opcion_pelicula = input()
                    print("*------------------*")
                    if opcion_pelicula == "0":
                        print("Oh... Ok :(")
                        print("\n\n========================================================================================================================")
                        break
                    if opcion_pelicula in peliculas_precio:
                        print("\nEste es el precio de su película:")
                        print("$",peliculas_precio[opcion_pelicula])
                        print("\n¿Desea comprar está obra audiovisual? Escriba <Y> para sí o <N> para no.")
                        print("*------------------*")
                        confirmacion_compra = input()
                        print("*------------------*")
                        if confirmacion_compra == "Y":
                        
                            print("\n¿Cuántas copias de este producto calidad-precio desea comprar, caballero?")
                            print("*------------------*")
                            try:
                                cantidad = int(input())
                            except ValueError:
                                print("\n\n========================================================================================================================")
                                print("Error:  El simbolo que ingreso no es compatible.")
                                continue
                            print("*------------------*")
                            if cantidad <= peliculas_cantidad[opcion_pelicula]:
                                carrito[opcion_pelicula] = carrito.get(opcion_pelicula, 0) + cantidad
                                peliculas_cantidad[opcion_pelicula] -= cantidad
                                print("Se han añadido al carrito...")
                                print("\n¿Desea realizar otra compra? Escriba <Y> para sí o <N> para no.")
                                print("*------------------*")
                                confirmacion_compra_2 = input()
                                print("*------------------*")
                                if confirmacion_compra_2 == "Y":
                                    print("\n\n========================================================================================================================")
                                    continue
                                elif confirmacion_compra_2 == "N":
                                    print("\n\n========================================================================================================================")
                                    while compra!="1":
                                        print("\n========================================================================================================================")
                                        print("\n    + . + . Gracias por su confianza, distinguido caballero. :] . + . +")
                                        print("\nEste es el total de su compra:\n","☾ ⋆ $", sum(peliculas_precio[pelicula] * cantidad for pelicula, cantidad in carrito.items()),"⋆ ☽")
                                        print("\n¿Desea confirmar la compra de está estimada obra audiovisual? Escriba <Y> para sí o <N> para no.")
                                        print("*------------------*")
                                        confirmacion_compra_3 = input()
                                        print("*------------------*")
                                        if confirmacion_compra_3 == "Y":
                                        
                                            print(" *Gracias por su compra, distinguido caballero. :]")
                                            print("\n\n¿De cuánto es su distancia? Coloquelo en kilometros.")
                                            print("*------------------*")
                                            try:
                                                distancia = int(input())
                                            except ValueError:
                                                print("\n\n========================================================================================================================")
                                                print("Error: El simbolo introducido no es compatible")
                                                continue
                                            total_compra = calcular_total_compra(distancia)
                                            print("\n¿Desea utilizar algún código de descuento? Escriba <Y> para sí o <N> para no.")
                                            print("*------------------*")
                                            opcion_codigo = input() 
                                            print("*------------------*")   
                                            if opcion_codigo == "Y":
                                                codigo_descuento="m"
                                                while codigo_descuento not in ("0", "GRASA"):
                                                
                                                    print("\n========================================================================================================================")
    
                                                    print("Ingrese el código de descuento: \nEn caso de querer salir presione <0>")
                                                    print("*------------------*")
                                                    codigo_descuento = input() 
                                                    print("*------------------*")
                                                    if codigo_descuento == "GRASA":
                                                        total_descuento = (total_compra - (total_compra * 0.10))
                                                    elif codigo_descuento == "0":
                                                        total_descuento = total_compra
                                                        print("Cargando...")
                                                    else:
                                                        print("\n\n========================================================================================================================")
                                                        print("Error: No es el coodigo correcto")
                                                        continue
                                                    print("\n\n========================================================================================================================")
    
                                            elif opcion_codigo == "N":
                                                total_descuento = total_compra
    
                                                print("\n\n========================================================================================================================")
                                            else:
                                                print("Error: El simbolo que ingreso no es compatible vuelve a intentar")
                                            print(r"""
                                                    ༺══════════════༻
                                                    Resumen de compra
                                                    ༺══════════════༻
    
                                                    """)
                                            print("\n     ── Peliculas ──\n")
                                            for i, p in carrito.items():
                                                print(i," ", p,"Unidades    $", calcular_precio_pelicula(i))
                                            print("\n──────────────────────────────────────")
                                            print("\nPrecio por envio: $", calcular_distancia(distancia))
                                            print("IVA: $", calcular_iva())
                                            print("Descuento: $", calcular_descuento(total_compra,opcion_codigo,codigo_descuento))
                                            print("Su subtotal es de", total_compra)
                                            print("\n──────────────────────────────────────")
    
                                            print("\nTotal: $", total_descuento)
                                            print("\n\n========================================================================================================================")
                                            compra="1"
                                            carrito.clear()
    
    
                                        elif confirmacion_compra_3 == "N":
                                            print("\n¿Quieres salir? Escriba <Y> para sí o <N> para no.")
                                            print("*------------------*")
                                            confirmacion_compra = input()
                                            print("*------------------*")
                                            if confirmacion_compra == "Y":
                                                print("\n\n========================================================================================================================")
                                                print("Saliendo...")
                                                break
                                            elif confirmacion_compra == "N":
                                                print("\n\n========================================================================================================================")
                                                print("Reiniciando...")
                                                continue
                                            else:
                                                print("\n\n========================================================================================================================")
                                                print("Error: Vuelva a intentar.")
                                                continue
                                            
                                        else:
                                            print("\n\n========================================================================================================================")
                                            print("Error: Reiniciando...")
                                            continue
                                else:
                                    print("\n\n========================================================================================================================")
                                    print("Error: Reiniciando...")
    
                            else:
                                print("\n\n========================================================================================================================")
                                print("No hay suficientes copias disponibles.")
                        elif confirmacion_compra == "N":
                            print("\n\n========================================================================================================================")
                            print("Compra cancelada...")
                        else:
                            print("\n\n========================================================================================================================")
                            print("Error: Compra cancelada...")
    
    
                    else: 
                        print("\n\n========================================================================================================================")
                        print("Error: No tenemos esa película disponible.")
    
    
            # Administrador
            elif user == "admin":
                while True:
                    print("\n\n========================================================================================================================")
                    if user == 0:
                        break
                    print("\nIngrese usuario: Pon <0> para cancelar")
                    print("*------------------*")
                    user_admin = input()
                    print("*------------------*")
                    print("\nIngrese contraseña:")
                    print("*------------------*")
                    contraseña_admin = input()
                    print("*------------------*")
    
                    if user_admin == usuario and contraseña_admin == contraseña:
                        while True:
                            print("\n\n========================================================================================================================")
                            print("       ◇ ◆ ◇ Bienvenido a SDLG Films ◇ ◆ ◇\n    ¿Está interesado en modificar su repertorio de película\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n([1] Dar de alta nuevos artículos)\n ([2] Cambiar la cantidad de un artículo existente)\n ([3] Cambiar el precio de un artículo)\n ([0] ← Cerrar sesión)")
                            print("*------------------*")
                            respuesta = input()
                            print("*------------------*")
    
                            if respuesta == "1":
                                while True:
                                    print("\n\n========================================================================================================================")
                                    print("¿Cuál es el nombre del nuevo artículo? Cancelar con '0'")
                                    print("*------------------*")
                                    nuevo_articulo = input()
                                    print("*------------------*")
                                    if nuevo_articulo == "0":
                                        break
                                    peliculas_cantidad[nuevo_articulo] = "1"
                                    print("¿Cuánto costará este artículo?")
                                    print("*------------------*")
                                    try:
                                        precio = int(input())
                                    except ValueError:
                                        print("\n\n========================================================================================================================")
                                        print("Error: El simbolo introducido no es compatible")
    
                                    peliculas_precio[nuevo_articulo] = precio
    
                            elif respuesta == "2":
                                while True:
                                    print("\n\n========================================================================================================================")
                                    print("¿Qué quieres hacer?\n\n ([1] Poner la cantidad de artículos existentes de una pelicula directamente)\n ([2] Restarle al total)\n ([3] Sumarle al total)\n ([4] Quitar un producto)\n ([0] ← Regresar)")
                                    print("*------------------*")
                                    respuesta = input()
                                    print("*------------------*")
    
                                    if respuesta == "1":
                                        while True:
                                            print("\n\n========================================================================================================================")
                                            print("Estas son las peliculas que tienes:\n")
                                            for i,j in peliculas_cantidad.items():
                                                print(i,": ",j)
                                            print("\n¿Cuál es la pelicula que quieres modificar? Cancelar con <0>")
                                            print("*------------------*")
                                            modificar_pelicula = input()
                                            print("*------------------*")
                                            if modificar_pelicula == "0":
                                                break
                                            if modificar_pelicula in peliculas_cantidad:
                                                print("¿Cuál es la cantidad que tienes en la tienda?")
                                                print("*------------------*")
                                                try:
                                                    cantidad_producto = int(input())
                                                except ValueError:
                                                    print("\n\n========================================================================================================================")
                                                    print("Error: El simbolo introducido no es compatible")
                                                print("*------------------*")
                                                peliculas_cantidad[modificar_pelicula] = cantidad_producto
                                            else:
                                                print("\n\n========================================================================================================================")
                                                print("Error: La película que escribiste no está guardada. Tienes que iniciar esa película antes de modificarla. En caso contrario vuelva a intentarlo.")
    
                                    elif respuesta == "2":
                                        while True:
                                            print("\n\n========================================================================================================================")
                                            print("Estás son las películas:\n")
                                            for i,j in peliculas_cantidad.items():
                                                print(i,": ",j)
                                            print("\n¿Cuál es la película que quieres modificar? Cancelar con '0'")
                                            print("*------------------*")
                                            modificar_pelicula = input()
                                            print("*------------------*")
                                            if modificar_pelicula == "0":
                                                break
                                            if modificar_pelicula in peliculas_cantidad:
                                                print("\n¿De cuánto es la cantidad que quieres restar a la cantidad original?")
                                                print("*------------------*")
                                                try:
                                                    cantidad_producto = int(input())
                                                except ValueError:
                                                    print("\n\n========================================================================================================================")
                                                    print("Error: El simbolo introducido no es compatible")
                                                print("*------------------*")
                                                if cantidad_producto <= peliculas_cantidad[modificar_pelicula]:
                                                    peliculas_cantidad[modificar_pelicula] -= cantidad_producto
                                                else:
                                                    print("\n\n========================================================================================================================")
                                                    print("Error: No hay suficientes películas en el inventario. Vuelve a intentar")
                                            else:
                                                print("\n\n========================================================================================================================")
                                                print("Error: La película que escribiste no está guardada. Tienes que iniciar esa película antes de modificarla. En caso contrario vuelva a intentar.")
    
                                    elif respuesta == "3":
                                        while True:
                                            print("\n\n========================================================================================================================")
                                            print("Estás son las películas:\n")
                                            for i,j in peliculas_cantidad.items():
                                                print(i,": ",j)
                                            print("\n¿Cuál es la película que quieres modificar? Cancelar con '0'")
                                            print("*------------------*")
                                            modificar_pelicula = input()
                                            print("*------------------*")
                                            if modificar_pelicula == "0":
                                                break
                                            if modificar_pelicula in peliculas_cantidad:
                                                print("\n¿De cuánto es la cantidad que le deseas sumar a la cantidad original?")
                                                print("*------------------*")
                                                try:
                                                    cantidad_producto = int(input())
                                                except ValueError:
                                                    print("\n\n========================================================================================================================")
                                                    print("Error: El simbolo introducido no es compatible")
                                                print("*------------------*")
                                                peliculas_cantidad[modificar_pelicula] += cantidad_producto
                                            else:
                                                print("\n\n========================================================================================================================")
                                                print("Error: La película que pusiste no está guardada. Tienes que iniciar esa película antes de modificarla. En caso contrario vuelva a intentar.")
    
                                    elif respuesta == "4":
                                        while True:
                                            print("\n\n========================================================================================================================")
                                            print("Estás son las películas:\n")
                                            for i in peliculas_cantidad:
                                                print(i)
                                            print("\n¿Cuál es la película que deseas eliminar? Cancelar con <0>")
                                            print("*------------------*")
                                            eliminar_pelicula = input()
                                            print("*------------------*")
                                            if eliminar_pelicula == "0":
                                                break
                                            if eliminar_pelicula in peliculas_cantidad:
                                                peliculas_cantidad.pop(eliminar_pelicula)
                                                peliculas_precio.pop(eliminar_pelicula)
                                            else:
                                                print("\n\n========================================================================================================================")
                                                print("Error: La película que pusiste no está guardada. Tienes que iniciar esa pelicula antes de modificarla. En caso contrario vuelva a intentar.")
                                    elif respuesta == "0":
                                        break
                                    
                            elif respuesta == "3":
                                while True:
                                    print("\n\n========================================================================================================================")
                                    print("Estás son las películas:\n")
                                    for i,j in peliculas_precio.items():
                                        print(i,":   $",j)
                                    print("\n¿Cuál es la película a la cual le deseas cambiar el precio? Cancelar con <0>")
                                    print("*------------------*")
                                    modificar_pelicula = input()
                                    print("*------------------*")
                                    if modificar_pelicula == "0":
                                        break
                                    if modificar_pelicula in peliculas_cantidad:
                                        print("\n¿Cual es el nuevo precio?")
                                        print("*------------------*")
                                        try:
                                            precio = int(input())
                                            print("*------------------*")
                                        except ValueError:
                                            print("\n\n========================================================================================================================")
                                            print("Error: El simbolo introducido no es compatible")
    
                                        if precio > 0:
                                            peliculas_precio[modificar_pelicula] = precio
                                        else:
                                            print("\n\n========================================================================================================================")
                                            print("Error: El número que ingresaste no es aceptable. Intenta con otro numero mayor a 0")
                                    else:
                                        print("\n\n========================================================================================================================")
                                        print("Error: La película que pusiste no esta guardada. Tienes que iniciar esa pelicula antes de modificarla. En caso contrario vuelva a intentar.")
    
                            elif respuesta == "0":
                                user = 0
                                break
                            
                            else:
                                print("\n\n========================================================================================================================")
                                print("Error: El número que ingresaste no es válido. Intenta con otro número.")
                    else:
                        print("\n\n========================================================================================================================")
                        print("Error: El usuario y/o contraseña está mal. Vuelva a intentar.")
            else: 
                print("\n\n========================================================================================================================")
                print("Error: El tipo de usuario que ingresaste no es válido. Vuelve a intentar.")
    except:
        print("Error: No conocido vuelva a intentar")
        continue
    