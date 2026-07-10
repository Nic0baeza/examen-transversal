from os import system
from funciones import *
while True:
    try:
        system("pause")
        system("cls")
        print("""========== MENÚ PRINCIPAL ==========
    1. Stock por plataforma
    2. Búsqueda de juegos por rango de precio
    3. Actualizar precio de juego
    4. Agregar juego
    5. Eliminar juego
    6. Salir
    =====================================""")
        opcion = int(input("seleccione : "))
        match opcion:
            case 1:
                plataforma = input("ingrese plataforma : ")
                stock_plataforma(plataforma)
            case 2:
                p_min = int(input("ingrese precio minimo"))
                p_max = int(input("ingrese precio maximo"))
                busqueda_precio(p_min,p_max)
            case 3:
                codigo = input("Ingrese codigo : ")
                nuevo_precio = int(input("ingrese nuevo precio : "))
                actualizar_precio(codigo,nuevo_precio)
            case 4:
                codigo = input("Ingrese codigo : ")
                eliminar(codigo)
            case 5:
                codigo = input("ingrese codigo : ")
                titulo = input("Ingrese el titulo : ").strip()
                plataforma = input("ingrese la plataforma : ").strip()
                genero = input("ingrese genero : ")
                clasificacion = input("Ingrese clasificacion (E,T o M) : ")
                multiplayer = (input("el juego es multiplayer (s/n)"))
                editor = input("ingrese el editoral del juego : ").strip()
                precio = int(input("ingrese el precio del juego"))
                stock = int(input("ingrese stock del juego : "))
                agregar_juego(codigo,titulo,plataforma,genero,clasificacion,multiplayer,editor,precio,stock)
            case 6:
                print("Programa finalizado.")
                break
    except Exception as e:
        print(f"error {e}")

