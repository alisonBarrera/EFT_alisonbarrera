def mostrar_menu():
    print("=== MENU PRINCIPAL ===")
    print("1. Unidades por categoría")
    print("2. Búsqueda de prendas por rango de precio")
    print("3. Actualizar precio de prenda")
    print("4. Agregar prenda")
    print("5. Eliminar prenda")
    print("6. Salir.")

def leer_opcion():
    while True:
        mostrar_menu()
        try:
            opcion = int(input("Seleccione una opción: "))
            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except:
            print("Debe seleccionar una opción válida")

def validar_texto(texto):
    texto_limpio = texto.strip()
    if texto_limpio == "" :
        return False
    else:
        return True
    

def validar_entero_mayor_cero(numero):
    try:
        valor = int(numero)
        if valor > 0 :
            return True
        else:
            return False
    except:
        return False
    
def validar_entero_mayor_igual_cero(numero):
    try:
        valor = int(numero)
        if valor >= 0 :
            return True
        else:
            return False
    except:
        return False
    
def validar_opcion_sn(opcion):
    opcion_minuscula = opcion.lower()
    if opcion_minuscula == "s" or opcion_minuscula == "n":
        return True
    else:
        return False


def buscar_codigo(codigo, prendas):
    codigo_mayuscula = codigo.upper()
    if codigo_mayuscula in prendas:
        return True
    else:
        return False


def unidades_prendas(unidades, prendas, bodega):
    total = 0
    categoria_buscada = categoria.lower()
    
    for codigo in prendas:
        datos = prendas[codigo]
        categoria_prendas = datos[1].lower()
        
        if categoria_prendas == categoria_buscada:
            datos_bodega = bodega[codigo]
            unidades = datos_bodega[1]
            total = total + unidades
            
    print("Total de unidades disponibles para la categoría " + categoria + ": " + str(total))


def busqueda_precio(p_min, p_max, prendas, bodega):
    resultados = []
    
    for codigo in bodega:
        datos_bodega = bodega[codigo]
        precio = datos_bodega[0]
        unidades = datos_bodega[1]
        
        if precio >= p_min and precio <= p_max and unidades > 0:
            datos_prendas = prendas[codigo]
            categoria = datos_prendas[0]
            resultados.append(categoria + "--" + codigo)
            
    if len(resultados) > 0:
        resultados.sort()
        for resultado in resultados:
            print(resultado)
    else:
        print("No hay prendas en ese rango de precios.")


def actualizar_precio(codigo, nuevo_precio, prendas, bodega):
    if buscar_codigo(codigo, prendas) == True:
        codigo_mayuscula = codigo.upper()
        bodega[codigo_mayuscula][0] = nuevo_precio
        return True
    else:
        return False


def agregar_prenda(categoria, precio, unidades, prendas, bodega):
    if buscar_codigo(codigo, prendas) == True:
        return False
    else:
        codigo_mayuscula = codigo.upper()
        
        
            
        prendas[codigo_mayuscula] = [codigo, nombre, categoria, talla, color, material, es_unisex]
        bodega[codigo_mayuscula] = [precio, unidades]
        return True


def eliminar_prenda(codigo, prendas, bodega):
    if buscar_codigo(codigo, prendas) == True:
        codigo_mayuscula = codigo.upper()
        del prendas[codigo_mayuscula]
        del bodega[codigo_mayuscula]
        return True
    else:
        return False



prendas = {
    'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon',
    True],
    'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
    'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester',
    True],
    'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
    'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon',
    True],
    'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon',
    False]
}

bodega = {'S001': [7990, 12],
    'S002': [19990, 0],
    'S003': [29990, 3],
    'S004': [24990, 6],
    'S005': [17990, 8],
    'S006': [14990, 2],
}


while True:
    opcion = leer_opcion()
    
    if opcion == 1:
        categoria = input("Ingrese la categoría a buscar: ")
        unidades_prendas(categoria, prendas, bodega)
        
    elif opcion == 2:
        
        try:
            p_min = int(input("Ingrese el precio mínimo: "))
            p_max = int(input("Ingrese el precio máximo: "))
            
            if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                busqueda_precio(p_min, p_max, prendas, bodega)
            else:
                print("Los precios deben ser mayores o iguales a cero y el mínimo menor o igual al máximo.")
        except:
            print("Debe ingresar valores enteros")
            
    elif opcion == 3:
        continuar = "s"
        while continuar.lower() == "s":
            codigo = input("Ingrese el código de la prenda: ")
            nuevo_precio = input("Ingrese el nuevo precio: ")
            
            if validar_entero_mayor_cero(nuevo_precio) == True:
                if actualizar_precio(codigo, int(nuevo_precio), prendas, bodega) == True:
                    print("Precio actualizado")
                else:
                    print("El código no existe")
            else:
                print("El precio debe ser un número entero mayor que cero.")
            
            continuar = input("¿Desea actualizar otro precio (s/n)? ")
            
    elif opcion == 4:
        
        codigo = input("Ingrese el codigo de la prenda: ")
        nombre = input("Ingrese el nombre de la prenda: ")
        categoria = input("Ingrese la categoría de la prenda: ")
        talla = input("Ingrese la talla de la prenda: ")
        color = input("Ingrese el color de la prenda: ")
        material = input("Ingrese el material de la prenda: ")
        es_unisex = input("Ingrese si la prenda es unisex: ")
        

        todo_valido = True
        
        if validar_texto(codigo) == False:
            print("Error: El código no puede estar vacío.")
            todo_valido = False


            
        if validar_entero_mayor_cero(precio_entero) == False:
            print("Error: El precio debe ser un entero mayor a cero.")
            todo_valido = False
            
        if validar_entero_mayor_igual_cero(unidades_entero) == False:
            print("Error: Las unidades deben ser un entero mayor o igual a cero.")
            todo_valido = False
            
        
        if todo_valido == True:
            
            precio_entero = int(precio_entero)
            unidades_entero = int(unidades_entero)
            
            se_agrego = agregar_prenda(codigo, precio_entero, unidades_entero, prendas, bodega)
            
            if se_agrego == True:
                print("Prenda agregada")
            else:
                print("El código ya existe")
                
    elif opcion == 5:
        codigo = input("Ingrese el código de la prenda a eliminar: ")
        if eliminar_prenda(codigo, prendas, bodega) == True:
            print("Prenda eliminada")
        else:
            print("El código no existe")
            
    elif opcion == 6:
        print("Programa finalizado.")
        break 

