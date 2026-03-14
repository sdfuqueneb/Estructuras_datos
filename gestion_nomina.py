"""
Gestión de Nómina de Empleados - Constructora Mejor
Aplicación de escritorio para gestionar el pago de nómina de empleados.
Autor: Hernando Arbey Robles Puentes
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime


# Diccionario constante con los cargos y sus salarios diarios
SALARIOS = {
    "Servicios Generales": 40000,
    "Administrativo": 50000,
    "Electricista": 60000,
    "Mecánico": 80000,
    "Soldador": 90000,
}


class GestionEmpleados:
    """Clase pública que almacena los datos del empleado y calcula la nómina."""

    def __init__(self):
        self.identificacion: str = ""
        self.nombre_completo: str = ""
        self.genero: str = ""
        self.cargo_laboral: str = ""
        self.salario_dia: int = 0
        self.dias_laborados: int = 0
        self.fecha_registro: datetime = None

    def calcular_nomina(self, cargo_laboral: str, salario_dia: int) -> int:
        """Calcula el total a pagar: dias_laborados × salario_dia."""
        return self.dias_laborados * salario_dia


class FrameLogin(tk.Frame):
    """Pantalla de login con contraseña de acceso."""

    def __init__(self, parent, on_login_exitoso):
        super().__init__(parent)
        self.on_login_exitoso = on_login_exitoso

        # Etiqueta nombre de la aplicación
        tk.Label(self, text="Gestión de Empleados", font=("Arial", 16, "bold")).pack(pady=(30, 5))

        # Etiqueta nombre del autor
        tk.Label(self, text="Hernando Arbey Robles Puentes", font=("Arial", 11)).pack(pady=(0, 20))

        # Campo de contraseña enmascarado con asteriscos
        tk.Label(self, text="Contraseña:").pack(pady=(10, 0))
        self.entry_password = tk.Entry(self, show="*")
        self.entry_password.pack(pady=5)

        # Botón Ingresar
        tk.Button(self, text="Ingresar", command=self.validar_acceso).pack(pady=10)

    def validar_acceso(self):
        """Valida la contraseña ingresada. '4682' navega a registro, otra muestra error."""
        password = self.entry_password.get()
        if password == "4682":
            self.on_login_exitoso()
        else:
            messagebox.showerror("Error", "Contraseña incorrecta")


class FrameRegistro(tk.Frame):
    """Pantalla de registro de datos del empleado."""

    def __init__(self, parent, empleado, on_calcular, on_salir):
        super().__init__(parent)
        self.empleado = empleado
        self.on_calcular = on_calcular
        self.on_salir = on_salir

        tk.Label(self, text="Registro de Empleado", font=("Arial", 14, "bold")).pack(pady=(10, 10))

        # Frame contenedor de campos
        frame_campos = tk.Frame(self)
        frame_campos.pack(padx=20, pady=5)

        # Identificación
        tk.Label(frame_campos, text="Identificación:").grid(row=0, column=0, sticky="w", pady=3)
        self.entry_identificacion = tk.Entry(frame_campos)
        self.entry_identificacion.grid(row=0, column=1, pady=3, padx=5)

        # Nombre completo
        tk.Label(frame_campos, text="Nombre completo:").grid(row=1, column=0, sticky="w", pady=3)
        self.entry_nombre = tk.Entry(frame_campos)
        self.entry_nombre.grid(row=1, column=1, pady=3, padx=5)

        # Género (radio buttons)
        tk.Label(frame_campos, text="Género:").grid(row=2, column=0, sticky="w", pady=3)
        frame_genero = tk.Frame(frame_campos)
        frame_genero.grid(row=2, column=1, sticky="w", pady=3)
        self.var_genero = tk.StringVar(value="")
        tk.Radiobutton(frame_genero, text="Masculino", variable=self.var_genero, value="Masculino").pack(side="left")
        tk.Radiobutton(frame_genero, text="Femenino", variable=self.var_genero, value="Femenino").pack(side="left")

        # Cargo (combobox)
        tk.Label(frame_campos, text="Cargo:").grid(row=3, column=0, sticky="w", pady=3)
        self.combo_cargo = ttk.Combobox(frame_campos, values=list(SALARIOS.keys()), state="readonly")
        self.combo_cargo.grid(row=3, column=1, pady=3, padx=5)
        self.combo_cargo.bind("<<ComboboxSelected>>", self.on_cargo_change)

        # Salario día (deshabilitado)
        tk.Label(frame_campos, text="Salario día:").grid(row=4, column=0, sticky="w", pady=3)
        self.entry_salario = tk.Entry(frame_campos, state="disabled")
        self.entry_salario.grid(row=4, column=1, pady=3, padx=5)

        # Días laborados
        tk.Label(frame_campos, text="Días laborados:").grid(row=5, column=0, sticky="w", pady=3)
        self.entry_dias = tk.Entry(frame_campos)
        self.entry_dias.grid(row=5, column=1, pady=3, padx=5)

        # Frame de botones
        frame_botones = tk.Frame(self)
        frame_botones.pack(pady=15)

        tk.Button(frame_botones, text="Guardar Registro", command=self.guardar_registro).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Calcular Nomina / Mostrar Reporte", command=self.calcular_y_mostrar).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Salir", command=self.salir).pack(side="left", padx=5)

    def on_cargo_change(self, event=None):
        """Actualiza el campo salario día según el cargo seleccionado."""
        cargo = self.combo_cargo.get()
        if cargo in SALARIOS:
            self.entry_salario.config(state="normal")
            self.entry_salario.delete(0, tk.END)
            self.entry_salario.insert(0, str(SALARIOS[cargo]))
            self.entry_salario.config(state="disabled")

    def guardar_registro(self):
        """Valida campos obligatorios y almacena datos en la instancia GestionEmpleados."""
        identificacion = self.entry_identificacion.get().strip()
        nombre = self.entry_nombre.get().strip()
        genero = self.var_genero.get()
        cargo = self.combo_cargo.get()
        dias = self.entry_dias.get().strip()

        # Validar campos obligatorios
        campos_faltantes = []
        if not identificacion:
            campos_faltantes.append("Identificación")
        if not nombre:
            campos_faltantes.append("Nombre completo")
        if not genero:
            campos_faltantes.append("Género")
        if not cargo:
            campos_faltantes.append("Cargo")
        if not dias:
            campos_faltantes.append("Días laborados")

        if campos_faltantes:
            messagebox.showwarning("Campos faltantes", f"Complete los siguientes campos:\n{', '.join(campos_faltantes)}")
            return

        # Validar que días laborados sea numérico
        if not dias.isdigit():
            messagebox.showwarning("Dato inválido", "Días laborados debe ser un valor numérico.")
            return

        # Almacenar datos en la instancia GestionEmpleados
        self.empleado.identificacion = identificacion
        self.empleado.nombre_completo = nombre
        self.empleado.genero = genero
        self.empleado.cargo_laboral = cargo
        self.empleado.salario_dia = SALARIOS[cargo]
        self.empleado.dias_laborados = int(dias)
        self.empleado.fecha_registro = datetime.now()

        messagebox.showinfo("Registro guardado", "Los datos del empleado han sido guardados correctamente.")

    def calcular_y_mostrar(self):
        """Invoca el cálculo de nómina y navega a la pantalla de reporte."""
        if not self.empleado.nombre_completo:
            messagebox.showwarning("Sin datos", "Primero debe guardar el registro del empleado.")
            return

        self.empleado.calcular_nomina(self.empleado.cargo_laboral, self.empleado.salario_dia)
        self.on_calcular()

    def salir(self):
        """Muestra diálogo de confirmación y cierra la aplicación si el usuario confirma."""
        if messagebox.askyesno("Confirmar salida", "¿Desea salir de la aplicación?"):
            self.on_salir()


class FrameReporte(tk.Frame):
    """Pantalla de reporte con datos del empleado y total a pagar."""

    def __init__(self, parent, empleado, on_regresar):
        super().__init__(parent)
        self.empleado = empleado
        self.on_regresar = on_regresar

        tk.Label(self, text="Reporte de Nómina", font=("Arial", 14, "bold")).pack(pady=(15, 10))

        # Frame contenedor de datos
        frame_datos = tk.Frame(self)
        frame_datos.pack(padx=20, pady=5)

        # Labels de datos del empleado
        labels = [
            "Nombre completo:", "Identificación:", "Género:",
            "Cargo laboral:", "Días laborados:", "Fecha de registro:",
            "Salario día:", "Total a pagar:"
        ]
        self.valores = {}
        for i, texto in enumerate(labels):
            tk.Label(frame_datos, text=texto, font=("Arial", 10, "bold")).grid(row=i, column=0, sticky="w", pady=3)
            lbl_valor = tk.Label(frame_datos, text="", font=("Arial", 10))
            lbl_valor.grid(row=i, column=1, sticky="w", pady=3, padx=10)
            self.valores[texto] = lbl_valor

        # Botón Regresar
        tk.Button(self, text="Regresar", command=self.on_regresar).pack(pady=15)

    def actualizar_datos(self):
        """Actualiza las etiquetas del reporte con los datos actuales del empleado."""
        total = self.empleado.calcular_nomina(self.empleado.cargo_laboral, self.empleado.salario_dia)
        self.valores["Nombre completo:"].config(text=self.empleado.nombre_completo)
        self.valores["Identificación:"].config(text=self.empleado.identificacion)
        self.valores["Género:"].config(text=self.empleado.genero)
        self.valores["Cargo laboral:"].config(text=self.empleado.cargo_laboral)
        self.valores["Días laborados:"].config(text=str(self.empleado.dias_laborados))
        fecha = self.empleado.fecha_registro.strftime("%Y-%m-%d %H:%M:%S") if self.empleado.fecha_registro else ""
        self.valores["Fecha de registro:"].config(text=fecha)
        self.valores["Salario día:"].config(text=f"${self.empleado.salario_dia:,}")
        self.valores["Total a pagar:"].config(text=f"${total:,}")



class App:
    """Clase principal que gestiona la ventana Tk y la navegación entre pantallas."""

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Gestión de Empleados - Constructora Mejor")
        self.root.geometry("500x450")
        self.root.resizable(False, False)

        self.empleado = GestionEmpleados()

        # Crear los tres frames
        self.frame_login = FrameLogin(self.root, on_login_exitoso=lambda: self.mostrar_frame(self.frame_registro))
        self.frame_registro = FrameRegistro(
            self.root,
            empleado=self.empleado,
            on_calcular=self._mostrar_reporte,
            on_salir=self.root.destroy,
        )
        self.frame_reporte = FrameReporte(
            self.root,
            empleado=self.empleado,
            on_regresar=lambda: self.mostrar_frame(self.frame_registro),
        )

        # Mostrar pantalla de login al iniciar
        self.frame_actual = None
        self.mostrar_frame(self.frame_login)

    def mostrar_frame(self, frame):
        """Oculta el frame actual y muestra el frame indicado."""
        if self.frame_actual is not None:
            self.frame_actual.pack_forget()
        frame.pack(fill="both", expand=True)
        self.frame_actual = frame

    def _mostrar_reporte(self):
        """Actualiza datos del reporte y navega a la pantalla de reporte."""
        self.frame_reporte.actualizar_datos()
        self.mostrar_frame(self.frame_reporte)

    def run(self):
        """Inicia el bucle principal de la aplicación."""
        self.root.mainloop()


if __name__ == "__main__":
    app = App()
    app.run()



class App:
    """Clase principal que gestiona la ventana Tk y la navegación entre pantallas."""

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Gestión de Empleados - Constructora Mejor")
        self.root.geometry("500x450")
        self.root.resizable(False, False)

        self.empleado = GestionEmpleados()

        # Crear los tres frames
        self.frame_login = FrameLogin(self.root, on_login_exitoso=lambda: self.mostrar_frame(self.frame_registro))
        self.frame_registro = FrameRegistro(
            self.root,
            empleado=self.empleado,
            on_calcular=self._mostrar_reporte,
            on_salir=self.root.destroy,
        )
        self.frame_reporte = FrameReporte(
            self.root,
            empleado=self.empleado,
            on_regresar=lambda: self.mostrar_frame(self.frame_registro),
        )

        # Mostrar pantalla de login al iniciar
        self.frame_actual = None
        self.mostrar_frame(self.frame_login)

    def mostrar_frame(self, frame):
        """Oculta el frame actual y muestra el frame indicado."""
        if self.frame_actual is not None:
            self.frame_actual.pack_forget()
        frame.pack(fill="both", expand=True)
        self.frame_actual = frame

    def _mostrar_reporte(self):
        """Actualiza datos del reporte y navega a la pantalla de reporte."""
        self.frame_reporte.actualizar_datos()
        self.mostrar_frame(self.frame_reporte)

    def run(self):
        """Inicia el bucle principal de la aplicación."""
        self.root.mainloop()


if __name__ == "__main__":
    app = App()
    app.run()
