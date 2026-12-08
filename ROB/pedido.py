import tkinter as tk
from tkinter import messagebox
import datos_caffenio as dc
import registrodecompra as regcom

TAMANIOS=("Chico","Mediano","Grande")

def _parsear_cantidad_valida(texto):
    limpio=texto.strip()
    if not limpio or not limpio.isdigit():
        return None
    valor=int(limpio)
    return valor if valor>0 else None

def abrir_ventana_pedido(parent,nombre_prod,lista_carrito,contador_items,boton_carrito,callback_menu):
    productos=dc.cargar_productos()
    if nombre_prod not in productos:
        messagebox.showerror("Error","El producto ya no está disponible.",parent=parent)
        callback_menu()
        return

    info=productos[nombre_prod]
    es_cafe=(info["tipo"]=="cafe")

    win=tk.Toplevel(parent)
    win.title(f"Pedido - {nombre_prod.capitalize()}")
    win.geometry("500x400")
    win.configure(bg="ghost white")
    win.grab_set()

    tamanio_sel=tk.StringVar(value="" if es_cafe else "Único")
    cantidad_var=tk.StringVar(value="1")

    tk.Label(win,text=f"Configurar pedido: {nombre_prod.capitalize()}",fg="salmon4",bg="LightYellow2",font=("Arial",12,"bold")).pack(pady=(12,8))

    botones_tam={}
    if es_cafe:
        tk.Label(win,text="Selecciona un tamaño (Precio y existencias):",bg="ghost white",font=("Arial",10,"bold")).pack()
        frame_tamanios=tk.Frame(win,bg="ghost white")
        frame_tamanios.pack(pady=8)

        def seleccionar_tamanio(tam):
            tamanio_sel.set(tam)
            actualizar_estado_controles()

        for tam in TAMANIOS:
            precio_u=info["precios"][tam]
            stock_t=info["existencias"][tam]
            btn=tk.Button(
                frame_tamanios,
                text=f"{tam} (${precio_u})\nDisp: {stock_t}",
                font=("Arial",9,"bold"),
                padx=10,
                pady=6,
                state="normal" if stock_t>0 else "disabled",
                command=lambda t=tam:seleccionar_tamanio(t)
            )
            btn.pack(side="left",padx=6)
            botones_tam[tam]=btn
    else:
        tk.Label(win,text=f"Precio unitario: ${info['precio']}  |  Disponibles: {info['existencias']}",bg="ivory2",fg="gray15",font=("Arial",10,"bold"),padx=10,pady=6).pack(pady=10)

    tk.Label(win,text="Cantidad (entero mayor a 0):",bg="ghost white",font=("Arial",10,"bold")).pack(pady=(12,4))
    frame_cant=tk.Frame(win,bg="ghost white")
    frame_cant.pack()

    def obtener_stock_actual():
        if es_cafe:
            tam=tamanio_sel.get()
            return info["existencias"].get(tam,0)
        return info["existencias"]

    def actualizar_estado_controles(*args):
        tam=tamanio_sel.get()
        cant=_parsear_cantidad_valida(cantidad_var.get())
        stock_max=obtener_stock_actual()

        if es_cafe:
            for nombre_t,btn_t in botones_tam.items():
                if info["existencias"][nombre_t]<=0:
                    btn_t.config(bg="light gray",fg="gray50",relief="flat")
                elif nombre_t==tam:
                    btn_t.config(bg="salmon4",fg="white",relief="sunken")
                else:
                    btn_t.config(bg="ivory2",fg="gray15",relief="raised")

        btn_restar.config(state="normal" if (cant is not None and cant>1) else "disabled")
        btn_sumar.config(state="normal" if (cant is not None and cant<stock_max) else "disabled")

        valido=(cant is not None and cant<=stock_max and stock_max>0 and (not es_cafe or tam in TAMANIOS))
        btn_continuar.config(state="normal" if valido else "disabled")

    def restar_uno():
        cant=_parsear_cantidad_valida(cantidad_var.get())
        if cant is not None and cant>1:
            cantidad_var.set(str(cant-1))

    def sumar_uno():
        cant=_parsear_cantidad_valida(cantidad_var.get())
        if cant is not None and cant<obtener_stock_actual():
            cantidad_var.set(str(cant+1))

    btn_restar=tk.Button(frame_cant,text="-",width=4,font=("Arial",12,"bold"),command=restar_uno)
    btn_restar.pack(side="left",padx=5)

    tk.Entry(frame_cant,textvariable=cantidad_var,width=8,justify="center",font=("Arial",11)).pack(side="left",padx=5)

    btn_sumar=tk.Button(frame_cant,text="+",width=4,font=("Arial",12,"bold"),command=sumar_uno)
    btn_sumar.pack(side="left",padx=5)

    cantidad_var.trace_add("write",actualizar_estado_controles)

    frame_acciones=tk.Frame(win,bg="ghost white")
    frame_acciones.pack(pady=24)

    def al_continuar():
        tam=tamanio_sel.get()
        cant=_parsear_cantidad_valida(cantidad_var.get())
        stock_max=obtener_stock_actual()
        if cant is None or cant>stock_max:
            messagebox.showerror("Stock insuficiente",f"Solo hay {stock_max} unidades disponibles.",parent=win)
            return
        precio_u=info["precios"][tam] if es_cafe else info["precio"]
        item={
            "id":contador_items[0],
            "cafe":nombre_prod,
            "tipo":info["tipo"],
            "tamanio":tam,
            "precio_unitario":precio_u,
            "cantidad":cant,
            "subtotal":precio_u*cant
        }
        _abrir_ventana_decision(win,parent,item,lista_carrito,contador_items,boton_carrito,callback_menu)

    btn_continuar=tk.Button(frame_acciones,text="Continuar",bg="lime green",fg="white",font=("Arial",11,"bold"),padx=14,pady=6,state="disabled",command=al_continuar)
    btn_continuar.pack(side="left",padx=10)

    tk.Button(frame_acciones,text="Cancelar",bg="red3",fg="white",font=("Arial",11,"bold"),padx=14,pady=6,command=win.destroy).pack(side="left",padx=10)
    actualizar_estado_controles()

def _abrir_ventana_decision(ventana_pedido,ventana_menu,item,lista_carrito,contador_items,boton_carrito,callback_menu):
    modal=tk.Toplevel(ventana_pedido)
    modal.title("¿Qué deseas hacer?")
    modal.geometry("400x220")
    modal.configure(bg="ghost white")
    modal.grab_set()

    tk.Label(modal,text="Selecciona una opción para tu pedido",fg="salmon4",bg="LightYellow2",font=("Arial",11,"bold")).pack(pady=(14,8))
    resumen=f"{item['cafe'].capitalize()} ({item['tamanio']}) x{item['cantidad']} = ${item['subtotal']}"
    tk.Label(modal,text=resumen,bg="ghost white",font=("Arial",10,"bold")).pack(pady=6)

    def _agregar_y_volver():
        contador_items[0]+=1
        lista_carrito.append(item)
        total_u=sum(x["cantidad"] for x in lista_carrito)
        boton_carrito.config(text=f"Ver Carrito ({total_u})")
        modal.destroy()
        ventana_pedido.destroy()
        messagebox.showinfo("Carrito actualizado","Producto añadido al carrito.",parent=ventana_menu)

    def pagar_ya():
        modal.destroy()
        ventana_pedido.destroy()
        regcom.abrir_registro_compra(ventana_menu,[item],es_carrito=False,lista_carrito=lista_carrito,boton_carrito=boton_carrito,callback_menu=callback_menu)

    frame_btns=tk.Frame(modal,bg="ghost white")
    frame_btns.pack(pady=18)
    tk.Button(frame_btns,text="Añadir al carrito",bg="salmon4",fg="white",font=("Arial",10,"bold"),padx=12,pady=8,command=_agregar_y_volver).pack(side="left",padx=8)
    tk.Button(frame_btns,text="Pagar ya",bg="lime green",fg="white",font=("Arial",10,"bold"),padx=12,pady=8,command=pagar_ya).pack(side="left",padx=8)