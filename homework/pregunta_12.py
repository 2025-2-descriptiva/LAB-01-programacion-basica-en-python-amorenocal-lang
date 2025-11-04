"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""


def pregunta_12():
    """
    Genere un diccionario que contengan como clave la columna 1 y como valor
    la suma de los valores de la columna 5 sobre todo el archivo.

    Rta/
    {'A': 177, 'B': 187, 'C': 114, 'D': 136, 'E': 324}

    """
    with open('files/input/data.csv', 'r') as file:
        sumas = {}
        for line in file:
            columns = line.strip().split('\t')
            letra = columns[0]
            diccionario = columns[4]
            pares = diccionario.split(',')
            suma_fila = 0
            for par in pares:
                valor = int(par.split(':')[1])
                suma_fila += valor
            sumas[letra] = sumas.get(letra, 0) + suma_fila
        return dict(sorted(sumas.items()))
