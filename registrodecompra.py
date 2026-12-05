import tkinter as tk

def mostrarreg():
    regis=tk.Tk()
    regis.title("Registro de compra")
    regis.geometry("550x400")
    regis.configure(bg="ghost white")

    etit=tk.Label(regis,text="Registro de compra")
    etit.config(fg="salmon4",bg="LightYellow2",font=("Arial",12,"bold"))
    etit.pack()

    eing=tk.Label(regis,"Ingrese su nombre")
    eing.pack()

    innombre=tk.Entry(regis)
    innombre.pack()

    etdin=tk.Label(regis,"Dinero a depositar")
    etdin.pack()

    indinero=tk.Entry(regis)
    indinero.pack()

    etcup=tk.Label(regis,text="(Opcional) Ingrese un cupon de descuento")
    etcup.pack()

    incup=tk.Entry(regis)
    incup.pack()

    btpagar=tk.Button(regis,text="Pagar")
    btpagar.config(fg="white",bg="lime green",font=("Arial",12))
    btpagar.pack()


