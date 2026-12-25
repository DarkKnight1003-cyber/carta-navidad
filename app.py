# ---------- Importar librerías ----------
import random
import streamlit as st

# ---------- Datos a personalizar ----------
NOMBRE = "mi amor"
CARTA = """Esta Navidad quería darte algo que disfrutaras<br>y algo que te acompañara siempre.<br><br>
Gracias por estar, por hacerme reír<br>y por quererme así, bonito.<br>Te amo mucho.<br><br>
Con todo mi corazón, Vale."""

# ---------- Estilo de la página ----------
st.set_page_config(page_title="Tu regalo de Navidad", page_icon="🎄")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Lora&display=swap');
.stApp {background: radial-gradient(circle at top, #15406b, #07162c 70%);}
header {visibility: hidden;}
.block-container {min-height: 100vh; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;}
.stElementContainer, .stButton {width: 100% !important; display: flex; justify-content: center;}
.titulo {font-family: 'Great Vibes', cursive; font-size: 64px; color: #F6D77A; text-align: center; text-shadow: 0 0 18px #f6d77a66;}
.texto {font-family: 'Lora', serif; font-size: 20px; line-height: 1.8; color: #F4F7FF; text-align: center;}
.stButton button {background: #B3202A; color: white; border: 2px solid #F6D77A; border-radius: 30px; padding: 10px 34px;}
.estrella {position: fixed; top: -30px; color: #F6D77A; animation: caer linear infinite; pointer-events: none;}
@keyframes caer {to {transform: translateY(110vh) rotate(360deg);}}
.punta {font-size: 40px; color: #F6D77A; line-height: 1;}
.rama {margin: -12px auto 0; background: #1F7A4A; clip-path: polygon(50% 0, 100% 100%, 0 100%); height: 55px;}
.tronco {margin: 0 auto; width: 24px; height: 28px; background: #7A4A2A;}
.regalo {font-family: 'Lora', serif; font-size: 34px; line-height: 2.2; color: #F6D77A; text-align: center;}
</style>
""", unsafe_allow_html=True)

# ---------- Funciones de decoración ----------
def estrellas(cantidad=30):
    html = ""
    for _ in range(cantidad):
        html += (f'<span class="estrella" style="left:{random.randint(0, 98)}vw;'
                 f'font-size:{random.randint(10, 24)}px;'
                 f'animation-duration:{random.randint(6, 14)}s;'
                 f'animation-delay:-{random.randint(0, 14)}s;">★</span>')
    st.markdown(html, unsafe_allow_html=True)

def arbol():
    ramas = "".join(f'<div class="rama" style="width:{ancho}px;"></div>' for ancho in (90, 130, 170))
    st.markdown(f'<div><div class="punta">★</div>{ramas}<div class="tronco"></div></div>', unsafe_allow_html=True)

def escribir(clase, contenido):
    st.markdown(f'<div class="{clase}">{contenido}</div>', unsafe_allow_html=True)

# ---------- Control de pasos ----------
if "paso" not in st.session_state:
    st.session_state.paso = 0

def avanzar():
    st.session_state.paso += 1

estrellas()

# ---------- Portada ----------
if st.session_state.paso == 0:
    arbol()
    escribir("titulo", "Tienes una carta")
    st.button("Abrir carta 💌", on_click=avanzar)

# ---------- Carta ----------
elif st.session_state.paso == 1:
    escribir("titulo", f"Para {NOMBRE}")
    escribir("texto", CARTA)
    st.button("Ver mis regalos 🎁", on_click=avanzar)

# ---------- Regalos ----------
else:
    arbol()
    escribir("titulo", "¡Feliz Navidad!")
    escribir("regalo", "🎮 Un mes de PS Plus<br>⛓️ Una esclava, para que me lleves contigo")