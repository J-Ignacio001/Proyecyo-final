import tkinter as tk
import datos_caffenio as dc
import pedido
import carrito

def abrir_menu_cliente(parent):
    menu=tk.Toplevel(parent)
    menu.title("SISTEMA CAFFENIO - Cliente")
    menu.geometry("760x520")
    menu.configure(bg="ghost white")

    lista_carrito=[]
    contador_items=[1]

    etiquetatit=tk.Label(menu,text="Menú CAFFENIO",fg="salmon4",bg="LightYellow2",font=("Arial",13,"bold"))
    etiquetatit.pack(pady=(10,5))

    cuerpo=tk.Frame(menu,bg="ghost white")
    cuerpo.pack(fill="both",expand=True,padx=15,pady=10)

    contenedor_scroll=tk.Frame(cuerpo,bg="ghost white")
    contenedor_scroll.pack(side="left",fill="both",expand=True)

    canvas=tk.Canvas(contenedor_scroll,bg="ghost white",highlightthickness=0)
    scrollbar=tk.Scrollbar(contenedor_scroll,orient="vertical",command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right",fill="y")
    canvas.pack(side="left",fill="both",expand=True)

    frame_productos=tk.Frame(canvas,bg="ghost white")
    ventana_canvas=canvas.create_window((0,0),window=frame_productos,anchor="n")

    frame_productos.bind("<Configure>",lambda e:canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.bind("<Configure>",lambda e:canvas.itemconfig(ventana_canvas,width=e.width))

    panel_derecho=tk.Frame(cuerpo,bg="ghost white",padx=10,pady=10)
    panel_derecho.pack(side="right",fill="y")

    boton_carrito=tk.Button(panel_derecho,text="Ver Carrito (0)",bg="salmon4",fg="white",font=("Arial",11,"bold"),padx=12,pady=10)
    boton_carrito.pack(pady=(0,10))

    tk.Button(panel_derecho,text="Volver al inicio",bg="gray40",fg="white",font=("Arial",10,"bold"),padx=10,pady=6,command=menu.destroy).pack()

    def renderizar_menu():
        for w in frame_productos.winfo_children():
            w.destroy()

        productos=dc.cargar_productos()
        for nombre,info in productos.items():
            total_stock=dc.total_existencias_producto(info)

            marco=tk.Frame(frame_productos,width=420,bg="red3",bd=5,padx=15,pady=12)
            marco.pack(pady=10)

            tk.Label(marco,text=nombre.capitalize(),fg="white",bg="red3",font=("Arial",12,"bold")).pack(pady=(0,8))

            fondo=tk.Frame(marco,bg="ivory2",bd=5,padx=12,pady=8)
            fondo.pack(pady=(0,10))

            if total_stock==0:
                texto_estado="Agotado"
                color_estado="red"
                estado_btn="disabled"
            elif 1<=total_stock<=3:
                texto_estado=f"¡Por agotarse! Solo quedan {total_stock} existencias"
                color_estado="dark orange"
                estado_btn="normal"
            else:
                texto_estado="Existencia suficiente"
                color_estado="forest green"
                estado_btn="normal"

            tk.Label(fondo,text=texto_estado,bg="ivory2",fg=color_estado,font=("Arial",10,"bold")).pack()

            btn_ord=tk.Button(
                marco,
                text="Ordenar",
                state=estado_btn,
                command=lambda n=nombre:pedido.abrir_ventana_pedido(menu,n,lista_carrito,contador_items,boton_carrito,renderizar_menu)
            )
            btn_ord.pack()

    boton_carrito.config(command=lambda:carrito.abrir_ventana_carrito(menu,lista_carrito,boton_carrito,renderizar_menu))
    renderizar_menu()