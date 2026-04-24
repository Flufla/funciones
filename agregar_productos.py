def AgregarProducto(nombre, marca, precio):
    producto = f'{nombre} {marca} {precio}'
    print(f'se agregado {producto} al inventario')
    
# llamamos la funcion argumentos
AgregarProducto('Teclado', 'Microsoft', 22500)
AgregarProducto('Mouse', 'HP', 15900)
AgregarProducto('Monitor', 'Asus', 185000)