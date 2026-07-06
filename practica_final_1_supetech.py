# PRÁCTICA FINAL 1 - SUPETECH
# ------------------------------


#1. Obtener la cotización del día del peso mexicano respecto de la moneda extranjera a convertir. 

tipo_cambio_usd_a_mex = 20.75 ## en el futuro: traer de una bd actualizada o API.
tipo_cambio_eur_a_mex = 23.00 ## en el futuro: traer de una bd actualizada o API.

# 2a. Mostrar el mensaje "Por favor, inserte la moneda de origen del artículo (EUR/USD): "

moneda_extranjera = input("Por favor, inserte la moneda de origen del artículo (EUR/USD): ")

# 2b. Mostrar el mensaje "Por favor, inserte el precio del artículo que desea calcular: "

precio_articulo_moneda_extranjera = float(input("Por favor, inserte el precio del artículo que desea calcular: "))


# 3. Realizar la conversión multiplicando el precio del artículo x la cotización obtenida + 
# Devolver el valor del artículo en pesos mexicanos al usuario para que pueda efectuar el pago adecuadamente.

if moneda_extranjera.upper() == "USD": ## upper por si el usuario inserta el dato en minúscula.
    precio_articulo_mex = precio_articulo_moneda_extranjera * tipo_cambio_usd_a_mex
    print ("El precio del artículo es: $", precio_articulo_mex)
elif moneda_extranjera == "EUR":
    precio_articulo_mex = precio_articulo_moneda_extranjera * tipo_cambio_eur_a_mex
    print( "El precio del artículo es: $", precio_articulo_mex)
else:
    print("Tipo de conversión no disponible actualmente")

#Fin del programa

'''
Comentarios:
    - Cuando quiero mostrar un mensaje:print(mensaje, resultado)
    - No olvidarse de colocar corregidores automáticos como uppercase.
    - Cuando el dato a ingresar por el usuario sea un número, no olvidarse de colocar el formato (en este caso, float).
    - El seguimiento paso a paso del algoritmo es FUNDAMENTAL:
        1. Definir la problemática: ¿Qué se pretende solucionar?
        2. Definir los pasos del Algoritmo: ¿Cómo se visualiza la solución?
        3. Escritura del pseudocódigo ¿Qué variables y fórmulas clave tiene el algoritmo?
        4. Diagrama de flujo: ¿Cuál es el paso a paso de la ejecución del programa? ¿Es coherente con lo escrito en el pseudocódigo?
        5. Código: ¿Están bien planificadas todas las etapas anteriores? Si es así, puede comenzar a escribirse el código. No descartar que sea necesario volver a fasese previas.
'''