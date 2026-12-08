import tkinter as tk
from tkinter import messagebox
import datos_caffenio as dc

def abrir_trabajadores(parent,director_actual):
    win=tk.Toplevel(parent)
    win.title("Administrar Trabajadores - CAFFENIO")
    win.geometry("620x480")
    win.configure(bg="ghost white")
    win.grab_set()

    tk.Label(win,text="Administración de Trabajadores",fg="salmon4",bg="LightYellow2",font=("Arial",13,"bold")).pack(pady=(10,6))

    # Sección añadir
    marco_add=tk.Frame(win,bg="ivory2",bd=2,relief="groove",padx=10,pady=8)
    marco_add.pack(fill="x",padx=15,pady=6)

    tk.Label(marco_add,text="Añadir nuevo trabajador:",bg="ivory2",fg="salmon4",font=("Arial",10,"bold")).grid(row=0,column=0,columnspan=6,sticky="w",pady=(0,5))

    tk.Label(marco_add,text="Nombre:",bg="ivory2").grid(row=1,column=0)
    in_nom=tk.Entry(marco_add,width=16)
    in_nom.grid(row=1,column=1,padx=4)

    tk.Label(marco_add,text="Clave:",bg="ivory2").grid(row=1,column=2)
    in_clave=tk.Entry(marco_add,width=10)
    in_clave.grid(row=1,column=3,padx=4)

    tk.Label(marco_add,text="Contraseña:",bg="ivory2").grid(row=1,column=4)
    in_pass=tk.Entry(marco_add,width=12)
    in_pass.grid(row=1,column=5,padx=4)

    def agregar():
        nom=in_nom.get().strip()
        cl=in_clave.get().strip()
        pw=in_pass.get().strip()
        if not nom or not cl or not pw:
            messagebox.showerror("Error","Completa todos los campos.",parent=win)
            return
        lista=dc.cargar_trabajadores()
        if any(t["clave"]==cl for t in lista):
            messagebox.showerror("Error","Esa clave ya existe.",parent=win)
            return
        lista.append({"clave":cl,"nombre":nom,"password":pw})
        dc.guardar_trabajadores(lista)
        in_nom.delete(0,"end")
        in_clave.delete(0,"end")
        in_pass.delete(0,"end")
        renderizar()
        messagebox.showinfo("Éxito","Trabajador añadido.",parent=win)

    tk.Button(marco_add,text="Añadir",bg="forest green",fg="white",font=("Arial",9,"bold"),command=agregar).grid(row=2,column=0,columnspan=6,pady=(8,0))

    # Sección lista scroll
    cont=tk.Frame(win,bg="ghost white")
    cont.pack(fill="both",expand=True,padx=15,pady=8)

    canvas=tk.Canvas(cont,bg="ghost white",highlightthickness=0)
    sb=tk.Scrollbar(cont,orient="vertical",command=canvas.yview)
    canvas.configure(yscrollcommand=sb.set)
    sb.pack(side="right",fill="y")
    canvas.pack(side="left",fill="both",expand=True)

    frame_lista=tk.Frame(canvas,bg="ghost white")
    vid=canvas.create_window((0,0),window=frame_lista,anchor="n")
    frame_lista.bind("<Configure>",lambda e:canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.bind("<Configure>",lambda e:canvas.itemconfig(vid,width=e.width))

    def proceso_despedir(trabajador):
        modal=tk.Toplevel(win)
        modal.title("Validación de seguridad")
        modal.geometry("360x260")
        modal.configure(bg="ghost white")
        modal.grab_set()

        tk.Label(modal,text=f"Despedir a: {trabajador['nombre']}",fg="red3",bg="LightYellow2",font=("Arial",11,"bold")).pack(pady=(12,6))
        tk.Label(modal,text="Ingresa tu clave y contraseña de Director:",bg="ghost white",font=("Arial",9,"bold")).pack()

        tk.Label(modal,text="Clave Director:",bg="ghost white").pack(pady=(6,0))
        e_cl=tk.Entry(modal,width=20,justify="center")
        e_cl.pack()

        tk.Label(modal,text="Contraseña Director:",bg="ghost white").pack(pady=(6,0))
        e_pw=tk.Entry(modal,width=20,justify="center",show="*")
        e_pw.pack()

        frame_conf=tk.Frame(modal,bg="ghost white")

        def validar_dir():
            if e_cl.get().strip()==director_actual["clave"] and e_pw.get().strip()==director_actual["password"]:
                frame_conf.pack(pady=8)
            else:
                messagebox.showerror("Error","Credenciales de director incorrectas.",parent=modal)

        def confirmar_si():
            lista=dc.cargar_trabajadores()
            lista=[t for t in lista if t["clave"]!=trabajador["clave"]]
            dc.guardar_trabajadores(lista)
            modal.destroy()
            renderizar()
            messagebox.showinfo("Despedido",f"{trabajador['nombre']} ha sido dado de baja.",parent=win)

        tk.Button(modal,text="Validar",bg="salmon4",fg="white",font=("Arial",9,"bold"),command=validar_dir).pack(pady=8)
        tk.Label(frame_conf,text="¿Confirmas el despido?",bg="ghost white",font=("Arial",9,"bold")).pack()
        b=tk.Frame(frame_conf,bg="ghost white")
        b.pack(pady=4)
        tk.Button(b,text="Sí",bg="lime green",fg="white",width=7,font=("Arial",9,"bold"),command=confirmar_si).pack(side="left",padx=6)
        tk.Button(b,text="No",bg="red3",fg="white",width=7,font=("Arial",9,"bold"),command=modal.destroy).pack(side="left",padx=6)

    def renderizar():
        for w in frame_lista.winfo_children():
            w.destroy()
        for t in dc.cargar_trabajadores():
            fila=tk.Frame(frame_lista,bg="ivory2",bd=2,relief="groove",padx=10,pady=6)
            fila.pack(fill="x",pady=4)
            tk.Label(fila,text=f"Clave: {t['clave']}  |  Nombre: {t['nombre']}",bg="ivory2",font=("Arial",10,"bold")).pack(side="left")
            tk.Button(fila,text="Despedir",bg="red3",fg="white",font=("Arial",9,"bold"),command=lambda tr=t:proceso_despedir(tr)).pack(side="right")

    renderizar()