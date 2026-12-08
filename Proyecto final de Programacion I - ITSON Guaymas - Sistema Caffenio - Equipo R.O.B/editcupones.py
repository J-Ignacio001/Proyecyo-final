import tkinter as tk
from tkinter import messagebox
import datos_caffenio as dc

def abrir_cupones(parent):
    win=tk.Toplevel(parent)
    win.title("Administrar Cupones - CAFFENIO")
    win.geometry("500x440")
    win.configure(bg="ghost white")
    win.grab_set()

    tk.Label(win,text="Administración de Cupones",fg="salmon4",bg="LightYellow2",font=("Arial",13,"bold")).pack(pady=(10,6))

    marco_add=tk.Frame(win,bg="ivory2",bd=2,relief="groove",padx=10,pady=8)
    marco_add.pack(fill="x",padx=15,pady=6)

    tk.Label(marco_add,text="Código:",bg="ivory2").pack(side="left")
    in_cod=tk.Entry(marco_add,width=14)
    in_cod.pack(side="left",padx=5)

    tk.Label(marco_add,text="Descuento (%):",bg="ivory2").pack(side="left")
    in_desc=tk.Entry(marco_add,width=8)
    in_desc.pack(side="left",padx=5)

    def crear_cupon():
        cod=in_cod.get().strip().upper()
        raw_d=in_desc.get().strip()
        if not cod or not raw_d.isdigit():
            messagebox.showerror("Error","Ingresa un código y un porcentaje entero (1 a 99).",parent=win)
            return
        porc=int(raw_d)
        if porc<=0 or porc>=100:
            messagebox.showerror("Error","El descuento debe estar entre 1% y 99%.",parent=win)
            return
        cupones=dc.cargar_cupones()
        cupones[cod]=round(porc/100,2)
        dc.guardar_cupones(cupones)
        in_cod.delete(0,"end")
        in_desc.delete(0,"end")
        renderizar()

    tk.Button(marco_add,text="Crear cupón",bg="forest green",fg="white",font=("Arial",9,"bold"),command=crear_cupon).pack(side="right")

    frame_lista=tk.Frame(win,bg="ghost white")
    frame_lista.pack(fill="both",expand=True,padx=15,pady=8)

    def eliminar_cupon(cod):
        cupones=dc.cargar_cupones()
        cupones.pop(cod,None)
        dc.guardar_cupones(cupones)
        renderizar()

    def renderizar():
        for w in frame_lista.winfo_children():
            w.destroy()
        for cod,val in dc.cargar_cupones().items():
            fila=tk.Frame(frame_lista,bg="ivory2",bd=2,relief="groove",padx=10,pady=6)
            fila.pack(fill="x",pady=4)
            tk.Label(fila,text=f"{cod}  -  {int(val*100)}% de descuento",bg="ivory2",font=("Arial",10,"bold")).pack(side="left")
            tk.Button(fila,text="Quitar",bg="red3",fg="white",font=("Arial",9,"bold"),command=lambda c=cod:eliminar_cupon(c)).pack(side="right")

    renderizar()