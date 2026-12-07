# Sistema de cafeteria con tkinter y archivos JSON
# Pantalla de inicio: boton Ventas (cliente) y boton Administrador (empleado)
# Archivos que usa (se crean solos en la misma carpeta del programa):
#   menu.json              -> productos y precios        (se lee con "r", se guarda con "w")
#   historial_ventas.json  -> una venta por linea         (se agrega con "a", se lee con "r")

import json
import os
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

CLAVE_ADMIN = "1234"

CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_MENU = os.path.join(CARPETA, "menu.json")
ARCHIVO_VENTAS = os.path.join(CARPETA, "historial_ventas.json")

MENU_INICIAL = {
    "Cafe americano": 30,
    "Capuchino": 45,
    "Latte": 50,
    "Te": 25,
    "Pan dulce": 20,
    "Pay de queso": 40,
}


# ---------- FUNCIONES DE ARCHIVOS (JSON) ----------
def cargar_menu():
    # "r": leer. Si el archivo no existe o esta danado, usa el menu inicial
    try:
        with open(ARCHIVO_MENU, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return dict(MENU_INICIAL)


def guardar_menu():
    # "w": escribir (reemplaza todo el contenido del archivo)
    with open(ARCHIVO_MENU, "w", encoding="utf-8") as archivo:
        json.dump(menu, archivo, indent=4, ensure_ascii=False)


def registrar_venta(lista_orden, total):
    # "a": agregar al final sin borrar lo anterior
    productos = []
    for producto, precio in lista_orden:
        productos.append(producto)
    venta = {
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "productos": productos,
        "total": total,
    }
    with open(ARCHIVO_VENTAS, "a", encoding="utf-8") as archivo:
        archivo.write(json.dumps(venta, ensure_ascii=False) + "\n")


def leer_ventas():
    # "r": leer el historial linea por linea
    ventas = []
    try:
        with open(ARCHIVO_VENTAS, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                if linea.strip() != "":
                    ventas.append(json.loads(linea))
    except FileNotFoundError:
        pass
    return ventas


# ---------- DATOS ----------
menu = cargar_menu()     # diccionario: producto -> precio
orden = []               # lista de tuplas (producto, precio)


# ---------- FUNCIONES DE LOGICA ----------
def calcular_total(lista):
    total = 0
    for producto, precio in lista:
        total = total + precio
    return total


# ---------- NAVEGACION ENTRE PANTALLAS ----------
def mostrar_pantalla(pantalla):
    for p in (pantalla_inicio, pantalla_ventas, pantalla_login, pantalla_admin):
        p.pack_forget()
    pantalla.pack(fill="both", expand=True)


def ir_a_inicio():
    orden.clear()
    mostrar_pantalla(pantalla_inicio)


def ir_a_ventas():
    orden.clear()
    actualizar_listas()
    actualizar_orden()
    mostrar_pantalla(pantalla_ventas)


def ir_a_login():
    entry_clave.delete(0, tk.END)
    mostrar_pantalla(pantalla_login)


# ---------- ACTUALIZAR PANTALLA ----------
def actualizar_listas():
    lista_menu.delete(0, tk.END)
    lista_admin.delete(0, tk.END)
    for nombre in menu:
        texto = f"{nombre} - ${menu[nombre]:g}"
        lista_menu.insert(tk.END, texto)
        lista_admin.insert(tk.END, texto)


def actualizar_orden():
    lista_orden.delete(0, tk.END)
    for producto, precio in orden:
        lista_orden.insert(tk.END, f"{producto} - ${precio:g}")
    etiqueta_total.config(text=f"Total: ${calcular_total(orden):g}")


def actualizar_caja():
    ventas = leer_ventas()
    total_vendido = 0
    for venta in ventas:
        total_vendido = total_vendido + venta["total"]
    etiqueta_caja.config(
        text=f"Ventas realizadas: {len(ventas)}\nTotal vendido: ${total_vendido:g}")


# ---------- VENTAS (CLIENTE) ----------
def agregar_a_orden():
    seleccion = lista_menu.curselection()
    if not seleccion:
        messagebox.showwarning("Aviso", "Selecciona un producto del menu")
        return
    nombre = list(menu)[seleccion[0]]
    orden.append((nombre, menu[nombre]))
    actualizar_orden()


def quitar_de_orden():
    seleccion = lista_orden.curselection()
    if not seleccion:
        messagebox.showwarning("Aviso", "Selecciona un producto de la orden")
        return
    orden.pop(seleccion[0])
    actualizar_orden()


def cobrar():
    if len(orden) == 0:
        messagebox.showwarning("Aviso", "La orden esta vacia")
        return
    total = calcular_total(orden)
    ticket = "Compra realizada con exito\n\n"
    for producto, precio in orden:
        ticket = ticket + f"{producto} - ${precio:g}\n"
    ticket = ticket + f"\nTotal pagado: ${total:g}"

    registrar_venta(orden, total)          # se guarda en el JSON
    messagebox.showinfo("Exito", ticket)
    ir_a_inicio()


# ---------- ADMINISTRADOR (EMPLEADO) ----------
def entrar_admin():
    if entry_clave.get() == CLAVE_ADMIN:
        actualizar_listas()
        actualizar_caja()
        mostrar_pantalla(pantalla_admin)
    else:
        messagebox.showerror("Error", "Clave incorrecta")


def cerrar_sesion():
    messagebox.showinfo("Sesion", "Sesion cerrada con exito")
    ir_a_inicio()


def guardar_producto():
    nombre = entry_nombre.get().strip()
    try:
        precio = float(entry_precio.get())
    except ValueError:
        messagebox.showerror("Error", "El precio debe ser un numero")
        return
    if nombre == "" or precio <= 0:
        messagebox.showerror("Error", "Escribe un nombre y un precio mayor a 0")
        return
    menu[nombre] = precio            # agrega el producto o actualiza su precio
    guardar_menu()
    entry_nombre.delete(0, tk.END)
    entry_precio.delete(0, tk.END)
    actualizar_listas()


def eliminar_producto():
    seleccion = lista_admin.curselection()
    if not seleccion:
        messagebox.showwarning("Aviso", "Selecciona un producto")
        return
    nombre = list(menu)[seleccion[0]]
    if messagebox.askyesno("Confirmar", f"Eliminar {nombre}?"):
        del menu[nombre]
        guardar_menu()
        actualizar_listas()


# ---------- VENTANA PRINCIPAL ----------
ventana = tk.Tk()
ventana.title("Sistema de Cafeteria")
ventana.geometry("560x440")

pantalla_inicio = tk.Frame(ventana)
pantalla_ventas = tk.Frame(ventana)
pantalla_login = tk.Frame(ventana)
pantalla_admin = tk.Frame(ventana)

# --- Pantalla de INICIO ---
tk.Label(pantalla_inicio.configure(bg="lemonchiffon3"))
tk.Label(pantalla_inicio, text="CAFETERIA", bg="sienna3", font=("Arial", 22, "bold")).pack(pady=40)
tk.Button(pantalla_inicio, text="Ventas (Cliente)", width=25, height=2,
          command=ir_a_ventas).pack(pady=10)
tk.Button(pantalla_inicio, text="Administrador (Empleado)", width=25, height=2,
          command=ir_a_login).pack(pady=10)

# --- Pantalla de VENTAS ---
tk.Label(pantalla_ventas.configure(bg="navajowhite2"))
tk.Label(pantalla_ventas, text="Menu", bg="lemonchiffon").grid(row=0, column=0, pady=5)
tk.Label(pantalla_ventas, text="Orden actual", bg="rosybrown2").grid(row=0, column=1, pady=5)

lista_menu = tk.Listbox(pantalla_ventas, width=30, height=12, exportselection=False)
lista_menu.grid(row=1, column=0, padx=10)
lista_orden = tk.Listbox(pantalla_ventas, width=30, height=12, exportselection=False)
lista_orden.grid(row=1, column=1, padx=10)

tk.Button(pantalla_ventas, text="Agregar a la orden", command=agregar_a_orden).grid(row=2, column=0, pady=5)
tk.Button(pantalla_ventas, text="Quitar de la orden", command=quitar_de_orden).grid(row=2, column=1, pady=5)

etiqueta_total = tk.Label(pantalla_ventas, text="Total: $0", font=("Arial", 14, "bold"))
etiqueta_total.grid(row=3, column=0, columnspan=2, pady=5)

tk.Button(pantalla_ventas, text="COBRAR", bg="green2", width=20, command=cobrar).grid(row=4, column=0, columnspan=2, pady=5)
tk.Button(pantalla_ventas, text="Cancelar y volver", bg="indianred3", command=ir_a_inicio).grid(row=5, column=0, columnspan=2, pady=5)

# --- Pantalla de LOGIN del administrador ---
tk.Label(pantalla_login.configure(bg="floralwhite"))
tk.Label(pantalla_login, text="Clave de administrador:").pack(pady=(60, 5))
entry_clave = tk.Entry(pantalla_login, show="*", bg="lightskyblue")
entry_clave.pack(pady=5)
tk.Button(pantalla_login, text="Entrar", width=15, command=entrar_admin).pack(pady=5)
tk.Button(pantalla_login, text="Volver", width=15, command=ir_a_inicio).pack(pady=5)

# --- Pantalla del ADMINISTRADOR ---
tk.Label(pantalla_admin.configure(bg="lightsteelblue3"))
etiqueta_caja = tk.Label(pantalla_admin, text="", font=("Arial", 11, "bold"))
etiqueta_caja.pack(pady=5)

lista_admin = tk.Listbox(pantalla_admin, width=40, height=8, exportselection=False)
lista_admin.pack()
tk.Button(pantalla_admin, text="Eliminar producto seleccionado", command=eliminar_producto).pack(pady=5)

frame_form = tk.Frame(pantalla_admin)
frame_form.pack(pady=5)
tk.Label(frame_form, text="Nombre:").grid(row=0, column=0)
entry_nombre = tk.Entry(frame_form)
entry_nombre.grid(row=0, column=1)
tk.Label(frame_form, text="Precio:").grid(row=1, column=0)
entry_precio = tk.Entry(frame_form)
entry_precio.grid(row=1, column=1)
tk.Button(frame_form, text="Guardar (agregar o actualizar)", command=guardar_producto).grid(
    row=2, column=0, columnspan=2, pady=5)

tk.Button(pantalla_admin, text="Cerrar sesion", command=cerrar_sesion).pack(pady=5)

# ---------- INICIO ----------
mostrar_pantalla(pantalla_inicio)
ventana.mainloop()