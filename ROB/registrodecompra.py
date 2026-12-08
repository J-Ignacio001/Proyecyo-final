from datetime import datetime
import tkinter as tk
from tkinter import messagebox
import datos_caffenio as dc

def calcular_totales(subtotal,cupon=""):
    cupones=dc.cargar_cupones()
    porc=cupones.get(cupon.strip().upper(),0.0)
    descuento=round(subtotal*porc,2)
    sub_desc=round(subtotal-descuento,2)
    iva=round(sub_desc*0.16,2)
    total=round(sub_desc+iva,2)
    return descuento,iva,total

def _parsear_dinero(texto):
    limpio=texto.strip().replace("$","")
    if not limpio:
        return None,"vacio"
    try:
        monto=float(limpio)
    except ValueError:
        return None,"formato"
    if monto<=0:
        return None,"menor_igual_cero"
    return monto,None

def _mostrar_ticket(parent,nombre_cliente,items,subtotal,descuento,iva,total,dinero_depositado,calificacion,comentario):
    ticket=tk.Toplevel(parent)
    ticket.title("Ticket de Compra - CAFFENIO")
    ticket.geometry("460x510")
    ticket.configure(bg="ghost white")
    ticket.grab_set()

    fecha_hora=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    tk.Label(ticket,text="TICKET / RECIBO - CAFFENIO",fg="salmon4",bg="LightYellow2",font=("Arial",12,"bold")).pack(pady=(12,8))
    tk.Label(ticket,text=f"Cliente: {nombre_cliente}\nFecha y hora: {fecha_hora}",bg="ghost white",justify="left",font=("Arial",10,"bold")).pack(anchor="w",padx=25,pady=(0,8))

    tk.Label(ticket,text="Detalle de productos:",bg="ivory2",fg="salmon4",font=("Arial",10,"bold")).pack(fill="x",padx=20)
    marco_detalle=tk.Frame(ticket,bg="ivory2",bd=2,relief="sunken",padx=10,pady=8)
    marco_detalle.pack(fill="both",expand=True,padx=20,pady=4)

    for item in items:
        costo_prod=item["precio_unitario"]*item["cantidad"]
        linea=f"- {item['cafe'].capitalize()} ({item['tamanio']}) x{item['cantidad']} (${item['precio_unitario']} c/u) = ${costo_prod:.2f}"
        tk.Label(marco_detalle,text=linea,bg="ivory2",anchor="w",font=("Arial",9)).pack(fill="x",pady=2)

    if calificacion>0:
        tk.Label(marco_detalle,text=f"Calificación: {calificacion}/5 estrellas",bg="ivory2",fg="salmon4",anchor="w",font=("Arial",9,"bold")).pack(fill="x",pady=(6,0))
    if comentario:
        tk.Label(marco_detalle,text=f"Comentario: {comentario}",bg="ivory2",fg="gray25",anchor="w",font=("Arial",9,"italic")).pack(fill="x")

    cambio=dinero_depositado-total
    resumen=(
        f"Subtotal: ${subtotal:.2f}\n"
        f"Descuento: -${descuento:.2f}\n"
        f"IVA (16%): ${iva:.2f}\n"
        f"Total a pagar: ${total:.2f}\n"
        f"Depositado: ${dinero_depositado:.2f}  |  Cambio: ${cambio:.2f}"
    )
    tk.Label(ticket,text=resumen,bg="ghost white",fg="gray15",justify="right",font=("Arial",10,"bold")).pack(anchor="e",padx=25,pady=8)
    tk.Button(ticket,text="Cerrar",bg="salmon4",fg="white",font=("Arial",10,"bold"),padx=14,pady=5,command=ticket.destroy).pack(pady=(0,12))

def abrir_registro_compra(parent=None,items=None,es_carrito=False,lista_carrito=None,boton_carrito=None,callback_menu=None):
    items_a_cobrar=list(items) if items else []
    subtotal=sum(x["precio_unitario"]*x["cantidad"] for x in items_a_cobrar)
    _,iva_ini,total_ini=calcular_totales(subtotal)

    regis=tk.Toplevel(parent) if parent is not None else tk.Tk()
    regis.title("Registro de compra")
    regis.geometry("550x510")
    regis.configure(bg="ghost white")
    if parent is not None:
        regis.grab_set()

    vcontrol=tk.IntVar(value=0)

    tk.Label(regis,text="Registro de compra",fg="salmon4",bg="LightYellow2",font=("Arial",12,"bold")).pack(pady=(10,4))
    lbl_total_pagar=tk.Label(regis,text=f"Total a pagar (con 16% IVA): ${total_ini:.2f}",bg="ghost white",fg="salmon4",font=("Arial",10,"bold"))
    lbl_total_pagar.pack(pady=(0,6))

    tk.Label(regis,text="Ingrese su nombre",bg="ghost white").pack()
    innombre=tk.Entry(regis,width=35)
    innombre.pack()

    tk.Label(regis,text="Dinero a depositar",bg="ghost white").pack(pady=(6,0))
    indinero=tk.Entry(regis,width=20)
    indinero.pack()

    tk.Label(regis,text="(Opcional) Código de cupón",bg="ghost white").pack(pady=(6,0))
    incup=tk.Entry(regis,width=25)
    incup.pack()

    def actualizar_preview_total(*args):
        desc,_,tot=calcular_totales(subtotal,incup.get())
        if desc>0:
            lbl_total_pagar.config(text=f"Total con descuento + 16% IVA: ${tot:.2f} (Ahorro: ${desc:.2f})")
        else:
            lbl_total_pagar.config(text=f"Total a pagar (con 16% IVA): ${tot:.2f}")

    incup.bind("<KeyRelease>",actualizar_preview_total)

    tk.Label(regis,text="(Opcional) Califique su experiencia (del 1 al 5)",bg="ghost white").pack(pady=(6,0))
    frame_estrellas=tk.Frame(regis,bg="ghost white")
    frame_estrellas.pack()
    for val in range(1,6):
        tk.Radiobutton(frame_estrellas,text=str(val),variable=vcontrol,value=val,bg="ghost white").pack(side="left",padx=4)

    tk.Label(regis,text="(Opcional) Escribe un comentario sobre su experiencia",bg="ghost white").pack(pady=(6,0))
    incomen=tk.Entry(regis,width=40)
    incomen.pack()

    def pagado():
        nombre_val=innombre.get().strip()
        if not nombre_val or nombre_val.replace(" ","").isdigit():
            messagebox.showerror("Nombre inválido","Debes ingresar un nombre válido.",parent=regis)
            return

        cupones=dc.cargar_cupones()
        cupon_val=incup.get().strip().upper()
        if cupon_val and cupon_val not in cupones:
            messagebox.showwarning("Cupón inválido","El cupón ingresado no existe. Se cobrará sin descuento.",parent=regis)
            cupon_val=""

        descuento,iva,total=calcular_totales(subtotal,cupon_val)

        monto,motivo=_parsear_dinero(indinero.get())
        if motivo is not None:
            messagebox.showerror("Monto inválido","Ingresa un monto numérico mayor a $0.",parent=regis)
            return
        if monto<total:
            messagebox.showerror("Fondos insuficientes",f"Faltan ${total-monto:.2f} para completar el pago.",parent=regis)
            return

        productos=dc.cargar_productos()
        for item in items_a_cobrar:
            p=productos.get(item["cafe"])
            if p:
                if p["tipo"]=="cafe":
                    p["existencias"][item["tamanio"]]=max(0,p["existencias"][item["tamanio"]]-item["cantidad"])
                else:
                    p["existencias"]=max(0,p["existencias"]-item["cantidad"])
        dc.guardar_productos(productos)

        calif_val=vcontrol.get()
        comen_val=incomen.get().strip()

        registro={
            "fecha":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "cliente":nombre_val,
            "productos":items_a_cobrar,
            "subtotal":subtotal,
            "cupon":cupon_val if cupon_val else "Ninguno",
            "descuento":descuento,
            "iva":iva,
            "total":total,
            "depositado":monto,
            "cambio":round(monto-total,2),
            "calificacion":calif_val,
            "comentario":comen_val
        }
        dc.guardar_venta(registro)

        if es_carrito and lista_carrito is not None:
            lista_carrito.clear()
            if boton_carrito is not None:
                boton_carrito.config(text="Ver Carrito (0)")

        if callback_menu is not None:
            callback_menu()

        regis.destroy()
        _mostrar_ticket(parent if parent is not None else regis,nombre_val,items_a_cobrar,subtotal,descuento,iva,total,monto,calif_val,comen_val)

    tk.Button(regis,text="Pagar",fg="white",bg="lime green",font=("Arial",12,"bold"),padx=14,pady=4,command=pagado).pack(pady=10)