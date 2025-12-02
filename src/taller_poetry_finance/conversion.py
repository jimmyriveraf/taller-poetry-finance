def convertir_usd_a_cop(lista_precios_usd, tasa_cambio=4100):
    precios_cop = []
    for precio in lista_precios_usd:
        nuevo_precio = precio * tasa_cambio
        precios_cop.append(nuevo_precio)
    return precios_cop
