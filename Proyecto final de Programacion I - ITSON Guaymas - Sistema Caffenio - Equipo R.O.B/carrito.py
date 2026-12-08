import tkinter as tk
from tkinter import messagebox
import datos_caffenio as dc
import registrodecompra as regcom

def abrir_ventana_carrito(ventana_menu,lista_carrito,boton_carrito,callback_menu):
    win=tk.Toplevel(ventana_menu)
    win.title("Carrito de compras")
    win.geometry("680x540")
    win.configure(bg="ghost white")
    win.grab_set()

    tk.Label(win,text="Carrito de compras - CAFFENIO",fg="salmon4",bg="LightYellow2",font=("Arial",12,"bold")).pack(pady=(10,6))

    contenedor_scroll=tk.Frame(win,bg="ghost white")
    contenedor_scroll.pack(fill="both",expand=True,padx=15,pady=5)

    canvas=tk.Canvas(contenedor_scroll,bg="ghost white",highlightthickness=0)
    scrollbar=tk.Scrollbar(contenedor_scroll,orient="vertical",command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right",fill="y")
    canvas.pack(side="left",fill="both",expand=True)

    frame_items=tk.Frame(canvas,bg="ghost white")
    ventana_id=canvas.create_window((0,0),window=frame_items,anchor="n")

    frame_items.bind("<Configure>",lambda e:canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.bind("<Configure>",lambda e:canvas.itemconfig(ventana_id,width=e.width))

    panel_totales=tk.Frame(win,bg="ivory2",bd=3,relief="groove",padx=15,pady=10)
    panel_totales.pack(fill="x",padx=15,pady=(5,12))

    lbl_subtotal=tk.Label(panel_totales,text="",bg="ivory2",font=("Arial",10,"bold"))
    lbl_subtotal.pack(anchor="e")
    lbl_iva=tk.Label(panel_totales,text="",bg="ivory2",font=("Arial",10,"bold"))
    lbl_iva.pack(anchor="e")
    lbl_total=tk.Label(panel_totales,text="",bg="ivory2",fg="salmon4",font=("Arial",12,"bold"))
    lbl_total.pack(anchor="e",pady=(2,8))

    def ir_a_pagar():
        if not lista_carrito:
            messagebox.showwarning("Carrito vacío","No tienes productos en el carrito para pagar.",parent=win)
            return
        win.destroy()
        regcom.abrir_registro_compra(ventana_menu,list(lista_carrito),es_carrito=True,lista_carrito=lista_carrito,boton_carrito=boton_carrito,callback_menu=callback_menu)

    btn_pagar=tk.Button(panel_totales,text="Pagar",bg="lime green",fg="white",font=("Arial",11,"bold"),padx=18,pady=6,command=ir_a_pagar)
    btn_pagar.pack(anchor="e")

    def renderizar_carrito():
        for widget in frame_items.winfo_children():
            widget.destroy()

        if not lista_carrito:
            tk.Label(frame_items,text="Tu carrito está vacío.",bg="ghost white",fg="gray30",font=("Arial",11,"italic")).pack(pady=30)
            btn_pagar.config(state="disabled")
        else:
            btn_pagar.config(state="normal")
            for idx,item in enumerate(lista_carrito):
                item["subtotal"]=item["precio_unitario"]*item["cantidad"]
                tarjeta=tk.Frame(frame_items,bg="red3",bd=4,padx=12,pady=10)
                tarjeta.pack(fill="x",padx=10,pady=8)

                info=f"{item['cafe'].capitalize()}  |  Tamaño: {item['tamanio']}  |  Cantidad: {item['cantidad']}  |  Costo: ${item['precio_unitario']} x {item['cantidad']} = ${item['subtotal']}"
                tk.Label(tarjeta,text=info,bg="red3",fg="white",font=("Arial",10,"bold")).pack(anchor="w",pady=(0,8))

                fila_btns=tk.Frame(tarjeta,bg="red3")
                fila_btns.pack(anchor="w")

                tk.Button(fila_btns,text="Editar cantidad",bg="ivory2",fg="gray15",font=("Arial",9,"bold"),padx=8,pady=3,command=lambda i=idx:_ventana_editar_cantidad(win,lista_carrito,i,_refrescar_todo)).pack(side="left",padx=(0,6))
                if item.get("tipo","cafe")=="cafe":
                    tk.Button(fila_btns,text="Editar tamaño",bg="ivory2",fg="gray15",font=("Arial",9,"bold"),padx=8,pady=3,command=lambda i=idx:_ventana_editar_tamanio(win,lista_carrito,i,_refrescar_todo)).pack(side="left",padx=(0,6))
                tk.Button(fila_btns,text="Eliminar pedido",bg="dark red",fg="white",font=("Arial",9,"bold"),padx=8,pady=3,command=lambda i=idx:_ventana_eliminar_item(win,lista_carrito,i,_refrescar_todo)).pack(side="left")

        subtotal=sum(x["precio_unitario"]*x["cantidad"] for x in lista_carrito)
        iva=subtotal*0.16
        total=subtotal+iva

        lbl_subtotal.config(text=f"Subtotal: ${subtotal:.2f}")
        lbl_iva.config(text=f"IVA (16%): ${iva:.2f}")
        lbl_total.config(text=f"Total a pagar: ${total:.2f}")

    def _refrescar_todo():
        renderizar_carrito()
        total_u=sum(x["cantidad"] for x in lista_carrito)
        boton_carrito.config(text=f"Ver Carrito ({total_u})")

    renderizar_carrito()

def _ventana_editar_cantidad(parent,lista_carrito,indice,on_guardado):
    item=lista_carrito[indice]
    productos=dc.cargar_productos()
    info=productos.get(item["cafe"],{})
    stock_max=info["existencias"][item["tamanio"]] if info.get("tipo")=="cafe" else info.get("existencias",99)

    win=tk.Toplevel(parent)
    win.title("Editar cantidad")
    win.geometry("360x220")
    win.configure(bg="ghost white")
    win.grab_set()

    tk.Label(win,text=f"Editar cantidad - {item['cafe'].capitalize()} ({item['tamanio']})",fg="salmon4",bg="LightYellow2",font=("Arial",10,"bold")).pack(pady=(12,6))
    tk.Label(win,text=f"Nueva cantidad (1 a {stock_max}):",bg="ghost white").pack()
    entrada=tk.Entry(win,justify="center",font=("Arial",11))
    entrada.insert(0,str(item["cantidad"]))
    entrada.pack(pady=6)

    frame_conf=tk.Frame(win,bg="ghost white")
    nueva_cant_holder=[None]

    def al_continuar():
        raw=entrada.get().strip()
        if not raw.isdigit() or int(raw)<=0 or int(raw)>stock_max:
            messagebox.showerror("Cantidad inválida",f"Ingresa un número entre 1 y {stock_max}.",parent=win)
            return
        nueva_cant_holder[0]=int(raw)
        frame_conf.pack(pady=8)

    def confirmar_si():
        cant=nueva_cant_holder[0]
        item["cantidad"]=cant
        item["subtotal"]=item["precio_unitario"]*cant
        on_guardado()
        win.destroy()

    tk.Button(win,text="Continuar",bg="salmon4",fg="white",font=("Arial",10,"bold"),command=al_continuar).pack(pady=6)
    tk.Label(frame_conf,text="¿Estás seguro de guardar este cambio?",bg="ghost white",font=("Arial",9,"bold")).pack()
    btns=tk.Frame(frame_conf,bg="ghost white")
    btns.pack(pady=4)
    tk.Button(btns,text="Sí",bg="lime green",fg="white",font=("Arial",9,"bold"),width=6,command=confirmar_si).pack(side="left",padx=6)
    tk.Button(btns,text="No",bg="red3",fg="white",font=("Arial",9,"bold"),width=6,command=frame_conf.pack_forget).pack(side="left",padx=6)

def _ventana_editar_tamanio(parent,lista_carrito,indice,on_guardado):
    item=lista_carrito[indice]
    productos=dc.cargar_productos()
    info=productos[item["cafe"]]

    win=tk.Toplevel(parent)
    win.title("Editar tamaño")
    win.geometry("420x230")
    win.configure(bg="ghost white")
    win.grab_set()

    tk.Label(win,text=f"Editar tamaño - {item['cafe'].capitalize()}",fg="salmon4",bg="LightYellow2",font=("Arial",10,"bold")).pack(pady=(12,8))
    seleccion=tk.StringVar(value=item["tamanio"])

    frame_opts=tk.Frame(win,bg="ghost white")
    frame_opts.pack(pady=6)
    for tam in ("Chico","Mediano","Grande"):
        stock_t=info["existencias"][tam]
        tk.Radiobutton(frame_opts,text=f"{tam} (${info['precios'][tam]}, Disp:{stock_t})",variable=seleccion,value=tam,bg="ghost white",state="normal" if stock_t>0 else "disabled").pack(side="left",padx=4)

    frame_conf=tk.Frame(win,bg="ghost white")

    def confirmar_si():
        nuevo_tam=seleccion.get()
        if item["cantidad"]>info["existencias"][nuevo_tam]:
            messagebox.showerror("Stock insuficiente",f"No hay suficientes unidades en tamaño {nuevo_tam}.",parent=win)
            return
        item["tamanio"]=nuevo_tam
        item["precio_unitario"]=info["precios"][nuevo_tam]
        item["subtotal"]=item["precio_unitario"]*item["cantidad"]
        on_guardado()
        win.destroy()

    tk.Button(win,text="Continuar",bg="salmon4",fg="white",font=("Arial",10,"bold"),command=lambda:frame_conf.pack(pady=8)).pack(pady=6)
    tk.Label(frame_conf,text="¿Estás seguro de cambiar el tamaño?",bg="ghost white",font=("Arial",9,"bold")).pack()
    btns=tk.Frame(frame_conf,bg="ghost white")
    btns.pack(pady=4)
    tk.Button(btns,text="Sí",bg="lime green",fg="white",font=("Arial",9,"bold"),width=6,command=confirmar_si).pack(side="left",padx=6)
    tk.Button(btns,text="No",bg="red3",fg="white",font=("Arial",9,"bold"),width=6,command=frame_conf.pack_forget).pack(side="left",padx=6)

def _ventana_eliminar_item(parent,lista_carrito,indice,on_guardado):
    item=lista_carrito[indice]
    win=tk.Toplevel(parent)
    win.title("Eliminar producto")
    win.geometry("380x190")
    win.configure(bg="ghost white")
    win.grab_set()

    tk.Label(win,text="Eliminar producto del carrito",fg="salmon4",bg="LightYellow2",font=("Arial",10,"bold")).pack(pady=(12,8))
    tk.Label(win,text=f"{item['cafe'].capitalize()} ({item['tamanio']}) x{item['cantidad']}",bg="ghost white",font=("Arial",10,"bold")).pack(pady=4)

    frame_conf=tk.Frame(win,bg="ghost white")

    def confirmar_si():
        lista_carrito.pop(indice)
        on_guardado()
        win.destroy()

    tk.Button(win,text="Continuar",bg="dark red",fg="white",font=("Arial",10,"bold"),command=lambda:frame_conf.pack(pady=8)).pack(pady=6)
    tk.Label(frame_conf,text="¿Estás seguro de eliminar este producto?",bg="ghost white",font=("Arial",9,"bold")).pack()
    btns=tk.Frame(frame_conf,bg="ghost white")
    btns.pack(pady=4)
    tk.Button(btns,text="Sí",bg="lime green",fg="white",font=("Arial",9,"bold"),width=6,command=confirmar_si).pack(side="left",padx=6)
    tk.Button(btns,text="No",bg="red3",fg="white",font=("Arial",9,"bold"),width=6,command=frame_conf.pack_forget).pack(side="left",padx=6)