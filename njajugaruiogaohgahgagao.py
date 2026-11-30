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
contraseña = "001122"
usuario="Pollito Pio"

# Comprador

print("¿Eres admin o comprador?")
print("Escribe 'admin' si eres admin o 'comprador' si eres comprador")
user = input()

if user == "comprador":
    print("Bienvenido a SDLG Films, ¿qué pelí quiere comprar, distinguido caballero?")
    for i in peliculas_precio:
        print(i)
    print("Escriba el nombre de la película que quiera comprar, con mayúsculas y todo.")
    input_peli = input()
    if input_peli in peliculas_precio:
        print("Este es el precio de su película")
        print(peliculas_precio[input_peli])
        print("¿Desea comprar esta obra audiovisual? Escriba Y para sí o N para no.")
        confirmacion = input()
        if confirmacion == "Y":
            print("Compra realizada con éxito.")
        else:
            print("Compra cancelada. :[")
    else: 
        print("No tenemos esa pelicula, nimodo.")
#Ya, falta el admin, recomiendo que le pongas contraseña ya que ps no queremos que cualquiera sea admin, ¿no? xd

# Administrador
while user == "admin":
    print("Ingrese usuatio")
    user_input=input()
    print("Ingrese contraseña")
    contraseña_input=input()
    if user_input == usuario and contraseña_input==contraseña:
        print("Bienvenido a SDLG Films, ¿Esta interesado en modificar su repertorio de peliculas?\n\n ([1] Dar de alta nuevos articulos)\n ([2] Cambiar la cantidad de un articulo existente)\n ([3] Cambiar el precio de un articulo)")
        respuesta = input()

        if respuesta== "1":
            print("¿Cual es el nombre del nuevo articulo?")
            input_peli = input()
            peliculas_cantidad[input_peli] = "1"

        elif respuesta=="2":
            print("¿Que quieres hacer?\n\n ([1] Poner la cantidad de articulos existentes en la tienda)\n ([2] Restarle la cantidad)\n ([3] Sumar cantidad)\n ([4] Quitar un producto)\n ([0] ← Regresar)")
            respuesta= input()

            if respuesta == "1":
                print("Estas son las peliculas:")
                for i in peliculas_cantidad:
                    print(i)
                print("¿Cual es la pelicula que quieres modificar?")
                input_peli= input()
                if input_peli in peliculas_cantidad:
                    print("¿Cual es la cantidad que tienes en la tienda?")
                    cantidad_producto = int(input())
                    peliculas_cantidad[input_peli] = cantidad_producto
                else:
                    print("La pelicula que pusiste no esta guardada. Tienes que iniciar esa pelicula antes de modificarla. En caso contrario vuelva a intentar.")

            elif respuesta == "2":
                print("Estas son las peliculas:")
                for i in peliculas_cantidad:
                    print(i)
                print("¿Cual es la pelicula que quieres modificar?")
                input_peli= input()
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
                print("Estas son las peliculas:")
                for i in peliculas_cantidad:
                    print(i)
                print("¿Cual es la pelicula que quieres modificar?")
                input_peli= input()
                if input_peli in peliculas_cantidad:
                    print("¿Cuanto es la cantidad que quieres sumar de la cantidad original?")
                    cantidad_producto = int(input())
                    peliculas_cantidad[input_peli] += cantidad_producto
                else:
                    print("La pelicula que pusiste no esta guardada. Tienes que iniciar esa pelicula antes de modificarla. En caso contrario vuelva a intentar.")

            elif respuesta == "4":
                print("Estas son las peliculas:")
                for i in peliculas_cantidad:
                    print(i)
                print("¿Cual es la pelicula que quieres eliminar?")
                input_peli= input()
                if input_peli in peliculas_cantidad:
                    peliculas_cantidad.pop(input_peli)
                    peliculas_precio.pop(input_peli)
                else:
                    print("La pelicula que pusiste no esta guardada. Tienes que iniciar esa pelicula antes de modificarla. En caso contrario vuelva a intentar.")
            elif respuesta == "0":
                print()

        elif respuesta=="3":
            print("Estas son las peliculas:")
            for i in peliculas_cantidad:
                print(i)
            print("¿Cual es la pelicula la cual le quieres cambiar el precio?")
            input_peli= input()
            if input_peli in peliculas_cantidad:
                print("¿Cual es el nuevo precio?")
                precio=int(input())
                if precio>0:
                    peliculas_precio[input_peli] = precio
                else:
                    print("El numero que ingresaste no es aceptable. Intenta con otro numero mayor a 0")
            else:
                print("La pelicula que pusiste no esta guardada. Tienes que iniciar esa pelicula antes de modificarla. En caso contrario vuelva a intentar.")
    else:
        print("El usuario y/o contraseña esta mal. Vuelva a intentar")

