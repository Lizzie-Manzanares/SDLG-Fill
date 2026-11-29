peliculasxdd = {
    "El arqui Juve3D vs el boiler": 900,
    "La maravillosa vida de aimep3 volumen 1 la saga de recetas": 100000000000,
    "La maravillosa vida de aimep3 volumen 2 la saga del kbezuko": 10000000,
    "La vida de Chris Chan director's cut": 9000000,
    "Lupita tiktok y sus 30 pesos": 50,
    "USB mágico": 90000000
}
<<<<<<< HEAD
# Faltan botones para elegir si eres comprador y admin
# Comprador

# Administrador

=======

#Aca los botones :)
print("¿Eres admin o comprador?")
print("Escribe 'admin' si eres admin o 'comprador' si eres comprador")
user = input()
if user == "comprador":
    print("Bienvenido a SDLG Films, ¿qué pelí quiere comprar, distinguido caballero?")
    for i in peliculasxdd:
        print(i)
    print("Escriba el nombre de la película que quiera comprar, con mayúsculas y todo.")
    input_peli = input()
    if input_peli in peliculasxdd:
        print("Este es el precio de su película")
        print(peliculasxdd[input_peli])
        print("¿Desea comprar esta obra audiovisual? Escriba Y para sí o N para no.")
        confirmacion = input()
        if confirmacion == "Y":
            print("Compra realizada con éxito.")
        else:
            print("Compra cancelada. :[")

#Ya, falta el admin, recomiendo que le pongas contraseña ya que ps no queremos que cualquiera sea admin, ¿no? xd
>>>>>>> d1f80d3 (actualizacion del proyectito chido)
