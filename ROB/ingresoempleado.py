import tkinter as tk
from tkinter import messagebox
import datos_caffenio as dc
import menuadmin

def abrir_ingreso_empleado(parent):
    win=tk.Toplevel(parent)
    win.title("Ingreso de Trabajador - CAFFENIO")
    win.geometry("380x280")
    win.configure(bg="ghost white")
    win.grab_set()

    tk.Label(win,text="Acceso Trabajador",fg="salmon4",bg="LightYellow2",font=("Arial",13,"bold")).pack(pady=(15,10))

    tk.Label(win,text="Número clave de trabajador:",bg="ghost white",font=("Arial",10,"bold")).pack()
    in_clave=tk.Entry(win,width=25,justify="center")
    in_clave.pack(pady=5)

    tk.Label(win,text="Contraseña:",bg="ghost white",font=("Arial",10,"bold")).pack(pady=(8,0))
    in_pass=tk.Entry(win,width=25,justify="center",show="*")
    in_pass.pack(pady=5)

    def iniciar_sesion():
        clave=in_clave.get().strip()
        pwd=in_pass.get().strip()
        trabajadores=dc.cargar_trabajadores()
        for t in trabajadores:
            if t["clave"]==clave and t["password"]==pwd:
                win.destroy()
                menuadmin.abrir_menu_admin(parent,t["nombre"])
                return
        messagebox.showerror("Error de acceso","Clave o contraseña incorrecta.",parent=win)

    tk.Button(win,text="Iniciar sesión",bg="salmon4",fg="white",font=("Arial",11,"bold"),padx=15,pady=6,command=iniciar_sesion).pack(pady=18)