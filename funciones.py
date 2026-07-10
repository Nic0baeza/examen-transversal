juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
}



def leer_opcion():
    centinela = True
    while centinela ==True:
        if opcion not in (1,2,3,4,5,6):
            opcion = int(input("no valida ingrese denuevo : "))
            centinela == True
        else:
            return centinela == False
    
def stock_plataforma(plataforma):
    stock = 0
    for clave,valor in juegos.items():
        if plataforma == valor[1]:
            stock +=1
    print(f"el stock es de {stock}")


def buscar_codigo(codigo):
    for tag,coste in inventario.items():
        if codigo == tag[inventario]:
            return True
        else:
            return False 
        
def actualizar_precio(codigo, nuevo_precio):
    buscar_codigo(codigo)
    while codigo == True:
        inventario.update(nuevo_precio[0])
        print("precio actualizado")
        sn = input("desea actualizar otro precio (s/n) : ")
        if sn == "s":
            pass
        if sn == "n":
            return
    if codigo == False:
        print("el codigo no existe")

def eliminar(codigo):
    buscar_codigo(codigo)
    if codigo == True:
        del inventario[codigo]
        del juegos[codigo]
        print("el juego ha sido eliminado")
    if codigo == False:
        print("el codigo no existe")

def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    buscar_codigo(codigo)
    if codigo == True:
        print("codigo ya existe")
    elif titulo:
        if not titulo.isalpha():
            print("no debe tener espacios en blanco")
    elif plataforma:
         if not plataforma.isalpha():
            print("no debe tener espacios en blanco")
    elif genero:
        if not genero.isalpha():
            print("no debe tener espacios en blanco")
    elif multiplayer:
        if multiplayer == "s":
            multiplayer = True
        elif multiplayer == "n":
            multiplayer = False
        else:
            print("opcion no valida")
    elif clasificacion:
        if clasificacion not in ("E","T","M"):
            print("error la clasificacion debe ser E,T o M")
    elif editor:
        if not editor.isalpha():
            print("no debe tener espacios en blanco")
    elif precio:
        if precio <0:
            print("el precio debe ser mayor que 0")
    elif stock:
        if stock <0:
            print("el numero debe ser mayor que cero")
    else:
        juegosn = {codigo:"codigo",titulo:"titulo",plataforma:"plataforma",clasificacion:"clasificacion",multiplayer:"multiplayer",editor:"editor"}.append(juegos)
        cantidad = {precio:"precio",stock:"stock"}.append(inventario)



def busqueda_precio(p_min, p_max):
    for clave,valor in inventario.items():
        if p_min and p_max in range(valor[1]):
            print(juegos)