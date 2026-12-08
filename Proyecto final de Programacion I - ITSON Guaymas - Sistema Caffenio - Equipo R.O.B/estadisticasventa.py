import statistics
import tkinter as tk
import datos_caffenio as dc
import matplotlib.pyplot as plt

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
    tk.Label(win,text=resumen,bg="ivory2",fg="gray15",font=("Arial",10,"bold"),justify="left",bd=2,relief="groove",padx=12,pady=8).pack(fill="x",padx=20,pady=10)

    def mostrar_grafica(datos,titulo,etiqueta_y,es_dinero=True):
        etiquetas=list(datos.keys())
        valores=list(datos.values())

        plt.figure(figsize=(8,5))
        barras=plt.bar(etiquetas, valores,color="#8b4c39",edgecolor="#5c3023",width=0.55)
        plt.title(titulo, fontsize=12, fontweight="bold")
        plt.ylabel(etiqueta_y)
        plt.xticks(rotation=20, ha="right")
        plt.grid(axis="y",linestyle="--",alpha=0.4)

        max_val=max(valores) if valores else 1
        plt.ylim(0,max_val*1.18)

        for barra in barras:
            altura=barra.get_height()
            texto_val=f"${altura:.2f}" if es_dinero else f"{int(altura)}"
            plt.text(
                barra.get_x()+barra.get_width()/2,
                altura+(max_val*0.02),
                texto_val, ha="center", va="bottom", fontsize=9, fontweight="bold"
            )

        plt.tight_layout()
        plt.show()

    tk.Label(win,text="Ver gráficas de barras:",bg="ghost white",fg="salmon4",font=("Arial",10,"bold")).pack(pady=(8,6))

    tk.Button(win,text="Dinero recaudado por producto",bg="salmon4",fg="white",font=("Arial",10,"bold"),width=32,pady=4,command=lambda:mostrar_grafica(dinero_por_prod,"Dinero Recaudado por Producto (Subtotal)","Pesos ($)",True)).pack(pady=4)

    tk.Button(win,text="Unidades vendidas por producto",bg="gray30",fg="white",font=("Arial",10,"bold"),width=32,pady=4,command=lambda:mostrar_grafica(unidades_por_prod,"Unidades Vendidas por Producto","Unidades",False)).pack(pady=4)

    tk.Button(win,text="Dinero por producto y tamaño",bg="gray30",fg="white",font=("Arial",10,"bold"),width=32,pady=4,command=lambda:mostrar_grafica(dinero_por_tam,"Dinero Recaudado por Producto y Tamaño","Pesos ($)",True)).pack(pady=4)