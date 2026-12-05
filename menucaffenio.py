import tkinter as tk
import registrodecompra as regcom

menu=tk.Tk()
menu.title("SISTEMA CAFFENIO")
menu.geometry("700x500")
menu.configure(bg="ghost white")

etiquetatit=tk.Label(menu,text="Menú CAFFENIO")
etiquetatit.config(fg="salmon4",bg="LightYellow2",font=("Arial",12,"bold"))
etiquetatit.pack()

espacio=tk.Frame(menu)
espacio.configure(width=700,height=20,bg="ghost white")
espacio.pack() 

marco=tk.Frame(menu)
marco.configure(width=400,height=300,bg="red3",bd=5)

etlatte=tk.Label(marco,text="Latte")
etlatte.config(fg="white",bg="red3",font=("Arial",12,"bold"))

fondo=tk.Frame(marco)
fondo.configure(width=100,height=100,bg="ivory2",bd=5)

btlatte=tk.Button(marco,text="Ordenar")

marco.pack()
fondo.pack()
etlatte.pack()
btlatte.pack()
btlatte.config(command=regcom.mostrarreg)

espacio1=tk.Frame(menu)
espacio1.configure(width=700,height=20,bg="ghost white")
espacio1.pack() 

marco1=tk.Frame(menu)
marco1.configure(width=400,height=300,bg="red3",bd=5) 

etcapu=tk.Label(marco1,text="Capuchino")
etcapu.config(fg="white",bg="red3",font=("Arial",12,"bold"))

fondo1=tk.Frame(marco1)
fondo1.configure(width=100,height=100,bg="ivory2",bd=5)

btcapu=tk.Button(marco1,text="Ordenar")

marco1.pack()
fondo1.pack()
etcapu.pack()
btcapu.pack()
btcapu.config(command=regcom.mostrarreg)

menu.mainloop()
