import tkinter as tk

menu=tk.Tk()
menu.title("SISTEMA CAFFENIO")
menu.geometry("550x300")
menu.configure(bg="lightblue")

marco=tk.Frame(menu)
marco.configure(width=400,height=300,bg="red",bd=5)

fondo=tk.Frame(marco)
fondo.configure(width=100,height=100,bg="blue",bd=5)

boton=tk.Button(marco,text="Pedir")

marco.pack()
fondo.pack()
boton.pack()

menu.mainloop()
