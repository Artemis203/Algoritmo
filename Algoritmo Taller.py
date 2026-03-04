import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import time
import os


# Leer archivo txt

def leer_archivo(ruta):
    personas = []
    
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            lineas = archivo.readlines()
            
            if not lineas:
                raise ValueError("El archivo está vacío.")
            
            for numero_linea, linea in enumerate(lineas, start=1):
                linea = linea.strip()
                
                if not linea:
                    raise ValueError(f"Línea {numero_linea} vacía.")
                
                partes = linea.split(",")
                
                if len(partes) != 3:
                    raise ValueError(
                        f"Estructura incorrecta en línea {numero_linea}. "
                        "Debe tener formato: apellido,nombre,cedula"
                    )
                
                apellido = partes[0].strip()
                nombre = partes[1].strip()
                cedula_str = partes[2].strip()
                
                if not apellido or not nombre or not cedula_str:
                    raise ValueError(
                        f"Campos vacíos en línea {numero_linea}."
                    )
                
                if not cedula_str.isdigit():
                    raise ValueError(
                        f"La cédula en línea {numero_linea} debe ser numérica."
                    )
                
                persona = {
                    "apellido": apellido,
                    "nombre": nombre,
                    "cedula": int(cedula_str)
                }
                
                personas.append(persona)
        
        if not personas:
            raise ValueError("El archivo no contiene registros válidos.")
        
        return personas
    
    except ValueError as ve:
        messagebox.showerror("Error de validación", str(ve))
        return []
    
    except FileNotFoundError:
        messagebox.showerror("Error", "El archivo no fue encontrado.")
        return []
    
    except PermissionError:
        messagebox.showerror("Error", "No tienes permisos para leer este archivo.")
        return []
    
    except Exception as e:
        messagebox.showerror("Error inesperado", str(e))
        return []


# QuickSort 

def quicksort(lista):
    if len(lista) <= 1:
        return lista
    
    pivote = lista[len(lista) // 2]["apellido"]
    
    menores = [x for x in lista if x["apellido"] < pivote]
    iguales = [x for x in lista if x["apellido"] == pivote]
    mayores = [x for x in lista if x["apellido"] > pivote]
    
    return quicksort(menores) + iguales + quicksort(mayores)


# Guardar por orden

def guardar_archivo(ruta, lista):
    nombre_base = os.path.splitext(ruta)[0]
    ruta_salida = f"{nombre_base}_ordenado.txt"
    
    with open(ruta_salida, "w", encoding="utf-8") as archivo:
        for persona in lista:
            linea = f"{persona['apellido']},{persona['nombre']},{persona['cedula']}\n"
            archivo.write(linea)
    
    return ruta_salida


# Main fun

def seleccionar_archivo():
    ruta = filedialog.askopenfilename(
        filetypes=[("Archivos TXT", "*.txt")]
    )
    
    if not ruta:
        return
    
    # Reiniciar barra
    barra_progreso["value"] = 0
    
    # Limpiar resultado
    resultado_text.config(state="normal")
    resultado_text.delete("1.0", tk.END)
    resultado_text.config(state="disabled")
    
    ventana.update_idletasks()
    
    personas = leer_archivo(ruta)
    
    if not personas:
        return
    
    inicio = time.time()
    
    barra_progreso["value"] = 30
    ventana.update_idletasks()
    
    personas_ordenadas = quicksort(personas)
    
    barra_progreso["value"] = 80
    ventana.update_idletasks()
    
    fin = time.time()
    tiempo = round(fin - inicio, 5)
    
    # Mostrar resultados
    resultado_text.config(state="normal")
    
    resultado_text.insert(tk.END, f"Archivo procesado: {os.path.basename(ruta)}\n")
    resultado_text.insert(tk.END, f"Tiempo de ordenamiento: {tiempo} segundos\n\n")
    
    for p in personas_ordenadas:
        resultado_text.insert(
            tk.END,
            f"{p['apellido']}, {p['nombre']}, {p['cedula']}\n"
        )
    
    resultado_text.config(state="disabled")
    
    ruta_salida = guardar_archivo(ruta, personas_ordenadas)
    
    barra_progreso["value"] = 100
    
    messagebox.showinfo(
        "Éxito",
        f"Archivo ordenado guardado como:\n{ruta_salida}"
    )


def limpiar():
    barra_progreso["value"] = 0
    resultado_text.config(state="normal")
    resultado_text.delete("1.0", tk.END)
    resultado_text.config(state="disabled")


# GUI

ventana = tk.Tk()
ventana.title("Algoritmo de QuickSort")
ventana.geometry("750x550")

frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=10)

boton = tk.Button(
    frame_botones,
    text="Seleccionar archivo txt",
    command=seleccionar_archivo,
    height=2,
    width=25
)
boton.grid(row=0, column=0, padx=10)

boton_limpiar = tk.Button(
    frame_botones,
    text="Limpiar",
    command=limpiar,
    height=2,
    width=15
)
boton_limpiar.grid(row=0, column=1, padx=10)

barra_progreso = ttk.Progressbar(
    ventana,
    mode="determinate",
    maximum=100
)
barra_progreso.pack(fill="x", padx=20, pady=5)

resultado_text = tk.Text(
    ventana,
    wrap="none",
    state="disabled"
)
resultado_text.pack(expand=True, fill="both", padx=10, pady=10)

ventana.mainloop()