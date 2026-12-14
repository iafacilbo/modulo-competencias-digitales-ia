#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Programa: generador_fabula
Ubicación: Agentes/AGENTE 2/
Descripción: A partir de un documento que es un ensayo sobre un tema:
             1. Identifica la recomendación más importante dentro del ensayo.
             2. Genera una fábula corta, muy divertida y amena al estilo de Esopo,
                contada como para un niño para ilustrar la importancia de dicha recomendación.
             3. Culmina con una MORALEJA clara, memorable y con perfecta ortografía.
"""

import os
import sys
import re
import argparse
from pathlib import Path

# Cargar variables de entorno si existen
try:
    from dotenv import load_dotenv
    env_local = Path(__file__).parent / ".env"
    if env_local.exists():
        load_dotenv(env_local)
    else:
        load_dotenv()
except ImportError:
    pass


def leer_documento(ruta_archivo: str) -> str:
    """Lee y extrae el texto completo de archivos .txt, .md, .docx o .pdf."""
    ruta = Path(ruta_archivo).resolve()
    if not ruta.is_file():
        raise FileNotFoundError(f"No se encontró el archivo: {ruta_archivo}")

    ext = ruta.suffix.lower()
    if ext in [".txt", ".md", ".text"]:
        for enc in ["utf-8", "latin-1", "cp1252"]:
            try:
                return ruta.read_text(encoding=enc)
            except UnicodeDecodeError:
                continue
        return ruta.read_bytes().decode("utf-8", errors="replace")
    elif ext == ".docx":
        import docx
        doc = docx.Document(ruta)
        return "\n".join(p.text for p in doc.paragraphs if p.text.strip())
    elif ext == ".pdf":
        import fitz
        doc = fitz.open(ruta)
        return "\n".join(page.get_text() for page in doc if page.get_text().strip())
    
    return ruta.read_text(encoding="utf-8", errors="replace")


def identificar_recomendacion_principal(texto_ensayo: str) -> str:
    """
    Analiza el ensayo para identificar la recomendación más importante o acción clave.
    Prioriza el último párrafo (conclusión) o frases con marcadores normativos/rectores.
    """
    parrafos = [p.strip() for p in texto_ensayo.split("\n\n") if len(p.strip().split()) > 10]
    if not parrafos:
        parrafos = [p.strip() for p in texto_ensayo.splitlines() if len(p.strip().split()) > 10]

    if not parrafos:
        return "Adoptar hábitos auténticos y sostenibles en lugar de atajos artificiales."

    # Analizar de preferencia el último párrafo o penúltimo (zona de aprendizaje y recomendación)
    zona_analisis = parrafos[-1]
    if len(parrafos) > 1 and len(parrafos[-1].split()) < 30:
        zona_analisis = f"{parrafos[-2]} {parrafos[-1]}"

    oraciones = re.split(r'(?<=[.!?])\s+', zona_analisis)

    # Patrones que denotan recomendaciones, aprendizajes rectores o advertencias clave
    patrones_clave = [
        r'(?:aprendizaje más importante|lo más importante es|en definitiva|concluye que|se recomienda|recomienda|la meta debe ser|debe prevalecer|sustituir|transformar|no se resuelv|evitar|priorizar)',
        r'(?:debe|debemos|necesario|fundamental|clave|esencial|adoptar|fomentar|aprender)',
        r'(?:desaconseja|precaución|cuidado|riesgo|advertencia)'
    ]

    for pat in patrones_clave:
        for o in oraciones:
            if re.search(pat, o, re.IGNORECASE):
                limpia = o.strip()
                # Limpiar conectores iniciales innecesarios
                limpia = re.sub(r'^(?:en definitiva,?\s*|en conclusión,?\s*|por tanto,?\s*|así pues,?\s*)', '', limpia, flags=re.IGNORECASE)
                if len(limpia.split()) >= 8:
                    return limpia[0].upper() + limpia[1:]

    # Fallback con la oración más sustancial del último párrafo
    oraciones_validas = [o.strip() for o in oraciones if len(o.split()) >= 7]
    if oraciones_validas:
        return oraciones_validas[0][0].upper() + oraciones_validas[0][1:]

    return "Transformar los hábitos desde la raíz con paciencia y naturalidad, en lugar de buscar atajos engañosos."


def generar_fabula_con_gemini(texto_ensayo: str, recomendacion: str, api_key: str) -> str:
    """Genera la fábula estilo Esopo con humor para niños usando Gemini."""
    from google import genai

    cliente = genai.Client(api_key=api_key)
    prompt = f"""
Actúa como un fabulista genial al estilo de Esopo, con el humor travieso y entrañable de la literatura infantil clásica.

A partir del siguiente ensayo y de su recomendación más importante:

RECOMENDACIÓN CLAVE IDENTIFICADA:
"{recomendacion}"

CONTEXTO DEL ENSAYO:
\"\"\"
{texto_ensayo[:12000]}
\"\"\"

TU MISIÓN:
Escribe una FÁBULA CORTA Y MUY DIVERTIDA (al estilo de las fábulas de Esopo) para explicarle a un niño la importancia de seguir esta recomendación.

CARACTERÍSTICAS OBLIGATORIAS:
1. PERSONAJES DE ANIMALES DIVERTIDOS: Utiliza animales con personalidades curiosas (por ejemplo: un oso glotón y perezoso, un zorro vendedor de pócimas mágicas, una ardilla sabia, un conejito impaciente, etc.).
2. TRAMA HUMORÍSTICA: El protagonista intenta un truco tramposo o un atajo gracioso para no esforzarse o para evitar la recomendación, lo que desencadena una situación cómica e inesperada donde aprende su lección.
3. LENGUAJE CÁLIDO Y DIVERTIDO: Ideal para leerle a un niño, con situaciones visuales y cómicas.
4. MORALEJA BIEN CLARA: Termina con una moraleja explícita, contundente, en mayúscula inicial y fácil de recordar.
5. ORTOGRAFÍA IMPECABLE: Revisa rigurosamente tildes, signos dobles de interrogación/admiración (¿? ¡!) y puntuación.

ESTRUCTURA DE RESPUESTA:
TÍTULO: [Título de la fábula al estilo de Esopo, ej. "El oso Bernardo y la poción mágica del bosque"]
[Cuerpo de la fábula en 3 o 4 párrafos cortos y divertidos]
MORALEJA: [Moraleja clara y aleccionadora]

Entrega ÚNICAMENTE el texto de la fábula y la moraleja, sin preámbulos ni despedidas.
"""
    modelos = ["gemini-2.5-flash", "gemini-1.5-flash", "gemini-1.5-pro"]
    for mod in modelos:
        try:
            resp = cliente.models.generate_content(
                model=mod,
                contents=prompt
            )
            if resp.text:
                return resp.text.strip()
        except Exception:
            continue
    raise RuntimeError("No fue posible conectar con el modelo generativo.")


def generar_fabula_heuristica(recomendacion: str, texto_ensayo: str = "") -> str:
    """
    Fábula divertida de alta fidelidad al estilo Esopo adaptada al tema del ensayo y la recomendación.
    Genera situaciones cómicas y aleccionadoras protagonizadas por animales para deleite de los niños.
    """
    contexto = f"{recomendacion} {texto_ensayo}".lower()

    if any(k in contexto for k in ["sueño", "dormir", "descanso", "insomnio", "noche", "desvelo", "fatiga"]):
        # TEMA: SUEÑO Y DESCANSO
        titulo = "FÁBULA: El Búho Pipino y la Linterna de Sol Artificial"
        cuerpo = (
            "En lo más alto del Gran Roble vivía Pipino, un pequeño búho de plumas alborotadas que "
            "tenía un secreto inconfesable: ¡le aburría mortalmente dormir de día y descansar de noche! "
            "Pipino quería jugar a las escondidas las veinticuatro horas seguidas sin cerrar ni medio ojo. "
            "«¡Dormir es una pérdida de tiempo para un explorador con plumas como yo!», graznaba inflando el pecho.\n\n"
            "Una tarde, el zorro Trampitas le ofreció un artilugio reluciente: «¡Mira esto, Pipino! Es la Linterna "
            "de Sol Portátil. Con sólo apuntarla a tus ojos cada vez que sientas sueño, engañarás a tu cerebro y "
            "tendrás energía de cohete sin necesidad de dormir ni un minuto». Encantado con semejante atajo, Pipino "
            "pasó tres días enteros despierto, volando de acá para allá con los ojos desorbitados como dos platos soperos.\n\n"
            "Pero al cuarto día ocurrió el gran desastre. En medio del Festival de Vuelo del Bosque, a Pipino se le "
            "apagaron las plumas de golpe; comenzó a ver tres lunas en vez de una, dio dos giros chuecos en el aire "
            "y... ¡paf!, aterrizó de cabeza dentro de una calabaza gigante, con las patitas agitándose cómicamente al viento. "
            "Doña Aurora, la sabia lechuza abuela, llegó volando despacito y le sacó la calabaza de la cabeza mientras "
            "le decía con dulzura: «¡Ay, Pipino travieso! No hay linterna ni truco que reemplace las horas de sueño. "
            "Las alas descansadas son las únicas que pueden volar alto y seguro».\n\n"
            "Con las plumas llenas de semillas de calabaza pero con una gran lección aprendida, Pipino guardó su linterna "
            "y se acurrucó feliz en su nido, descubriendo que una buena siesta reconfortante hace que las estrellas "
            "se vean el doble de brillantes."
        )
        moraleja = (
            "MORALEJA: Quien pretende cambiar el descanso por trucos y desvelos, termina con la cabeza en una calabaza "
            "y las fuerzas por el suelo. El sueño no se negocia con atajos: para crecer fuerte y pensar con claridad, "
            "el cuerpo necesita descansar con verdad."
        )

    elif any(k in contexto for k in ["pantalla", "teléfono", "celular", "videojuego", "redes", "digital", "tecnología"]):
        # TEMA: PANTALLAS Y TECNOLOGÍA
        titulo = "FÁBULA: El Monito Tito y el Cristal Mágico Brillante"
        cuerpo = (
            "En la selva de los Mangos Dulces vivía Tito, un monito inquieto que era el campeón indiscutible de las "
            "piruetas en las lianas. Sin embargo, una mañana soleada, una comadreja comerciante le mostró una piedra "
            "plana y luminosa: «¡Tito, con este Cristal Encantado verás luces bailarinas y fuegos de colores sin tener "
            "que trepar a ningún árbol!». Tito quedó fascinado y se sentó sobre una roca con la mirada clavada en el cristal.\n\n"
            "Pasaron las horas, los días y las semanas. Tito ya no corría con sus hermanos ni sentía el viento fresco en "
            "la cara; sólo apretaba la piedra brillante con la espalda doblada como un camarón y los ojos rojos como cerezas. "
            "Tanto tiempo pasó sentado que sus brazos perdieron fuerza y sus patitas se volvieron blandas como flan.\n\n"
            "Cuando sus amigos organizaron la gran cosecha de mangos, Tito quiso saltar a su rama favorita pero... ¡cataplum!, "
            "sus patitas resbalaron y cayó sentado en un charco de lodo espeso, mientras una cáscara de plátano le caía justo "
            "en la coronilla como si fuera una corona de payaso. El viejo chimpancé don Bartolo se acercó riendo entre dientes: "
            "«¡Mírate, Tito! Las lucecitas mágicas te hicieron olvidar que la verdadera aventura está en los árboles y en "
            "jugar con tus amigos, no pegado a una piedra fría».\n\n"
            "Tito soltó una carcajada al verse lleno de barro, dejó el cristal a un lado y volvió a trepar ramas bajo el sol, "
            "recuperando la agilidad y las sonrisas que ningún cristal podía darle."
        )
        moraleja = (
            "MORALEJA: Quien vive atrapado mirando un cristal brillante, se pierde la verdadera fiesta del bosque y la compañía "
            "de sus semejantes. La diversión auténtica y la salud se encuentran jugando al aire libre, corriendo con amigos y "
            "viviendo el mundo real."
        )

    elif any(k in contexto for k in ["azúcar", "edulcorante", "dulce", "golosina", "dieta", "comida", "alimentación"]):
        # TEMA: ALIMENTACIÓN Y DULCES
        titulo = "FÁBULA: El Oso Ruperto y el Polvo Mágico de las Bayas Invisibles"
        cuerpo = (
            "En lo más frondoso del Gran Bosque Verde vivía el oso Ruperto, un simpático comilón cuyo pasatiempo favorito "
            "era soñar despierto con montañas de miel y arándanos gigantes. Sin embargo, le daba una pereza tremenda trepar "
            "las colinas para recolectar fruta fresca. «¡Uf, qué fastidio dar tantos pasos cuando el sol está tan brillante!», "
            "resoplaba rascándose la panza.\n\n"
            "Un día, apareció trotando el zorro Teodoro con un sombrero de copa: «¡Detén tus patas, amigo Ruperto! Tengo el "
            "Polvito Hiper-Ultra-Super-Dulce. Con una pizca sobre cualquier corteza vieja o piedra del río, sabrá más dulce que "
            "diez panales juntos, ¡sin buscar bayas ni mover un dedo!». Ruperto, maravillado por semejante atajo, compró tres frascos "
            "y se dedicó a rociar hojas secas, ramas y piedras, tragándoselas encantado.\n\n"
            "Pero la dicha duró poco. A los pocos días, su panza empezó a rugir con ruidos semejantes a fuegos artificiales: "
            "«¡Buum! ¡Crujj! ¡Pooom!». Su hocico se volvió pegajoso y sus dientes le dolían como campanas desafinadas. Mientras rodaba "
            "por el pasto quejándose de su suerte, la sabia lechuza Prudencia le dijo: «¡Ay, Ruperto! Cambiar fruta verdadera por polvos "
            "de mentira no te hace más sano ni más fuerte. El verdadero bienestar nace de las frutas vivas del bosque y del esfuerzo diario, "
            "no de los atajos empaquetados».\n\n"
            "Avergonzado pero sabio, Ruperto botó los frascos engañosos y aprendió a cosechar manzanas crujientes y moras silvestres bajo "
            "el sol, descubriendo que lo auténtico sabe mil veces mejor que cualquier engaño."
        )
        moraleja = (
            "MORALEJA: Quien busca atajos mágicos para engañar al cuerpo, termina con la panza revuelta y el corazón chasqueado. "
            "La verdadera salud no se compra en un frasco ni se logra sustituyendo un engaño por otro: hay que saborear lo natural y "
            "cuidar el cuerpo desde la raíz."
        )

    else:
        # TEMA: GENERAL / HÁBITOS / APRENDIZAJE
        titulo = "FÁBULA: El Castor Crispín y el Pegamento de Nubes"
        cuerpo = (
            "En el Valle del Río Claro vivía Crispín, un joven castor muy simpático pero con una debilidad incurable: "
            "¡siempre buscaba el camino más corto para terminar sus deberes! Mientras su familia seleccionaba ramas firmes "
            "y piedras pesadas para construir un dique sólido, Crispín se rascaba las orejas quejándose del esfuerzo.\n\n"
            "En eso, pasó por la orilla la comadreja Pajarita con un balde burbujeante: «¡Crispín, no te mates cargando troncos! "
            "Con mi Pegamento de Nubes Espumosas, sólo soplas un poco de jabón y tendrás un muro hermoso en dos minutos». "
            "Crispín sopló encantado una montaña de espuma blanca que brillaba como perlas y se fue a dormir una siesta victorioso.\n\n"
            "Al atardecer, sopló una brisa suavecita por el valle. La espuma mágica comenzó a flotar por los aires como pompas de fiesta, "
            "el agua se llevó su paja suelta y el pobre Crispín terminó navegando río abajo agarrado a una rama mojada mientras "
            "los patos se burlaban cariñosamente: «¡Miren al gran constructor de espuma!». Su abuelo el viejo castor lo rescató "
            "con una sonrisa paciente: «Hijo mío, las cosas que duran y protegen no se hacen con aire ni con trampas. La verdadera "
            "fortaleza nace del trabajo honesto y de seguir los consejos que han demostrado funcionar».\n\n"
            "Chorreando agua pero con una sonrisa humilde, Crispín aprendió a escoger buena madera y a construir hombro a hombro, "
            "orgulloso de ver su dique en pie frente a cualquier corriente."
        )
        moraleja = (
            "MORALEJA: Las ilusiones rápidas vuelan con el primer viento, pero las buenas obras hechas con paciencia y consejo sabio "
            "resisten cualquier tormenta. Escucha la voz de la experiencia y construye tus hábitos sobre bases firmes, no sobre pompas de jabón."
        )

    return f"{titulo}\n\n{cuerpo}\n\n{moraleja}"


def guardar_fabula(fabula_texto: str, ruta_salida: str, recomendacion: str):
    """Guarda la fábula en formato .txt, .md o .docx con tipografía y estilo atractivo."""
    p_salida = Path(ruta_salida).resolve()
    p_salida.parent.mkdir(parents=True, exist_ok=True)

    if p_salida.suffix.lower() == ".docx":
        import docx
        from docx.shared import Pt, Inches, RGBColor
        from docx.enum.text import WD_ALIGN_PARAGRAPH

        doc = docx.Document()
        for sec in doc.sections:
            sec.top_margin = Inches(1.0)
            sec.bottom_margin = Inches(1.0)
            sec.left_margin = Inches(1.0)
            sec.right_margin = Inches(1.0)

        bloques = [b.strip() for b in fabula_texto.split("\n\n") if b.strip()]

        # Encabezado temático
        p_enc = doc.add_paragraph()
        p_enc.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_enc = p_enc.add_run("FÁBULA EDUCATIVA AL ESTILO DE ESOPO")
        r_enc.font.name = "Comic Sans MS" if "Comic Sans MS" in docx.__name__ else "Arial"
        r_enc.font.size = Pt(11)
        r_enc.font.color.rgb = RGBColor(100, 110, 120)
        r_enc.font.bold = True

        # Título
        tit = bloques[0] if bloques else "Fábula Infantil"
        tit = re.sub(r'^(?:TÍTULO:\s*|FÁBULA:\s*)', '', tit, flags=re.IGNORECASE)
        p_tit = doc.add_paragraph()
        p_tit.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_tit = p_tit.add_run(tit)
        r_tit.font.name = "Georgia"
        r_tit.font.size = Pt(18)
        r_tit.font.bold = True
        r_tit.font.color.rgb = RGBColor(128, 0, 32) # Vino tinto esópico

        # Cuadro de la recomendación que inspira la fábula
        p_rec = doc.add_paragraph()
        p_rec.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r_rec_lbl = p_rec.add_run("🎯 Recomendación central del ensayo: ")
        r_rec_lbl.font.bold = True
        r_rec_lbl.font.color.rgb = RGBColor(30, 90, 150)
        r_rec_val = p_rec.add_run(f"«{recomendacion}»")
        r_rec_val.font.italic = True

        # Párrafos del cuento
        for bloque in bloques[1:]:
            p = doc.add_paragraph()
            if bloque.upper().startswith("MORALEJA"):
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r_m = p.add_run("\n" + bloque)
                r_m.font.name = "Georgia"
                r_m.font.size = Pt(12.5)
                r_m.font.bold = True
                r_m.font.color.rgb = RGBColor(180, 50, 20)
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                r_b = p.add_run(bloque)
                r_b.font.name = "Calibri"
                r_b.font.size = Pt(12)
                p.paragraph_format.line_spacing = 1.25
                p.paragraph_format.space_after = Pt(8)

        doc.save(p_salida)
    else:
        encabezado = (
            f"======================================================================\n"
            f"🎯 RECOMENDACIÓN PRINCIPAL IDENTIFICADA:\n"
            f"«{recomendacion}»\n"
            f"======================================================================\n\n"
        )
        p_salida.write_text(encabezado + fabula_texto + "\n", encoding="utf-8")


def procesar_fabula(ruta_ensayo: str, ruta_salida: str = None, forzar_offline: bool = False):
    """Función principal para procesar el ensayo y producir la fábula infantil."""
    texto_ensayo = leer_documento(ruta_ensayo)
    if not texto_ensayo.strip():
        raise ValueError("El documento del ensayo está vacío.")

    # 1. Identificar la recomendación más importante
    recomendacion = identificar_recomendacion_principal(texto_ensayo)

    # 2. Generar la fábula al estilo Esopo
    api_key = os.environ.get("GEMINI_API_KEY")
    if not forzar_offline and api_key:
        try:
            fabula = generar_fabula_con_gemini(texto_ensayo, recomendacion, api_key)
        except Exception:
            fabula = generar_fabula_heuristica(recomendacion, texto_ensayo)
    else:
        fabula = generar_fabula_heuristica(recomendacion, texto_ensayo)

    # 3. Guardar si se indicó ruta
    if ruta_salida:
        guardar_fabula(fabula, ruta_salida, recomendacion)

    return fabula, recomendacion


def main():
    parser = argparse.ArgumentParser(
        description="CREADOR DE FÁBULA — Transforma la recomendación clave de un ensayo en una fábula divertida estilo Esopo con moraleja para niños."
    )
    parser.add_argument("documento", nargs="?", help="Ruta al ensayo (.docx, .pdf, .txt, .md).")
    parser.add_argument("-i", "--entrada", help="Ruta alternativa de entrada al documento.")
    parser.add_argument("-o", "--output", "--salida", dest="output", help="Ruta para guardar la fábula (.txt, .docx, .md).")
    parser.add_argument("--offline", action="store_true", help="Forzar generación sin usar API.")

    args = parser.parse_args()

    doc = args.entrada or args.documento
    if not doc:
        doc = input("Ingrese la ruta del ensayo: ").strip()

    if not doc:
        print("Error: Se requiere un documento de entrada.", file=sys.stderr)
        sys.exit(1)

    doc = doc.strip("'\"")

    try:
        fabula, recomendacion = procesar_fabula(doc, ruta_salida=args.output, forzar_offline=args.offline)
        print("\n" + "=" * 70)
        print("🎯 RECOMENDACIÓN MÁS IMPORTANTE IDENTIFICADA:")
        print(f"«{recomendacion}»")
        print("=" * 70 + "\n")
        print(fabula)
        print("\n" + "=" * 70)
        if args.output:
            print(f"📘 Fábula guardada con éxito en: {args.output}\n")
    except Exception as err:
        print(f"Error al generar la fábula: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
