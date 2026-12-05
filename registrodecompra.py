import tkinter as tk

def mostrarreg():
    regis=tk.Tk()
    regis.title("Registro de compra")
    regis.geometry("550x400")
    regis.configure(bg="ghost white")

    vcontrol=tk.IntVar()

    etit=tk.Label(regis,text="Registro de compra")
    etit.config(fg="salmon4",bg="LightYellow2",font=("Arial",12,"bold"))
    etit.pack()

    eing=tk.Label(regis,text="Ingrese su nombre")
    eing.pack()

    innombre=tk.Entry(regis)
    innombre.pack()

    etdin=tk.Label(regis,text="Dinero a depositar")
    etdin.pack()

    indinero=tk.Entry(regis)
    indinero.pack()

    etcup=tk.Label(regis,text="(Opcional) Ingrese un cupon de descuento")
    etcup.pack()

    incup=tk.Entry(regis)
    incup.pack()

    etcalif=tk.Label(regis,text="(Opcional) Califique su experiencia (del 1 al 5)")
    etcalif.pack()

    estrella1=tk.Radiobutton(regis,text=1,variable=vcontrol,value=1)
    estrella2=tk.Radiobutton(regis,text=2,variable=vcontrol,value=2)
    estrella3=tk.Radiobutton(regis,text=3,variable=vcontrol,value=3)
    estrella4=tk.Radiobutton(regis,text=4,variable=vcontrol,value=4)
    estrella5=tk.Radiobutton(regis,text=5,variable=vcontrol,value=5)

    estrella1.pack()
    estrella2.pack()
    estrella3.pack()
    estrella4.pack()
    estrella5.pack()

    etcom=tk.Label(regis,text="(Opcional) Escribe un comentario sobre su experiencia")
    etcom.pack()

    incomen=tk.Entry(regis)
    incomen.pack()


    btpagar=tk.Button(regis,text="Pagar")
    btpagar.config(fg="white",bg="lime green",font=("Arial",12))
    btpagar.pack()

    etconfirmacompra=tk.Label(regis,text="")
    etconfirmacompra.pack()

    def pagado():
        etconfirmacompra.config(text="Su compra se ha realizado con éxito")

    btpagar.config(command=pagado)

    regis.mainloop()



