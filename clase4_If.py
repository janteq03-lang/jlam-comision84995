edad = 18
antiguedad = 3
ingreso = 2501
ingreso_minimo_sin_antiguedad = 4000


if edad >= 18:
    if antiguedad >= 3:
        if ingreso > 2500:
            print ("CREDITO APROBADO")
        else: print("CREDITO DENEGADO")
    else: print("CREDITO DENEGADO")
else: print("CREDITO DENEGADO")    