import tkinter as tk
import datos_caffenio as dc

COLORES_PASTEL=("#d9534f","#f0ad4e","#ffd700","#5bc0de","#5cb85c")

def abrir_opiniones(parent):
    win=tk.Toplevel(parent)
    win.title("Opiniones de la Comunidad - CAFFENIO")
    win.geometry("920x520")
    win.configure(bg="ghost white")
    win.grab_set()

    tk.Label(win,text="Opiniones y Valoraciones de Clientes",fg="salmon4",bg="LightYellow2",font=("Arial",13,"bold")).pack(pady=(10,6))

    cuerpo=tk.Frame(win,bg="ghost white")
    cuerpo.pack(fill="both",expand=True,padx=12,pady=8)

    #Panel izquierdo: Scroll de comentarios
    panel_izq=tk.Frame(cuerpo,bg="ghost white")
    panel_izq.pack(side="left",fill="both",expand=True,padx=(0,10))

    tk.Label(panel_izq,text="Comentarios de clientes:",bg="ghost white",font=("Arial",10,"bold")).pack(anchor="w")

    canvas_com=tk.Canvas(panel_izq,bg="ghost white",highlightthickness=0)
    sb=tk.Scrollbar(panel_izq,orient="vertical",command=canvas_com.yview)
    canvas_com.configure(yscrollcommand=sb.set)
    sb.pack(side="right",fill="y")
    canvas_com.pack(side="left",fill="both",expand=True)

    frame_com=tk.Frame(canvas_com,bg="ghost white")
    vid=canvas_com.create_window((0,0),window=frame_com,anchor="n")
    frame_com.bind("<Configure>",lambda e:canvas_com.configure(scrollregion=canvas_com.bbox("all")))
    canvas_com.bind("<Configure>",lambda e:canvas_com.itemconfig(vid,width=e.width))

    ventas=dc.cargar_ventas()
    conteo_estrellas={1:0,2:0,3:0,4:0,5:0}
    hay_comentarios=False

    for v in ventas:
        cal=v.get("calificacion",0)
        if cal in conteo_estrellas:
            conteo_estrellas[cal]+=1
        com=v.get("comentario","").strip()
        if com:
            hay_comentarios=True
            card=tk.Frame(frame_com,bg="ivory2",bd=2,relief="groove",padx=10,pady=6)
            card.pack(fill="x",pady=4)
            tk.Label(card,text=f"{v['cliente']}  |  {v['fecha']}",bg="ivory2",fg="salmon4",font=("Arial",9,"bold")).pack(anchor="w")
            tk.Label(card,text=com,bg="ivory2",wraplength=360,justify="left",font=("Arial",9)).pack(anchor="w",pady=(2,0))

    if not hay_comentarios:
        tk.Label(frame_com,text="No hay comentarios registrados aún.",bg="ghost white",font=("Arial",10,"italic")).pack(pady=20)

    #Panel derecho: Gráfica de pastel nativa y conteo
    panel_der=tk.Frame(cuerpo,bg="ghost white")
    panel_der.pack(side="right",fill="both",expand=True)

    resumen_txt=" | ".join([f"{e}★: {c}" for e,c in conteo_estrellas.items()])
    tk.Label(panel_der,text=f"Conteo de valoraciones:\n{resumen_txt}",bg="ivory2",fg="gray15",font=("Arial",9,"bold"),padx=8,pady=6).pack(pady=(0,6))

    lienzo=tk.Canvas(panel_der,width=340,height=340,bg="ghost white",highlightthickness=0)
    lienzo.pack(pady=5)

    total_votos=sum(conteo_estrellas.values())
    if total_votos>0:
        inicio=0.0
        for idx,(est,cant) in enumerate(conteo_estrellas.items()):
            if cant>0:
                grados=(cant/total_votos)*360
                color=COLORES_PASTEL[idx]
                if grados>=359.9:
                    lienzo.create_oval(50,30,290,270,fill=color,outline="white",width=2)
                else:
                    lienzo.create_arc(50,30,290,270,start=inicio,extent=grados,fill=color,outline="white",width=2)
                inicio+=grados

        leyenda=tk.Frame(panel_der,bg="ghost white")
        leyenda.pack()
        for idx,(est,cant) in enumerate(conteo_estrellas.items()):
            porc=round((cant/total_votos)*100,1)
            item_l=tk.Frame(leyenda,bg="ghost white")
            item_l.pack(side="left",padx=6)
            tk.Label(item_l,text="■",fg=COLORES_PASTEL[idx],bg="ghost white",font=("Arial",12,"bold")).pack(side="left")
            tk.Label(item_l,text=f"{est}★ ({porc}%)",bg="ghost white",font=("Arial",8,"bold")).pack(side="left")
    else:
        lienzo.create_text(170,170,text="Sin calificaciones aún",font=("Arial",11,"italic"),fill="gray40")