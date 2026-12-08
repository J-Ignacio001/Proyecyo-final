import tkinter as tk
from tkinter import messagebox
import datos_caffenio as dc

def abrir_anadir_producto(parent):
    win=tk.Toplevel(parent)
    win.title("Añadir producto")
    win.geometry("450x470")
    win.configure(bg="ghost white")
    win.grab_set()

    tk.Label(win,text="Añadir nuevo producto",fg="salmon4",bg="LightYellow2",font=("Arial",12,"bold")).pack(pady=(12,8))
    tk.Label(win,text="¿Qué tipo de producto deseas agregar?",bg="ghost white",font=("Arial",10,"bold")).pack()

    frame_tipo=tk.Frame(win,bg="ghost white")
    frame_tipo.pack(pady=8)

    frame_form=tk.Frame(win,bg="ghost white")
    frame_form.pack(fill="both",expand=True,padx=20,pady=5)

    def mostrar_form(es_cafe):
        for w in frame_form.winfo_children():
            w.destroy()

        tk.Label(frame_form,text="Nombre del producto:",bg="ghost white",font=("Arial",10,"bold")).pack()
        in_nom=tk.Entry(frame_form,width=28)
        in_nom.pack(pady=(4,10))

        entradasprecio={}
        entradasexistencias={}
        if es_cafe:
            tabla=tk.Frame(frame_form,bg="ghost white")
            tabla.pack(pady=4)
            
            tk.Label(tabla,text="Tamaño",bg="ghost white",font=("Arial",9,"bold")).grid(row=0,column=0,padx=8,pady=4)
            tk.Label(tabla,text="Precio",bg="ghost white",font=("Arial",9,"bold")).grid(row=0,column=1,padx=8,pady=4)
            tk.Label(tabla,text="Existencias",bg="ghost white",font=("Arial",9,"bold")).grid(row=0,column=2,padx=8,pady=4)
            
            for idx,tam in enumerate(("Chico","Mediano","Grande"),start=1):
                tk.Label(tabla,text=f"{tam}:",bg="ghost white",font=("Arial",9,"bold")).grid(row=idx,column=0,padx=8,pady=4,sticky="e")
                
                ep=tk.Entry(tabla,width=12,justify="center")
                ep.grid(row=idx,column=1,padx=8,pady=4)
                entradasprecio[tam]=ep
                
                ee=tk.Entry(tabla,width=12,justify="center")
                ee.grid(row=idx,column=2,padx=8,pady=4)
                entradasexistencias[tam]=ee              
        else:
            tk.Label(frame_form,text="Precio único:",bg="ghost white",font=("Arial",12,"bold")).pack()
            ep=tk.Entry(frame_form,width=15,justify="center")
            ep.pack(pady=(2,8))
            entradasprecio["unico"]=ep
            
            tk.Label(frame_form,text="Existencias:",bg="ghost white",font=("Arial",12,"bold")).pack()
            ee=tk.Entry(frame_form,width=15,justify="center")
            ee.pack(pady=(2,8))
            entradasexistencias["unico"]=ee

        frame_conf=tk.Frame(frame_form,bg="ghost white")
        datos_pendientes={}

        def validar():
            nom=in_nom.get().strip().lower()
            if not nom:
                messagebox.showerror("Error","Ingresa un nombre.",parent=win)
                return
            productos=dc.cargar_productos()
            if nom in productos:
                messagebox.showerror("Error","Ese producto ya existe.",parent=win)
                return

            if es_cafe:
                try:
                    pc=float(entradasprecio["Chico"].get())
                    pm=float(entradasprecio["Mediano"].get())
                    pg=float(entradasprecio["Grande"].get())
                except ValueError:
                    messagebox.showerror("Error","Los precios deben ser numéricos.",parent=win)
                    return
                if pc<=0 or pm<=pc or pg<=pm:
                    messagebox.showerror("Precios inválidos","Debe cumplirse: 0 < Chico < Mediano < Grande.",parent=win)
                    return
                
                try:
                    ec=int(entradasexistencias["Chico"].get())
                    em=int(entradasexistencias["Mediano"].get())
                    eg=int(entradasexistencias["Grande"].get())
                except ValueError:
                    messagebox.showerror("Error","Las existencias deben ser numéros enteros.",parent=win)
                    return
                if ec<0 or em<0 or eg<0:
                    messagebox.showerror("Error","Las existencias no pueden ser negativas.",parent=win)
                    return
                                
                datos_pendientes["nombre"]=nom
                datos_pendientes["info"]={
                    "tipo":"cafe",
                    "precios":{"Chico":pc,"Mediano":pm,"Grande":pg},
                    "existencias":{"Chico":ec,"Mediano":em,"Grande":eg}
                }
            else:
                try:
                    pu=float(entradasprecio["unico"].get())
                except ValueError:
                    messagebox.showerror("Error","El precio debe ser numérico.",parent=win)
                    return
                if pu<=0:
                    messagebox.showerror("Error","El precio debe ser mayor a 0.",parent=win)
                    return
                
                try:
                    eu=int(entradasexistencias["unico"].get())
                except ValueError:
                    messagebox.showerror("Error","Las existencias deben ser un número entero.",parent=win)
                    return
                if eu<=0:
                    messagebox.showerror("Error","Las existencias no pueden ser negativas.",parent=win)
                    return
                                
                datos_pendientes["nombre"]=nom
                datos_pendientes["info"]={"tipo":"otro","precio":pu,"existencias":eu}

            frame_conf.pack(pady=10)

        def confirmar_si():
            productos=dc.cargar_productos()
            productos[datos_pendientes["nombre"]]=datos_pendientes["info"]
            dc.guardar_productos(productos)
            messagebox.showinfo("Éxito","Producto añadido correctamente.",parent=win)
            win.destroy()

        tk.Button(frame_form,text="Guardar producto",bg="salmon4",fg="white",font=("Arial",10,"bold"),command=validar).pack(pady=10)
        tk.Label(frame_conf,text="¿Confirmas añadir este producto?",bg="ghost white",font=("Arial",9,"bold")).pack()
        b=tk.Frame(frame_conf,bg="ghost white")
        b.pack(pady=4)
        tk.Button(b,text="Sí",bg="lime green",fg="white",width=7,font=("Arial",9,"bold"),command=confirmar_si).pack(side="left",padx=6)
        tk.Button(b,text="No",bg="red3",fg="white",width=7,font=("Arial",9,"bold"),command=frame_conf.pack_forget).pack(side="left",padx=6)

    tk.Button(frame_tipo,text="Es un Café",bg="salmon4",fg="white",font=("Arial",10,"bold"),padx=12,pady=6,command=lambda:mostrar_form(True)).pack(side="left",padx=8)
    tk.Button(frame_tipo,text="No es Café",bg="gray30",fg="white",font=("Arial",10,"bold"),padx=12,pady=6,command=lambda:mostrar_form(False)).pack(side="left",padx=8)