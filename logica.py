# logica.py: los cálculos y los textos de tu app.
# La app muestra lo que guardes en las variables de este archivo.
# No necesitas cambiar app.py.
# Solo ciclos, condicionales, listas y funciones.

from datos import cargar


# ==============================================================
# TU BASE DE DATOS
# ==============================================================

ARCHIVO = "empleo_ingresos_juarez.csv"

filas = cargar(ARCHIVO)


# ==============================================================
# TU APP
# ==============================================================

nombre_app = "Radar Laboral del Norte"
descripcion_app = "Comparativa de ingresos, formalidad y oportunidades en Juárez, Chihuahua y Monterrey."

persona = "sofia, estudiante de ultimo semestre de ingenieria."
quien_es = "Esta por egresar de la universidad en Ciudad Juárez y evalua ofertas laborales buscando estabilidad y un buen salario inicial."
decision = "Elegir en que ciudad y sector industrial le conviene buscar su primer empleo profesional."


# ==============================================================
# PREGUNTA 1
# ==============================================================

pregunta_1 = "¿En que sector pagan mejor a los recien egresados en Juárez?"

# ---------- Funciones auxiliares ----------
def obtener_sectores_egresados_juarez():
    sectores=[]
    for fila in filas:
        if(
            fila["ciudad"]=="Juárez"
            and fila["nivel_escolar"]=="Licenciatura"
            and fila["edad"] is not None
            and 21 <= fila ["edad"] <= 25
            and fila["ingreso_mensual"] is not None
            and fila["sector"] != "No especificado"
        ):
            if fila["sector"] not in sectores:
                sectores.append(fila["sector"])
    return sectores
def promedio_sector_egresados (sector_objetivo):
    suma=0
    cantidad=0
    for fila in filas:
        if (
            fila["ciudad"]=="Juárez"
            and fila["nivel_escolar"] =="Licenciatura"
            and 21 <= fila["edad"] <=25
            and fila["ingreso_mensual"] is not None
            and fila["sector"] == sector_objetivo
        ):
            suma += fila["ingreso_mensual"]
            cantidad += 1
    if cantidad == 0:
        return 0
    return round (suma / cantidad, 2)
            
# ---------- Respuesta ----------
def calcular_respuesta_1():
    sectores = obtener_sectores_egresados_juarez()
    mejor_sector = ""
    mayor_promedio = -1
    for sector in sectores:
        prom = promedio_sector_egresados(sector)
        if prom > mayor_promedio:
            mayor_promedio = prom
            mejor_sector = sector
    return f"{mejor_sector} (${mayor_promedio:,.2f} MXN al mes)"
    
respuesta_1 = calcular_respuesta_1()

# ---------- Gráfica (opcional, puntos extra) ----------
titulo_grafica_1 = "Sueldo mensual promedio para recien egresados en Juarez, por sector (MXN)"
opciones_grafica_1 = obtener_sectores_egresados_juarez()


def calcular_valores_grafica_1(opciones):
    valores = []
    for opcion in opciones:
        valores.append(promedio_sector_egresados(opcion))
    return valores

valores_grafica_1 = calcular_valores_grafica_1(opciones_grafica_1)

# ---------- Cómo se calculó ----------
pasos_1 = [
    "Se filtraron las filas donde ciudad es Juarez, nivel_escolar es Licenciadura y la edada esta entre 21 y 25 años.",
    "Se descartaron los registros con ingreso_mensual vacio.",
    "Se agruparon los registros por sector y se dividio la suma de ingresos entre el total de personas de cada sector"
    "Se compararon los promedios de cada sector de mayor a menor para encontrar el mejor pagado",
]

# ==============================================================
# PREGUNTA 2
# ==============================================================

# Igual que en la pregunta 1.
pregunta_2 = "¿Conviene mas entrar a una empresa grande o a una chica si busco seguro y buen sueldo?"

# ---------- Funciones auxiliares ----------
def obtener_tamanos_empresa():
    tamanos = []
    for fila in filas:
        if(
            fila["ciudad"] == "Juárez"
            and fila["nivel_escolar"] == "Licenciatura"
            and fila["ingreso_mensual"] is not None
            and fila["seguridad_social"] != "No especificado"
            and fila["tamano_empresa"] != "No especificado"
        ):
            if fila["tamano_empresa"] not in tamanos:
                tamanos.append(fila["tamano_empresa"])
    return tamanos
def stats_por_tamano(tamano_objetivo):
    suma_ingreso = 0
    total = 0
    con_seguro = 0
    seguros_validos = ["IMSS", "ISSSTE", "Otra institución"]
    for fila in filas:
        if(
            fila["ciudad"] == "Juárez"
            and fila["nivel_escolar"] == "Licenciatura"
            and fila["ingreso_mensual"] is not None
            and fila["seguridad_social"] != "No especificado"
            and fila["tamano_empresa"] == tamano_objetivo
        ):
            suma_ingreso += fila["ingreso_mensual"]
            total += 1
            if fila["seguridad_social"] in seguros_validos:
               con_seguro += 1
    if total == 0:
        return 0, 0
    promedio_sueldo = round(suma_ingreso / total, 2)
    porcentaje_seguro = round((con_seguro / total) * 100, 1)
    return promedio_sueldo, porcentaje_seguro
    
# ---------- Respuesta ----------
def calcular_respuesta_2():
    tamanos = obtener_tamanos_empresa()
    mejor_tamano = ""
    mejor_puntaje = -1
    detalle_mejor = ""
    for tamano in tamanos:
        sueldo,pct_seguro = stats_por_tamano (tamano)
        if pct_seguro > mejor_puntaje:
            mejor_puntaje = pct_seguro
            mejor_tamano = tamano
            detalle_mejor = f"${sueldo:,.2f} MXN promedio y {pct_seguro}% con seguro"
    return f"{mejor_tamano} ({detalle_mejor})"

respuesta_2 = calcular_respuesta_2()

# ---------- Gráfica (opcional, puntos extra) ----------
titulo_grafica_2 = "Porcentaje de profesionistas con seguridad social en Juárez, por tamaño de empresa"

opciones_grafica_2 = obtener_tamanos_empresa()

def calcular_valores_grafica_2(opciones):
    valores = []
    for opcion in opciones:
       sueldo, pct_seguro= stats_por_tamano(opcion)
       valores.append(pct_seguro)
    return valores

valores_grafica_2 = calcular_valores_grafica_2(opciones_grafica_2)

# ---------- Cómo se calculó ----------
pasos_2 = [
    "Se seleccionaros las filas de juárez con nivel_escolar igual a Licenciatura, decartando ingreso_mensual vacio y seguridad_social en No especificado.",
    "Se separaron los registros segun el tamaño de la empresa.",
    "Para cada grupo se calculo el sueldo mensual promedio y el porcentajede trabajadores con IMSS, ISSSTE u Otra instutucion.",
    "Se compararon ambos indicadores para identificar que tamaño de emprersa ofrece mejores condiciones.",
]


# ==============================================================
# PREGUNTA 3
# ==============================================================

# Igual que en la pregunta 1.
pregunta_3 = "¿Cuanto es lo minimi que deberia aceptar de sueldo en un empleo formalen Juarez?"

# ---------- Funciones auxiliares ----------
def obtener_ciudades_disponibles():
    ciudades = []
    for fila in filas:
        if (
            fila["ciudad"] is not None
            and fila["ciudad"] != "No especificado"
            and fila["nivel_escolar"] == "Licenciatura"
            and fila["ingreso_mensual"] is not None
        ):
            if fila["ciudad"] not in ciudades:
                ciudades.append(fila["ciudad"])
    return ciudades
def promedio_sueldo_ciudad(ciudad_objetivo):
    suma = 0
    cantidad = 0
    for fila in filas:
        if(
            fila["ciudad"] == ciudad_objetivo
            and fila["nivel_escolar"] == "Licenciatura"
            and fila["edad"] <= 25
            and fila["ingreso_mensual"] is not None
        ):
            suma += fila["ingreso_mensual"]
            cantidad += 1
    if cantidad == 0:
        return 0
    return round(suma / cantidad, 2)
      
# ---------- Respuesta ----------
def calcular_respuesta_3():
    sueldo_juarez = promedio_sueldo_ciudad("Juárez")
    sueldo_minimo_sugerido = round(sueldo_juarez * 0.85, 2)
    return f"Al menos ${sueldo_minimo_sugerido:,.2f} MXN al mes (el promedio en Juárez es ${sueldo_juarez:,.2f} MXN)"

respuesta_3 = calcular_respuesta_3()

# ---------- Gráfica (opcional, puntos extra) ----------
titulo_grafica_3 = "Sueldo mensual promedio para recien agresados de licenciatura por ciudad (MXN)"

opciones_grafica_3 = obtener_ciudades_disponibles()

def calcular_valores_grafica_3(opciones):
    valores = []
    for opcion in opciones:
        valores.append(promedio_sueldo_ciudad(opcion))
    return valores

valores_grafica_3 = calcular_valores_grafica_3(opciones_grafica_3)

# ---------- Cómo se calculó ----------
pasos_3 = [
    "Se filtraron los registros con nivel_escolar igual a Licenciatura, edad entre 21 y 25 años e ingreso_mensual valido.",
    "Se calculo el sueldo mensual promedio de los recien egresados en Ciudad Juárez.",
    "Se establecio como referencia minima razonable en 85% del promedio local para evaluar ofertas iniciales.",
    "Se comparo el promedio de Juárez contra el resto de las ciudades registradas en la base de datos.", 
]
