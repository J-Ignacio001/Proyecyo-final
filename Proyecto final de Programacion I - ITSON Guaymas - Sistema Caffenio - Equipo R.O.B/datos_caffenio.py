import json
import os

BASE_DIR=os.path.dirname(os.path.abspath(__file__))
RUTA_PRODUCTOS=os.path.join(BASE_DIR,"productos.json")
RUTA_CUPONES=os.path.join(BASE_DIR,"cupones.json")
RUTA_TRABAJADORES=os.path.join(BASE_DIR,"trabajadores.json")
RUTA_DIRECTORES=os.path.join(BASE_DIR,"directores.json")
RUTA_VENTAS=os.path.join(BASE_DIR,"ventas_caffenio.json")

PRODUCTOS_DEFECTO={
    "expresso":{
        "tipo":"cafe",
        "precios":{"Chico":35,"Mediano":40,"Grande":50},
        "existencias":{"Chico":8,"Mediano":6,"Grande":2}
    },
    "latte":{
        "tipo":"cafe",
        "precios":{"Chico":55,"Mediano":60,"Grande":70},
        "existencias":{"Chico":4,"Mediano":3,"Grande":5}
    },
    "capuchino":{
        "tipo":"cafe",
        "precios":{"Chico":45,"Mediano":50,"Grande":60},
        "existencias":{"Chico":12,"Mediano":3,"Grande":23}
    },
    "moka":{
        "tipo":"cafe",
        "precios":{"Chico":50,"Mediano":55,"Grande":65},
        "existencias":{"Chico":1,"Mediano":1,"Grande":0}
    }
}

CUPONES_DEFECTO={
    "ROB":0.10,
    "CAFFE25":0.25,
    "CAFFENIO2027":0.30,
    "NAVICAFF26":0.35
}

TRABAJADORES_DEFECTO=[
    {"clave":"288570","nombre":"José Ignacio Corral Hernández","password":"robmaster69"},
    {"clave":"298495","nombre":"Santiago Adrián Dueñas Chávez","password":"matabuelas3000"},
    {"clave":"288755","nombre":"Carlos Daniel Espinosa Hurtado","password":"dani1234"},
    {"clave":"287506","nombre":"Ángel Iván Hernández Maya","password":"yanpol14"}
]

DIRECTORES_DEFECTO=[
    {"clave":"206923","nombre":"Director Vinko Antonio Nevescanín Moreno","password":"doom"}
]

def _cargar_json(ruta,defecto):
    if not os.path.exists(ruta):
        _guardar_json(ruta,defecto)
        return defecto
    try:
        with open(ruta,"r",encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError,FileNotFoundError):
        _guardar_json(ruta,defecto)
        return defecto

def _guardar_json(ruta,datos):
    with open(ruta,"w",encoding="utf-8") as f:
        json.dump(datos,f,indent=4,ensure_ascii=False)

def cargar_productos():
    return _cargar_json(RUTA_PRODUCTOS,PRODUCTOS_DEFECTO)

def guardar_productos(productos):
    _guardar_json(RUTA_PRODUCTOS,productos)

def cargar_cupones():
    return _cargar_json(RUTA_CUPONES,CUPONES_DEFECTO)

def guardar_cupones(cupones):
    _guardar_json(RUTA_CUPONES,cupones)

def cargar_trabajadores():
    return _cargar_json(RUTA_TRABAJADORES,TRABAJADORES_DEFECTO)

def guardar_trabajadores(trabajadores):
    _guardar_json(RUTA_TRABAJADORES,trabajadores)

def cargar_directores():
    return _cargar_json(RUTA_DIRECTORES,DIRECTORES_DEFECTO)

def cargar_ventas():
    return _cargar_json(RUTA_VENTAS,[])

def guardar_venta(registro):
    ventas=cargar_ventas()
    ventas.append(registro)
    _guardar_json(RUTA_VENTAS,ventas)

def total_existencias_producto(info):
    if info["tipo"]=="cafe":
        return sum(info["existencias"].values())
    return info["existencias"]