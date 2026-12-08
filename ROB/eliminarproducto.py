import tkinter as tk
from tkinter import messagebox
import datos_caffenio as dc

def abrir_eliminar_producto(parent):
    win=tk.Toplevel(parent)
    win.title("Eliminar producto")
    win.geometry("500x440")
    win.configure(bg="ghost white")
    win.grab_set()

    tk.Label(win,text="Eliminar productos del menú",fg="salmon4",bg="LightYellow2",font=("Arial",12,"bold")).pack(pady=(10,6))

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

    def confirmar_eliminar(nombre):
        modal=tk.Toplevel(win)
        modal.title("Confirmar eliminación")
        modal.geometry("340x140")
        modal.configure(bg="ghost white")
        modal.grab_set()

        tk.Label(modal,text=f"¿Seguro que deseas eliminar '{nombre.capitalize()}'?",bg="ghost white",font=("Arial",10,"bold")).pack(pady=(20,12))
        btns=tk.Frame(modal,bg="ghost white")
        btns.pack()

        def si():
            productos=dc.cargar_productos()
            productos.pop(nombre,None)
            dc.guardar_productos(productos)
            modal.destroy()
            renderizar()
            messagebox.showinfo("Eliminado",f"Se eliminó {nombre.capitalize()}.",parent=win)

        tk.Button(btns,text="Sí",bg="lime green",fg="white",width=8,font=("Arial",10,"bold"),command=si).pack(side="left",padx=8)
        tk.Button(btns,text="No",bg="red3",fg="white",width=8,font=("Arial",10,"bold"),command=modal.destroy).pack(side="left",padx=8)

    def renderizar():
        for w in frame_lista.winfo_children():
            w.destroy()
        productos=dc.cargar_productos()
        for nombre,info in productos.items():
            fila=tk.Frame(frame_lista,bg="ivory2",bd=2,relief="groove",padx=10,pady=8)
            fila.pack(fill="x",pady=5)
            tipo_txt="Café (3 tamaños)" if info["tipo"]=="cafe" else "Otro producto"
            tk.Label(fila,text=f"{nombre.capitalize()}  -  {tipo_txt}",bg="ivory2",font=("Arial",10,"bold")).pack(side="left")
            tk.Button(fila,text="Eliminar",bg="red3",fg="white",font=("Arial",9,"bold"),command=lambda n=nombre:confirmar_eliminar(n)).pack(side="right")

    renderizar()