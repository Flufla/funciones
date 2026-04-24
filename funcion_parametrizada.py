""" 
Son funciones que aceptan uno o mas
parametros como entrada
"""
""" un parametro es una variable dentro de la funcion
y sirve para recibir datos
"""

def Saludar(nombre, apellido):
    print('--------------------------------')
    print(f'Buenas tardes {nombre} - {apellido}!')
#llamar a la funcion
"""  
    Cuando llamamos al funcion pasamos argumentos(valores)
    que viene de las variables y estos se asignan a los parametros
"""
nombre = input('Ingrese su nombre: ')
apellido = input('Ingrese su apellido: ')

Saludar(nombre, apellido)