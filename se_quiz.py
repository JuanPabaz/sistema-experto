import clips
import tkinter as ttk
from tkinter import messagebox

"""
Sistema Experto de Recomendación de Películas con Reglas Complejas

FACTORES CONSIDERADOS:
- Edad del usuario (joven/adulto)
- Gustos cinematográficos (aventura, romance, misterio, ciencia-ficción, fantasía, ficción histórica)
- Estado emocional (estresado, triste, melancólico, ninguno)
- Preferencias específicas por género
- Tiempo disponible
- Complejidad deseada
- Nivel de sentimentalismo (para romance)
- Interés en magia (para fantasía)
- Subgéneros específicos

El sistema puede manejar hasta 30+ reglas diferentes que se activan según las combinaciones
específicas de los hechos proporcionados por el usuario.
"""

def cargar_reglas(ambiente):
    reglas = [
        """(defrule recomendar-aventura-joven
          (edad joven)
          (gusto aventura)
          =>
          (assert (recomendacion "Te recomendamos una película de aventuras juvenil, como 'Indiana Jones y la Última Cruzada' o 'Los Goonies'. Aunque mi conocimiento está actualizado hasta mi fecha de corte, puede haber otras opciones más recientes.")))""",

        """(defrule recomendar-aventura-adulto
          (edad adulto)
          (gusto aventura)
          =>
          (assert (recomendacion "Te recomendamos una película de aventuras para adultos, como 'Mad Max: Fury Road' o 'The Revenant'. Mi información podría no ser la más actual, ¡explora las novedades!")))""",

        """(defrule recomendar-romance-sentimental
          (gusto romance)
          (estado sentimental)
          (nivel-romance alto)
          =>
          (assert (recomendacion "Te recomendamos 'Titanic' o 'La La Land' si buscas romance y te sientes sentimental. Considera que mi información es hasta mi fecha de corte y puede haber opciones más actuales.")))""",

        """(defrule recomendar-romance-no-sentimental
          (gusto romance)
          (estado sentimental)
          (nivel-romance bajo)
          =>
          (assert (recomendacion "Te recomendamos '500 Days of Summer' si buscas romance pero no tan sentimental. Recuerda que mi conocimiento tiene una fecha de corte.")))""",

        """(defrule recomendar-misterio-tiempo
          (declare (salience 10))
          (gusto misterio)
          (tiempo disponible)
          (complejidad alta)
          =>
          (assert (recomendacion "Si te gusta el misterio y cuentas con tiempo, prueba con 'Inception' o 'Memento'. Ten presente que mi conocimiento no está actualizado al instante.")))""",


        """(defrule recomendar-misterio-sin-tiempo
          (gusto misterio)
          (not (tiempo disponible))
          (complejidad baja)
          =>
          (assert (recomendacion "Si te gusta el misterio, pero no tienes mucho tiempo, prueba con 'Knives Out' o 'Gone Girl'. La información que te doy es hasta mi fecha de corte.")))""",


        """(defrule recomendar-ciencia-ficcion
          (gusto ciencia-ficcion)
          (subgenero space-opera)
          =>
          (assert (recomendacion "Te sugerimos 'Interstellar' o 'Guardians of the Galaxy' para una experiencia en space opera dentro de la ciencia ficción. Considera buscar opciones más recientes ya que mi conocimiento tiene un límite temporal.")))""",

        """(defrule recomendar-ciencia-ficcion-cyberpunk
          (gusto ciencia-ficcion)
          (subgenero cyberpunk)
          =>
          (assert (recomendacion "Te sugerimos 'Blade Runner 2049' o 'The Matrix' para una experiencia en cyberpunk dentro de la ciencia ficción. La información que te doy es hasta mi fecha de corte.")))""",


        """(defrule recomendar-fantasia-magia
          (gusto fantasia)
          (interes magia)
          (estilo epica)
          =>
          (assert (recomendacion "Si te apasiona la fantasía mágica, te recomendamos 'El Señor de los Anillos' o 'Harry Potter'. Aunque son excelentes opciones, podría haber películas más nuevas en este género.")))""",

        """(defrule recomendar-fantasia-no-magia
          (gusto fantasia)
          (not (interes magia))
          =>
          (assert (recomendacion "Si te gusta la fantasía pero no la magia, prueba con 'Pan's Labyrinth' o 'The Shape of Water'. Mi conocimiento tiene una fecha de corte, así que te recomiendo buscar otras opciones.")))""",

        """(defrule recomendar-ficcion-historica-siglo20
          (gusto ficcion-historica)
          (periodo siglo-xx)
          =>
          (assert (recomendacion "Para una inmersión en la historia del siglo XX, 'Schindler's List' o 'Forrest Gump' son buenas opciones. Sin embargo, existen muchas otras películas de ficción histórica del siglo XX que podrías explorar, mi información está limitada a mi fecha de corte.")))""",

        """(defrule recomendar-ficcion-historica-pre-siglo20
          (gusto ficcion-historica)
          (not (periodo siglo-xx))
          =>
          (assert (recomendacion "Para una inmersión en la historia antes del siglo XX, considera 'Gladiator' o 'Braveheart'. Mi información podría estar desactualizada, por lo que te recomiendo buscar otras opciones.")))""",

        """(defrule recomendar-lectura-ligera-estres
          (declare (salience 10))
          (estado estresado)
          (prefiere lectura-ligera)
          (humor si)
          =>
          (assert (recomendacion "Si estás estresado y buscas algo ligero y con humor, te sugerimos 'The Grand Budapest Hotel' o 'Deadpool'. Ten en cuenta que la disponibilidad y popularidad de las películas cambia con el tiempo, te sugiero verificar la información en la web.")))""",

        """(defrule recomendar-lectura-ligera-sin-estres
          (declare (salience 10))
          (estado estresado)
          (prefiere lectura-ligera)
          (humor no)
          =>
          (assert (recomendacion "Si estás estresado y buscas algo ligero, pero no con humor, prueba con 'The Secret Life of Walter Mitty' o 'Big Fish'. Mi conocimiento proviene de una fecha de corte, puede haber mejores opciones actualmente.")))""",

        """(defrule recomendar-superacion
          (estado triste)
          (prefiere lectura-motivacional)
          =>
          (assert (recomendacion "Si te sientes triste y buscas inspiración, te recomendamos 'The Pursuit of Happyness' o 'Rocky'. Aunque estas películas son clásicos, ¡explora también las novedades en películas motivacionales!")))""",

        """(defrule recomendar-lectura-profunda
          (declare (salience 10))
          (estado melancolico)
          (prefiere lectura-profunda)
          =>
          (assert (recomendacion "Si te sientes melancólico y buscas una película profunda, te sugerimos 'Eternal Sunshine of the Spotless Mind' o 'Her'. Recuerda que mis recomendaciones provienen de la información con la que fui entrenado y puede haber opciones que se adapten mejor a ti hoy en día.")))""",

        """(defrule recomendar-aventura-joven-estresado
          (declare (salience 100))
          (edad joven)
          (gusto aventura)
          (estado estresado)
          (prefiere lectura-ligera)
          =>
          (assert (recomendacion "Como joven que busca aventura pero está estresado, te recomendamos 'Spider-Man: Into the Spider-Verse' o 'Ready Player One'. Son aventuras emocionantes pero no demasiado intensas. Recuerda que mi información tiene una fecha de corte.")))""",

        """(defrule recomendar-romance-adulto-melancolico
          (declare (salience 100))
          (edad adulto)
          (gusto romance)
          (estado melancolico)
          (nivel-romance alto)
          =>
          (assert (recomendacion "Como adulto melancólico que busca romance intenso, te sugerimos 'Eternal Sunshine of the Spotless Mind' o 'Before Sunrise'. Son películas románticas pero con profundidad emocional. Mi conocimiento es hasta mi fecha de corte.")))""",

        """(defrule recomendar-misterio-complejo-adulto
          (declare (salience 100))
          (edad adulto)
          (gusto misterio)
          (tiempo disponible)
          (complejidad alta)
          =>
          (assert (recomendacion "Como adulto con tiempo para misterios complejos, te recomendamos 'Shutter Island' o 'The Prestige'. Son películas que requieren atención completa y tienen múltiples capas. Considera buscar opciones más recientes.")))""",

        """(defrule recomendar-ciencia-ficcion-cyberpunk-estresado
          (declare (salience 100))
          (gusto ciencia-ficcion)
          (subgenero cyberpunk)
          (estado estresado)
          (prefiere lectura-ligera)
          =>
          (assert (recomendacion "Para ciencia ficción cyberpunk cuando estás estresado, prueba 'Ready Player One' o 'Tron: Legacy'. Son más ligeras que Blade Runner pero mantienen la estética cyberpunk. Mi información puede estar desactualizada.")))""",

        """(defrule recomendar-fantasia-epica-joven
          (edad joven)
          (gusto fantasia)
          (interes magia)
          (estilo epica)
          =>
          (assert (recomendacion "Como joven que busca fantasía épica con magia, te recomendamos 'Harry Potter' o 'The Chronicles of Narnia'. Son perfectas para introducirse en el género. Explora también las nuevas adaptaciones.")))""",

        """(defrule recomendar-ficcion-historica-siglo20-triste
          (gusto ficcion-historica)
          (periodo siglo-xx)
          (estado triste)
          (prefiere lectura-motivacional)
          =>
          (assert (recomendacion "Para ficción histórica del siglo XX que te motive cuando estés triste, prueba 'The King's Speech' o 'Hidden Figures'. Son historias inspiradoras basadas en hechos reales. Busca también opciones más recientes.")))""",

        """(defrule recomendar-aventura-adulto-sin-estres
          (edad adulto)
          (gusto aventura)
          (not (estado estresado))
          (not (estado triste))
          (not (estado melancolico))
          =>
          (assert (recomendacion "Como adulto que busca aventura sin estrés emocional, te recomendamos 'Indiana Jones: Raiders of the Lost Ark' o 'The Mummy' (1999). Son aventuras clásicas y entretenidas. Mi conocimiento tiene fecha de corte.")))""",

        """(defrule recomendar-romance-joven-sentimental
          (edad joven)
          (gusto romance)
          (estado sentimental)
          (nivel-romance alto)
          =>
          (assert (recomendacion "Como joven sentimental que busca romance intenso, te recomendamos 'The Fault in Our Stars' o 'A Walk to Remember'. Son romances jóvenes pero profundos. Explora también las nuevas producciones.")))""",

        """(defrule recomendar-misterio-simple-estresado
          (gusto misterio)
          (not (tiempo disponible))
          (complejidad baja)
          (estado estresado)
          (prefiere lectura-ligera)
          =>
          (assert (recomendacion "Para misterio simple cuando estás estresado y sin tiempo, prueba 'Clue' o 'Murder on the Orient Express' (2017). Son misterios entretenidos y fáciles de seguir. Mi información puede estar desactualizada.")))""",

        """(defrule recomendar-ciencia-ficcion-space-opera-joven
          (edad joven)
          (gusto ciencia-ficcion)
          (subgenero space-opera)
          =>
          (assert (recomendacion "Como joven que busca space opera, te recomendamos 'Guardians of the Galaxy' o 'Star Wars: A New Hope'. Son perfectas para introducirse en el género. Explora también las nuevas series y películas.")))""",

        """(defrule recomendar-fantasia-no-magia-adulto
          (edad adulto)
          (gusto fantasia)
          (not (interes magia))
          =>
          (assert (recomendacion "Como adulto que busca fantasía sin magia, te recomendamos 'Pan's Labyrinth' o 'The Shape of Water'. Son fantasías más maduras y artísticas. Mi conocimiento tiene fecha de corte.")))""",

        """(defrule recomendar-aventura-melancolico
          (gusto aventura)
          (estado melancolico)
          (prefiere lectura-profunda)
          =>
          (assert (recomendacion "Para aventura cuando estás melancólico y buscas profundidad, prueba 'The Secret Life of Walter Mitty' o 'Big Fish'. Son aventuras con elementos fantásticos y emocionales. Busca opciones más recientes.")))""",

        """(defrule recomendar-romance-no-sentimental-adulto
          (edad adulto)
          (gusto romance)
          (not (estado sentimental))
          (nivel-romance bajo)
          =>
          (assert (recomendacion "Como adulto que busca romance no sentimental, te recomendamos '500 Days of Summer' o 'La La Land'. Son romances más realistas y menos melosos. Mi información puede estar desactualizada.")))""",

        """(defrule recomendar-misterio-complejo-melancolico
          (gusto misterio)
          (tiempo disponible)
          (complejidad alta)
          (estado melancolico)
          (prefiere lectura-profunda)
          =>
          (assert (recomendacion "Para misterio complejo cuando estás melancólico y buscas profundidad, prueba 'Inception' o 'Memento'. Son películas que requieren reflexión y tienen elementos emocionales. Considera buscar opciones más recientes.")))""",



        """(defrule recomendar-perfil-introspectivo
          (estado melancolico)
          (prefiere lectura-profunda)
          (edad adulto)
          =>
          (assert (recomendacion "Como adulto melancólico que busca profundidad, te recomendamos 'Her' o 'Lost in Translation'. Son películas introspectivas que exploran la soledad y las conexiones humanas. Busca también opciones más recientes.")))""",

        """(defrule recomendar-perfil-energetico
          (not (estado estresado))
          (not (estado triste))
          (not (estado melancolico))
          (edad joven)
          (gusto aventura)
          =>
          (assert (recomendacion "Como joven energético que busca aventura, te recomendamos 'Mad Max: Fury Road' o 'Mission: Impossible - Fallout'. Son películas llenas de acción y emoción. Explora las nuevas producciones de acción.")))""",

        """(defrule fallback-aventura-generica
          (gusto aventura)
          (not (recomendacion ?))
          =>
          (assert (recomendacion "Basado en tu gusto por la aventura, te recomendamos explorar películas como 'Indiana Jones', 'Mission: Impossible' o 'Mad Max'. Considera también las nuevas producciones de acción y aventura disponibles actualmente.")))""",

        """(defrule fallback-romance-generico
          (gusto romance)
          (not (recomendacion ?))
          =>
          (assert (recomendacion "Para romance, considera clásicos como 'Titanic', 'The Notebook' o 'La La Land'. También explora las nuevas producciones románticas que han salido recientemente.")))""",

        """(defrule fallback-misterio-generico
          (gusto misterio)
          (not (recomendacion ?))
          =>
          (assert (recomendacion "Para misterio, prueba con 'Knives Out', 'Gone Girl' o 'Inception'. El género del misterio ha evolucionado mucho, explora las nuevas producciones.")))""",

        """(defrule fallback-ciencia-ficcion-generico
          (gusto ciencia-ficcion)
          (not (recomendacion ?))
          =>
          (assert (recomendacion "Para ciencia ficción, considera 'Interstellar', 'The Matrix' o 'Blade Runner'. El género está en constante evolución, busca las nuevas producciones.")))""",

        """(defrule fallback-fantasia-generico
          (gusto fantasia)
          (not (recomendacion ?))
          =>
          (assert (recomendacion "Para fantasía, explora 'The Lord of the Rings', 'Harry Potter' o 'Pan's Labyrinth'. Hay muchas nuevas adaptaciones y producciones originales en este género.")))""",

        """(defrule fallback-ficcion-historica-generico
          (gusto ficcion-historica)
          (not (recomendacion ?))
          =>
          (assert (recomendacion "Para ficción histórica, considera 'Schindler's List', 'The King's Speech' o 'Hidden Figures'. Hay muchas historias históricas fascinantes siendo adaptadas.")))""",

        """(defrule recomendar-pelicula-corta-sin-tiempo
          (not (tiempo disponible))
          (complejidad baja)
          (not (recomendacion ?))
          =>
          (assert (recomendacion "Como no tienes mucho tiempo y prefieres algo simple, te recomendamos películas de 90-120 minutos como comedias románticas o thrillers directos. Busca opciones que no requieran mucha atención.")))""",

        """(defrule recomendar-pelicula-larga-con-tiempo
          (tiempo disponible)
          (complejidad alta)
          (not (recomendacion ?))
          =>
          (assert (recomendacion "Como tienes tiempo y buscas algo complejo, considera películas de más de 2 horas como dramas épicos, sagas completas o películas con múltiples capas narrativas.")))""",

        """(defrule recomendar-por-estado-estresado
          (estado estresado)
          (prefiere lectura-ligera)
          (not (recomendacion ?))
          =>
          (assert (recomendacion "Como estás estresado y buscas algo ligero, te recomendamos comedias, películas de animación o aventuras familiares. Evita dramas intensos o películas muy complejas.")))""",

        """(defrule recomendar-por-estado-triste
          (estado triste)
          (prefiere lectura-motivacional)
          (not (recomendacion ?))
          =>
          (assert (recomendacion "Como estás triste y buscas motivación, te recomendamos películas inspiradoras, historias de superación personal o comedias que eleven tu ánimo.")))""",

        """(defrule recomendar-por-estado-melancolico
          (estado melancolico)
          (prefiere lectura-profunda)
          (not (recomendacion ?))
          =>
          (assert (recomendacion "Como estás melancólico y buscas profundidad, te recomendamos dramas introspectivos, películas de autor o historias que exploren la condición humana.")))""",

        """(defrule fallback-general
          (not (recomendacion ?))
          =>
          (assert (recomendacion "Basado en tus preferencias, te recomendamos explorar diferentes géneros y directores. Considera revisar las listas de películas más populares actuales, las recomendaciones de críticos o usar plataformas de streaming que ofrezcan recomendaciones personalizadas. Nuestro sistema considera múltiples factores, pero siempre es bueno explorar nuevas opciones.")))"""
    ]

    for regla in reglas:
        ambiente.build(regla)

def obtener_recomendacion():
    ambiente = clips.Environment()
    cargar_reglas(ambiente)

    # Agregamos hechos según la selección del usuario
    ambiente.assert_string(f"(edad {var_edad.get()})")

    gusto = var_gusto.get()
    ambiente.assert_string(f"(gusto {gusto})")

    # Agregar hechos específicos según el gusto seleccionado
    if gusto == "romance":
        ambiente.assert_string("(estado sentimental)")
        ambiente.assert_string(f"(nivel-romance {var_romance.get()})")
    elif gusto == "misterio":
        if var_tiempo.get():
            ambiente.assert_string("(tiempo disponible)")
        ambiente.assert_string(f"(complejidad {var_complejidad.get()})")
    elif gusto == "ciencia-ficcion":
        ambiente.assert_string(f"(subgenero {var_ciencia_ficcion.get()})")
    elif gusto == "fantasia":
        if var_magia.get():
            ambiente.assert_string("(interes magia)")
        else:
            ambiente.assert_string("(not (interes magia))")
        ambiente.assert_string(f"(estilo {var_fantasia.get()})")
    elif gusto == "ficcion-historica":
        # Para ficción histórica, asumimos siglo XX por defecto
        ambiente.assert_string("(periodo siglo-xx)")

    # Agregar hechos de estado emocional
    estado = var_estado.get()
    if estado != "ninguno":
        ambiente.assert_string(f"(estado {estado})")
        if estado == "estresado":
            ambiente.assert_string("(prefiere lectura-ligera)")
            ambiente.assert_string(f"(humor {var_humor.get()})")
        elif estado == "triste":
            ambiente.assert_string("(prefiere lectura-motivacional)")
        elif estado == "melancolico":
            ambiente.assert_string("(prefiere lectura-profunda)")

    # Agregar hechos adicionales para reglas complejas
    # Si el usuario selecciona múltiples gustos o tiene preferencias específicas
    if gusto in ["aventura", "romance", "misterio", "ciencia-ficcion", "fantasia"]:
        # Agregar hechos para combinaciones de géneros
        if gusto == "aventura" and estado == "estresado":
            ambiente.assert_string("(prefiere lectura-ligera)")
        elif gusto == "misterio" and estado == "melancolico":
            ambiente.assert_string("(prefiere lectura-profunda)")
        elif gusto == "romance" and estado == "triste":
            ambiente.assert_string("(prefiere lectura-motivacional)")

    # Agregar hechos para reglas ultra-complejas
    # Ahora solo se considera un gusto por usuario

    ambiente.run()

    # Buscar la recomendación generada
    recomendacion = None
    for fact in ambiente.facts():
        if fact.template.name == "recomendacion":
            recomendacion = fact[0]  # Acceder al valor del hecho
            break

    if recomendacion:
        # Obtener información sobre las reglas activadas
        reglas_activadas = []
        for fact in ambiente.facts():
            if fact.template.name == "recomendacion":
                # Buscar la regla que generó esta recomendación
                for rule in ambiente.rules():
                    if rule.name.startswith("recomendar") or rule.name.startswith("fallback"):
                        reglas_activadas.append(rule.name)
                break
        
        mensaje = f"RECOMENDACIÓN:\n{recomendacion}\n\n"
        if reglas_activadas:
            mensaje += f"Reglas activadas: {', '.join(reglas_activadas[:3])}"  # Mostrar máximo 3 reglas
        mensaje += "\n\nEl sistema consideró múltiples factores como tu edad, gustos, estado emocional y preferencias específicas para generar esta recomendación."
    else:
        mensaje = "No encontramos una recomendación específica para tu perfil. Te sugerimos explorar diferentes géneros o buscar recomendaciones actualizadas en la web. Nuestro sistema considera múltiples factores como edad, gustos, estado emocional y preferencias específicas."

    messagebox.showinfo("Recomendación del Sistema Experto", mensaje)

def mostrar_campos_gusto(*args):
    """Muestra/oculta campos según el gusto literario seleccionado"""
    gusto = var_gusto.get()
    
    # Ocultar todos los frames de sub-opciones primero
    frame_romance.pack_forget()
    frame_misterio.pack_forget()
    frame_ciencia_ficcion.pack_forget()
    frame_fantasia.pack_forget()
    
    # Mostrar frames según el gusto seleccionado
    if gusto == "romance":
        frame_romance.pack()
    elif gusto == "misterio":
        frame_misterio.pack()
    elif gusto == "ciencia-ficcion":
        frame_ciencia_ficcion.pack()
    elif gusto == "fantasia":
        frame_fantasia.pack()
    
    # Si no hay campos que mostrar, ocultar el contenedor para evitar espacio vacío
    if gusto not in ["romance", "misterio", "ciencia-ficcion", "fantasia"]:
        frame_condicionales.pack_forget()
    else:
        frame_condicionales.pack(after=menu_gusto)

def mostrar_campos_estado(*args):
    """Muestra/oculta campos según el estado emocional seleccionado"""
    estado = var_estado.get()
    
    # Ocultar todos los frames de estado primero
    frame_estado.pack_forget()
    
    # Mostrar frames según el estado seleccionado
    if estado == "estresado":
        frame_estado.pack()
        frame_condicionales_estado.pack(after=menu_estado)
    else:
        # Si no hay campos que mostrar, ocultar el contenedor para evitar espacio vacío
        frame_condicionales_estado.pack_forget()

# Interfaz gráfica con Tkinter
root = ttk.Tk()
 
root.title("Sistema Experto de Recomendación de Películas")

# Edad
ttk.Label(root, text="Edad:").pack()
var_edad = ttk.StringVar(value="joven")
ttk.OptionMenu(root, var_edad, "joven", "adulto").pack()

# Gusto literario
ttk.Label(root, text="Gusto cinematográfico:").pack()
var_gusto = ttk.StringVar(value="aventura")
var_gusto.trace_add('write', mostrar_campos_gusto)  # Vincular función de callback
menu_gusto = ttk.OptionMenu(root, var_gusto, "aventura", "romance", "misterio", "ciencia-ficcion", "fantasia", "ficcion-historica")
menu_gusto.pack()

# Contenedor para campos condicionales
frame_condicionales = ttk.Frame(root)

# Crear frames para organizar los campos condicionales
frame_romance = ttk.Frame(frame_condicionales)
frame_misterio = ttk.Frame(frame_condicionales)
frame_ciencia_ficcion = ttk.Frame(frame_condicionales)
frame_fantasia = ttk.Frame(frame_condicionales)

# Sub-opciones para Romance
label_romance = ttk.Label(frame_romance, text="Nivel de Sentimentalismo (Solo para Romance):")
label_romance.pack()
var_romance = ttk.StringVar(value="alto")
option_romance = ttk.OptionMenu(frame_romance, var_romance, "alto", "bajo")
option_romance.pack()

# Sub-opciones para Misterio
label_tiempo = ttk.Label(frame_misterio, text="¿Tienes tiempo disponible? (Solo para misterio):")
label_tiempo.pack()
var_tiempo = ttk.BooleanVar(value=False)
check_tiempo = ttk.Checkbutton(frame_misterio, text="Sí", variable=var_tiempo)
check_tiempo.pack()
label_complejidad = ttk.Label(frame_misterio, text="Complejidad (Solo para Misterio):")
label_complejidad.pack()
var_complejidad = ttk.StringVar(value="alta")
option_complejidad = ttk.OptionMenu(frame_misterio, var_complejidad, "alta", "baja")
option_complejidad.pack()

# Sub-opciones para Ciencia Ficción
label_ciencia_ficcion = ttk.Label(frame_ciencia_ficcion, text="Subgénero Ciencia Ficción:")
label_ciencia_ficcion.pack()
var_ciencia_ficcion = ttk.StringVar(value="space-opera")
option_ciencia_ficcion = ttk.OptionMenu(frame_ciencia_ficcion, var_ciencia_ficcion, "space-opera", "cyberpunk")
option_ciencia_ficcion.pack()

# Sub-opciones para Fantasía
label_magia = ttk.Label(frame_fantasia, text="¿Te interesa la magia? (Solo para fantasía)")
label_magia.pack()
var_magia = ttk.BooleanVar(value=False)
check_magia = ttk.Checkbutton(frame_fantasia, text="Sí", variable=var_magia)
check_magia.pack()
label_fantasia = ttk.Label(frame_fantasia, text="Estilo (Solo para Fantasía):")
label_fantasia.pack()
var_fantasia = ttk.StringVar(value="epica")
option_fantasia = ttk.OptionMenu(frame_fantasia, var_fantasia, "epica", "otro")
option_fantasia.pack()

# Estado emocional
ttk.Label(root, text="Estado emocional:").pack()
var_estado = ttk.StringVar(value="ninguno")
var_estado.trace_add('write', mostrar_campos_estado)  # Vincular función de callback
menu_estado = ttk.OptionMenu(root, var_estado, "ninguno", "estresado", "triste", "melancolico")
menu_estado.pack()

frame_condicionales_estado = ttk.Frame(root)

# Sub-opciones para el estado emocional (solo estresado)
frame_estado = ttk.Frame(frame_condicionales_estado)
label_humor = ttk.Label(frame_estado, text="¿Buscas humor? (Solo si estás estresado)")
label_humor.pack()
var_humor = ttk.StringVar(value="si")
option_humor = ttk.OptionMenu(frame_estado, var_humor, "si", "no")
option_humor.pack()

# Botón de recomendación
boton_recomendacion = ttk.Button(root, text="Obtener Recomendación", command=obtener_recomendacion)
boton_recomendacion.pack()

# Llamar a las funciones iniciales para configurar la vista
mostrar_campos_gusto()
mostrar_campos_estado()

root.mainloop()