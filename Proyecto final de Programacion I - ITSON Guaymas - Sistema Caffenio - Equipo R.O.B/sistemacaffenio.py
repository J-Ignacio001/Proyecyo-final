import tkinter as tk
import menucliente
import ingresoempleado
import ingresodirector

def main():
    root=tk.Tk()
    root.title("SISTEMA CAFFENIO - Inicio")
    root.geometry("460x360")
    root.configure(bg="ghost white")

    tk.Label(root,text="SISTEMA CAFFENIO",fg="salmon4",bg="LightYellow2",font=("Arial",16,"bold"),padx=15,pady=8).pack(pady=(25,10))
    tk.Label(root,text="Selecciona el sistema al que deseas ingresar:",bg="ghost white",font=("Arial",11,"bold")).pack(pady=(5,20))

    tk.Button(root,text="Sistema Cliente",bg="red3",fg="white",font=("Arial",12,"bold"),width=22,pady=8,command=lambda:menucliente.abrir_menu_cliente(root)).pack(pady=8)
    tk.Button(root,text="Sistema Trabajador",bg="salmon4",fg="white",font=("Arial",12,"bold"),width=22,pady=8,command=lambda:ingresoempleado.abrir_ingreso_empleado(root)).pack(pady=8)
    tk.Button(root,text="Sistema Director",bg="gray20",fg="white",font=("Arial",12,"bold"),width=22,pady=8,command=lambda:ingresodirector.abrir_ingreso_director(root)).pack(pady=8)

    root.mainloop()

if __name__=="__main__":
    main()