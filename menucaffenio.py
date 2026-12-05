import tkinter as tk

menu=tk.Tk()
menu.title("SISTEMA CAFFENIO")
menu.geometry("550x300")
menu.configure(bg="ghost white")

etiquetatit=tk.Label(menu,text="Menú CAFFENIO")
etiquetatit.config(fg="salmon4",bg="LightYellow2",font=("Arial",12,"bold"))
etiquetatit.pack()

espacio=tk.Frame(menu)
espacio.configure(width=20,height=700,bg="ghost white")
espacio.back() 

marco=tk.Frame(menu)
marco.configure(width=400,height=300,bg="red3",bd=5)

etlatte=tk.Label(marco)
etlatte.config(fg="white",bg="red3",font=("Arial",12,"bold"))

fondo=tk.Frame(marco)
fondo.configure(width=100,height=100,bg="ivory2",bd=5)

btlatte=tk.Button(marco,text="Ordenar")

marco.pack()
fondo.pack()
etlatte.pack()
btlatte.pack()

menu.mainloop()
