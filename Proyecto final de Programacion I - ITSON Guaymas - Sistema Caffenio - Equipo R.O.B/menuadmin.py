import tkinter as tk
import anadirproducto
import eliminarproducto
import editarexistencias

def abrir_menu_admin(parent,nombre_trabajador):
    win=tk.Toplevel(parent)
    win.title("Menú Administrador - CAFFENIO")
    win.geometry("700x360")
    win.configure(bg="ghost white")

    tk.Label(win,text=f"Bienvenido, {nombre_trabajador}",fg="salmon4",bg="LightYellow2",font=("Arial",14,"bold"),padx=12,pady=6).pack(pady=(20,15))

    tk.Button(win,text="Añadir producto",bg="forest green",fg="white",font=("Arial",11,"bold"),width=22,pady=7,command=lambda:anadirproducto.abrir_anadir_producto(win)).pack(pady=6)
    tk.Button(win,text="Eliminar producto",bg="red3",fg="white",font=("Arial",11,"bold"),width=22,pady=7,command=lambda:eliminarproducto.abrir_eliminar_producto(win)).pack(pady=6)
    tk.Button(win,text="Editar existencias",bg="salmon4",fg="white",font=("Arial",11,"bold"),width=22,pady=7,command=lambda:editarexistencias.abrir_editar_existencias(win)).pack(pady=6)
    tk.Button(win,text="Cerrar sesión",bg="gray35",fg="white",font=("Arial",11,"bold"),width=22,pady=7,command=win.destroy).pack(pady=(14,6))
