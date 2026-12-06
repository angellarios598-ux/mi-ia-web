from google import genai
import streamlit as st

st.set_page_config(page_title="Agencia IA Todo-en-Uno", layout="wide")

st.title("🚀 Agencia IA: Web, Logotipos, Anuncios y Marketing")
st.write(
    "Genera la identidad visual, página web y campañas listas para copiar y"
    " pegar."
)

with st.sidebar:
    st.header("🔑 Configuración")
    api_key = st.text_input("Ingresa tu API Key de Google Gemini:", type="password")
    st.markdown(
        "[Obtén tu clave gratis en Google AI"
        " Studio](https://google.com)"
    )

col1, col2 = st.columns(2)
with col1:
    negocio = st.text_input(
        "Nombre de tu negocio o marca:", placeholder="Ej. Café del Sur"
    )
    producto = st.text_area(
        "¿Qué vendes o qué servicio ofreces?",
        placeholder="Ej. Café orgánico de altura tostado artesanalmente...",
    )
with col2:
    publico = st.text_input(
        "¿A quién va dirigido? (Público objetivo):",
        placeholder="Ej. Amantes del café, oficinas, jóvenes profesionales",
    )
    tono = st.selectbox(
        "Estilo y tono de marca:",
        [
            "Moderno y minimalista",
            "Profesional y confiable",
            "Cercano y amigable",
            "Urgente (enfocado en ofertas)",
            "Elegante y exclusivo",
        ],
    )

if st.button("✨ Generar Todo el Material", type="primary"):
    if not api_key:
        st.error("⚠️ Ingresa tu API Key en el menú de la izquierda (flecha > arriba).")
    elif not negocio or not producto:
        st.warning("⚠️ Escribe al menos el nombre y el producto.")
    else:
        try:
            client = genai.Client(api_key=api_key)

            with st.spinner(
                "Diseñando logotipo, creando web y redactando anuncios..."
            ):
                # 1. Página Web
                prompt_web = f"""
                Actúa como desarrollador web y diseñador UI/UX experto. Crea el código de una Landing Page moderna y responsiva en un solo archivo HTML (con CSS interno).
                Negocio: {negocio} | Producto: {producto} | Público: {publico} | Estilo: {tono}.
                Incluye: Barra de navegación, sección Hero con botón de acción, beneficios, testimonios y pie de página.
                Devuelve ÚNICAMENTE el código HTML listo para copiar y pegar, sin explicaciones ni markdown.
                """
                res_web = client.models.generate_content(
                    model="gemini-2.5-flash", contents=prompt_web
                )

                # 2. Logotipo SVG
                prompt_logo = f"""
                Actúa como diseñador gráfico experto en branding. Crea un logotipo vectorial minimalista y profesional en formato código SVG para la marca '{negocio}' ({producto}). Estilo: {tono}.
                Devuelve ÚNICAMENTE el código SVG válido empezando por <svg y terminando en </svg>, con viewBox="0 0 400 200", colores atractivos y tipografía limpia. Sin explicaciones ni bloques markdown.
                """
                res_logo = client.models.generate_content(
                    model="gemini-2.5-flash", contents=prompt_logo
                )

                # 3. Anuncios
                prompt_ads = f"""
                Actúa como experto en tráfico pago y copywriting. Crea 3 anuncios listos para copiar y pegar:
                1. Anuncio para Facebook/Instagram Ads (emojis, gancho, cuerpo persuasivo y llamada a la acción).
                2. Anuncio para Google Ads (3 títulos cortos y 2 descripciones).
                3. Guion corto de 15 segundos para TikTok o Reels.
                Negocio: {negocio} | Producto: {producto} | Público: {publico} | Tono: {tono}.
                """
                res_ads = client.models.generate_content(
                    model="gemini-2.5-flash", contents=prompt_ads
                )

                # 4. Marketing
                prompt_mkt = f"""
                Actúa como director de marketing. Crea para '{negocio}' ({producto}):
                1. Un eslogan principal pegadizo.
                2. Un correo electrónico de ventas listo para enviar.
                3. 3 ideas rápidas de promociones para aumentar ventas esta semana.
                Público: {publico} | Tono: {tono}.
                """
                res_mkt = client.models.generate_content(
                    model="gemini-2.5-flash", contents=prompt_mkt
                )

            st.success("¡Todo listo! Usa el ícono de copiar en la esquina de cada cuadro.")

            tab1, tab2, tab3, tab4 = st.tabs([
                "🎨 Logotipo",
                "🌐 Página Web",
                "📢 Anuncios",
                "📈 Marketing",
            ])

            with tab1:
                st.subheader("Vista previa y código de tu Logotipo")
                svg_limpio = (
                    res_logo.text.replace("```svg", "")
                    .replace("```xml", "")
                    .replace("```", "")
                    .strip()
                )
                st.markdown(svg_limpio, unsafe_allow_html=True)
                st.info(
                    "Copia este código, pégalo en un bloc de notas y guárdalo"
                    " como 'logo.svg' para abrirlo en alta calidad."
                )
                st.code(svg_limpio, language="xml")

            with tab2:
                st.subheader("Código HTML de tu Página Web")
                st.info(
                    "Copia este código, pégalo en un bloc de notas y guárdalo"
                    " como 'index.html'."
                )
                codigo_limpio = (
                    res_web.text.replace("```html", "").replace("```", "").strip()
                )
                st.code(codigo_limpio, language="html")

            with tab3:
                st.subheader("Anuncios Listos para Publicar")
                st.code(res_ads.text, language="markdown")

            with tab4:
                st.subheader("Estrategia y Correo de Ventas")
                st.code(res_mkt.text, language="markdown")

        except Exception as e:
            st.error(f"Error al conectar con la IA: {e}")
          
