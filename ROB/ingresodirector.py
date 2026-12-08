import tkinter as tk
from tkinter import messagebox
import datos_caffenio as dc
import estadisticasventa
import opinionescomu
import trabajadores
import editcupones

def abrir_menu_director(parent,director_actual):
    win=tk.Toplevel(parent)
    win.title("Menú Director - CAFFENIO")
    win.geometry("460x420")
    win.configure(bg="ghost white")

    tk.Label(win,text=f"Bienvenido, {director_actual['nombre']}",fg="salmon4",bg="LightYellow2",font=("Arial",14,"bold"),padx=12,pady=6).pack(pady=(20,15))

    tk.Button(win,text="Estadísticas de ventas",bg="salmon4",fg="white",font=("Arial",11,"bold"),width=26,pady=7,command=lambda:estadisticasventa.abrir_estadisticas(win)).pack(pady=6)
    tk.Button(win,text="Opiniones de la comunidad",bg="salmon4",fg="white",font=("Arial",11,"bold"),width=26,pady=7,command=lambda:opinionescomu.abrir_opiniones(win)).pack(pady=6)
    tk.Button(win,text="Administrar trabajadores",bg="salmon4",fg="white",font=("Arial",11,"bold"),width=26,pady=7,command=lambda:trabajadores.abrir_trabajadores(win,director_actual)).pack(pady=6)
    tk.Button(win,text="Administrar cupones",bg="salmon4",fg="white",font=("Arial",11,"bold"),width=26,pady=7,command=lambda:editcupones.abrir_cupones(win)).pack(pady=6)
    tk.Button(win,text="Salir",bg="gray35",fg="white",font=("Arial",11,"bold"),width=26,pady=7,command=win.destroy).pack(pady=(14,6))

def abrir_ingreso_director(parent):
    win=tk.Toplevel(parent)
    win.title("Ingreso de Director - CAFFENIO")
    win.geometry("380x280")
    win.configure(bg="ghost white")
    win.grab_set()

    tk.Label(win,text="Acceso Director",fg="salmon4",bg="LightYellow2",font=("Arial",13,"bold")).pack(pady=(15,10))

    tk.Label(win,text="Número clave de director:",bg="ghost white",font=("Arial",10,"bold")).pack()
    in_clave=tk.Entry(win,width=25,justify="center")
    in_clave.pack(pady=5)

    tk.Label(win,text="Contraseña:",bg="ghost white",font=("Arial",10,"bold")).pack(pady=(8,0))
    in_pass=tk.Entry(win,width=25,justify="center",show="*")
    in_pass.pack(pady=5)

    def iniciar_sesion():
        clave=in_clave.get().strip()
        pwd=in_pass.get().strip()
        for d in dc.cargar_directores():
            if d["clave"]==clave and d["password"]==pwd:
                win.destroy()
                abrir_menu_director(parent,d)
                return
        messagebox.showerror("Error de acceso","Clave o contraseña incorrecta.",parent=win)

    tk.Button(win,text="Iniciar sesión",bg="gray20",fg="white",font=("Arial",11,"bold"),padx=15,pady=6,command=iniciar_sesion).pack(pady=18)