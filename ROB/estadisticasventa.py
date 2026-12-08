import statistics
import tkinter as tk
import datos_caffenio as dc

def abrir_estadisticas(parent):
    win=tk.Toplevel(parent)
    win.title("Estadísticas de Ventas - CAFFENIO")
    win.geometry("580x480")
    win.configure(bg="ghost white")
    win.grab_set()

    tk.Label(win,text="Estadísticas de Ventas",fg="salmon4",bg="LightYellow2",font=("Arial",13,"bold")).pack(pady=(12,8))

    ventas=dc.cargar_ventas()
    if not ventas:
        tk.Label(win,text="Aún no hay ventas registradas.",bg="ghost white",font=("Arial",11,"italic")).pack(pady=40)
        return

    totales_venta=[v["total"] for v in ventas]
    promedio=statistics.mean(totales_venta)
    total_recaudado=sum(totales_venta)

    unidades_por_prod={}
    dinero_por_prod={}
    dinero_por_tam={}

    for v in ventas:
        for item in v["productos"]:
            nom=item["cafe"].capitalize()
            tam=item["tamanio"]
            cant=item["cantidad"]
            sub=item["precio_unitario"]*cant

            unidades_por_prod[nom]=unidades_por_prod.get(nom,0)+cant
            dinero_por_prod[nom]=dinero_por_prod.get(nom,0)+sub
            clave_t=f"{nom} ({tam})"
            dinero_por_tam[clave_t]=dinero_por_tam.get(clave_t,0)+sub

    mas_vendido=max(unidades_por_prod,key=unidades_por_prod.get)

    resumen=(
        f"Total de ventas realizadas: {len(ventas)}\n"
        f"Dinero total recaudado (con IVA/desc): ${total_recaudado:.2f}\n"
        f"Promedio por venta: ${promedio:.2f}\n"
        f"Producto más vendido: {mas_vendido} ({unidades_por_prod[mas_vendido]} unidades)"
    )
    tk.Label(win,text=resumen,bg="ivory2",fg="gray15",font=("Arial",10,"bold"),justify="left",bd=2,relief="groove",padx=12,pady=8).pack(fill="x",padx=20,pady=6)

    tk.Label(win,text="Dinero recaudado por producto y tamaño (Subtotal):",bg="ghost white",fg="salmon4",font=("Arial",10,"bold")).pack(pady=(10,4))

    texto=tk.Text(win,height=12,bg="ivory2",font=("Arial",10))
    texto.pack(fill="both",expand=True,padx=20,pady=(0,15))

    texto.insert("end","--- POR PRODUCTO ---\n")
    for nom,din in dinero_por_prod.items():
        texto.insert("end",f"{nom}: ${din:.2f} ({unidades_por_prod[nom]} uds)\n")

    texto.insert("end","\n--- POR PRODUCTO Y TAMAÑO ---\n")
    for clave,din in dinero_por_tam.items():
        texto.insert("end",f"{clave}: ${din:.2f}\n")

    texto.config(state="disabled")