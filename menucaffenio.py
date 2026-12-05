import tkinter as tk

menu=tk.Tk()
menu.title("SISTEMA CAFFENIO")
menu.geometry("550x300")
menu.configure(bg="ghost white")

etiquetatit=tk.Label(menu,text="Menú CAFFENIO")
etiquetatit.config(fg="salmon4",bg="LightYellow2",font=("Arial",12,"bold"))
etiquetatit.pack()

marco=tk.Frame(menu)
marco.configure(width=400,height=300,bg="red3",bd=5)

fondo=tk.Frame(marco)
fondo.configure(width=100,height=100,bg="ivory2",bd=5)

boton=tk.Button(marco,text="Ordenar")

marco.pack()
fondo.pack()
boton.pack()

menu.mainloop()
