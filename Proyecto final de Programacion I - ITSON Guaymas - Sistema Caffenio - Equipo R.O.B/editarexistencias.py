import tkinter as tk
from tkinter import messagebox
import datos_caffenio as dc

def abrir_editar_existencias(parent):
    win=tk.Toplevel(parent)
    win.title("Editar existencias")
    win.geometry("560x480")
    win.configure(bg="ghost white")
    win.grab_set()

    tk.Label(win,text="Editar existencias de productos",fg="salmon4",bg="LightYellow2",font=("Arial",12,"bold")).pack(pady=(10,6))

    cont=tk.Frame(win,bg="ghost white")
    cont.pack(fill="both",expand=True,padx=15,pady=5)

    canvas=tk.Canvas(cont,bg="ghost white",highlightthickness=0)
    sb=tk.Scrollbar(cont,orient="vertical",command=canvas.yview)
    canvas.configure(yscrollcommand=sb.set)
    sb.pack(side="right",fill="y")
    canvas.pack(side="left",fill="both",expand=True)

    frame_lista=tk.Frame(canvas,bg="ghost white")
    vid=canvas.create_window((0,0),window=frame_lista,anchor="n")
    frame_lista.bind("<Configure>",lambda e:canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.bind("<Configure>",lambda e:canvas.itemconfig(vid,width=e.width))

    productos=dc.cargar_productos()
    campos={}

    for nombre,info in productos.items():
        tarjeta=tk.Frame(frame_lista,bg="ivory2",bd=2,relief="groove",padx=10,pady=8)
        tarjeta.pack(fill="x",pady=6)
        tk.Label(tarjeta,text=nombre.capitalize(),bg="ivory2",fg="salmon4",font=("Arial",11,"bold")).pack(anchor="w")

        fila=tk.Frame(tarjeta,bg="ivory2")
        fila.pack(anchor="w",pady=4)

        if info["tipo"]=="cafe":
            campos[nombre]={}
            for tam in ("Chico","Mediano","Grande"):
                tk.Label(fila,text=f"{tam}:",bg="ivory2").pack(side="left",padx=(0,3))
                e=tk.Entry(fila,width=6,justify="center")
                e.insert(0,str(info["existencias"][tam]))
                e.pack(side="left",padx=(0,10))
                campos[nombre][tam]=e
        else:
            tk.Label(fila,text="Existencias:",bg="ivory2").pack(side="left",padx=(0,3))
            e=tk.Entry(fila,width=8,justify="center")
            e.insert(0,str(info["existencias"]))
            e.pack(side="left")
            campos[nombre]=e

    def guardar_cambios():
        for nombre,info in productos.items():
            if info["tipo"]=="cafe":
                for tam in ("Chico","Mediano","Grande"):
                    val=campos[nombre][tam].get().strip()
                    if not val.isdigit():
                        messagebox.showerror("Error",f"Valor inválido en {nombre} ({tam}).",parent=win)
                        return
                    info["existencias"][tam]=int(val)
            else:
                val=campos[nombre].get().strip()
                if not val.isdigit():
                    messagebox.showerror("Error",f"Valor inválido en {nombre}.",parent=win)
                    return
                info["existencias"]=int(val)

        dc.guardar_productos(productos)
        messagebox.showinfo("Guardado","Existencias actualizadas correctamente.",parent=win)
        win.destroy()

    tk.Button(win,text="Guardar cambios",bg="lime green",fg="white",font=("Arial",11,"bold"),padx=16,pady=6,command=guardar_cambios).pack(pady=10)