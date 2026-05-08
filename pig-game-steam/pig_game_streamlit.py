import random
import streamlit as st

PUNTUACIO_OBJECTIU = 100


def tirar_dau():
    """Simula la tirada d'un dau de 6 cares."""
    return random.randint(1, 6)


def dibuixa_dau(valor):
    """Retorna una cara visual del dau."""
    cares = {
        1: "⚀",
        2: "⚁",
        3: "⚂",
        4: "⚃",
        5: "⚄",
        6: "⚅"
    }
    return cares[valor]


def decidir_guanyador(punts_jugador, punts_ordinador):
    jugador_arriba = punts_jugador >= PUNTUACIO_OBJECTIU
    ordinador_arriba = punts_ordinador >= PUNTUACIO_OBJECTIU

    if not (jugador_arriba or ordinador_arriba):
        return "ningú"

    if jugador_arriba and ordinador_arriba:
        if punts_jugador > punts_ordinador:
            return "jugador"
        elif punts_ordinador > punts_jugador:
            return "ordinador"
        else:
            return "empat"
    elif jugador_arriba:
        return "jugador"
    else:
        return "ordinador"


def inicialitzar_estat():
    if "punts_jugador" not in st.session_state:
        st.session_state.punts_jugador = 0
    if "punts_ordinador" not in st.session_state:
        st.session_state.punts_ordinador = 0
    if "puntuacio_ronda_jugador" not in st.session_state:
        st.session_state.puntuacio_ronda_jugador = 0
    if "numero_ronda" not in st.session_state:
        st.session_state.numero_ronda = 1
    if "missatge" not in st.session_state:
        st.session_state.missatge = "Comença el joc! Tira el dau o acumula punts."
    if "ultima_tirada" not in st.session_state:
        st.session_state.ultima_tirada = None
    if "joc_acabat" not in st.session_state:
        st.session_state.joc_acabat = False
    if "guanyador" not in st.session_state:
        st.session_state.guanyador = "ningú"
    if "registre_ordinador" not in st.session_state:
        st.session_state.registre_ordinador = []


def reiniciar_joc():
    st.session_state.punts_jugador = 0
    st.session_state.punts_ordinador = 0
    st.session_state.puntuacio_ronda_jugador = 0
    st.session_state.numero_ronda = 1
    st.session_state.missatge = "Joc reiniciat. Torna a començar!"
    st.session_state.ultima_tirada = None
    st.session_state.joc_acabat = False
    st.session_state.guanyador = "ningú"
    st.session_state.registre_ordinador = []


def torn_ordinador():
    puntuacio_ronda = 0
    registre = ["🤖 Torn de l'ordinador"]

    while True:
        tirada = tirar_dau()
        registre.append(f"L'ordinador treu un {tirada} {dibuixa_dau(tirada)}.")

        if tirada == 1:
            registre.append("💥 L'ordinador ha tret un 1: perd tots els punts de la ronda.")
            break

        puntuacio_ronda += tirada
        registre.append(f"Puntuació de ronda de l'ordinador: {puntuacio_ronda}")

        if puntuacio_ronda > 15:
            st.session_state.punts_ordinador += puntuacio_ronda
            registre.append(f"✅ L'ordinador acumula {puntuacio_ronda} punts.")
            registre.append(f"Puntuació total actual de l'ordinador: {st.session_state.punts_ordinador}")
            break
        else:
            registre.append("L'ordinador continua tirant...")

    return registre


def comprovar_final():
    guanyador = decidir_guanyador(
        st.session_state.punts_jugador,
        st.session_state.punts_ordinador
    )
    st.session_state.guanyador = guanyador

    if guanyador != "ningú":
        st.session_state.joc_acabat = True


def accio_tirar():
    tirada = tirar_dau()
    st.session_state.ultima_tirada = tirada

    if tirada == 1:
        st.session_state.puntuacio_ronda_jugador = 0
        st.session_state.missatge = "💥 Has tret un 1: perds tots els punts de la ronda."

        st.session_state.registre_ordinador = torn_ordinador()
        st.session_state.numero_ronda += 1
        comprovar_final()
    else:
        st.session_state.puntuacio_ronda_jugador += tirada
        st.session_state.missatge = (
            f"Has tret un {tirada}. "
            f"Ara tens {st.session_state.puntuacio_ronda_jugador} punts de ronda."
        )


def accio_acumular():
    if st.session_state.puntuacio_ronda_jugador == 0:
        st.session_state.missatge = "Encara no tens punts de ronda per acumular. Primer has de tirar el dau."
        return

    punts_acumulats = st.session_state.puntuacio_ronda_jugador
    st.session_state.punts_jugador += punts_acumulats
    st.session_state.puntuacio_ronda_jugador = 0
    st.session_state.missatge = f"✅ Has acumulat {punts_acumulats} punts."

    st.session_state.registre_ordinador = torn_ordinador()
    st.session_state.numero_ronda += 1
    comprovar_final()


st.set_page_config(
    page_title="Pig Game",
    page_icon="🐷",
    layout="centered"
)

inicialitzar_estat()

st.title("🐷🎲 Pig Game")
st.subheader("Jugador vs Ordinador")
st.write(f"Objectiu: arribar a **{PUNTUACIO_OBJECTIU} punts**.")

st.divider()

# Els botons es processen abans de mostrar marcador i missatges.
# Així l'efecte del clic es veu immediatament.
col_tira, col_acumula, col_reinicia = st.columns(3)

with col_tira:
    if st.button("🎲 Tirar dau", disabled=st.session_state.joc_acabat):
        accio_tirar()
        st.rerun()

with col_acumula:
    if st.button("💰 Acumular", disabled=st.session_state.joc_acabat):
        accio_acumular()
        st.rerun()

with col_reinicia:
    if st.button("🔄 Reiniciar joc"):
        reiniciar_joc()
        st.rerun()

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("👤 Jugador", st.session_state.punts_jugador)

with col2:
    st.metric("🤖 Ordinador", st.session_state.punts_ordinador)

with col3:
    st.metric("🔁 Ronda", st.session_state.numero_ronda)

st.info(st.session_state.missatge)

if st.session_state.ultima_tirada is not None:
    st.markdown(
        f"<div style='font-size:90px; text-align:center;'>{dibuixa_dau(st.session_state.ultima_tirada)}</div>",
        unsafe_allow_html=True
    )
    st.write(f"Última tirada del jugador: **{st.session_state.ultima_tirada}**")

st.write(f"**Puntuació de la ronda del jugador:** {st.session_state.puntuacio_ronda_jugador}")

if st.session_state.registre_ordinador:
    with st.expander("Veure últim torn de l'ordinador", expanded=True):
        for linia in st.session_state.registre_ordinador:
            st.write(linia)

st.divider()

if st.session_state.joc_acabat:
    st.header("🏁 Fi del joc")
    st.write(
        f"Marcador final → Jugador: **{st.session_state.punts_jugador}** | "
        f"Ordinador: **{st.session_state.punts_ordinador}**"
    )

    if st.session_state.guanyador == "jugador":
        st.success("🏆 Guanya el JUGADOR!")
        st.balloons()
    elif st.session_state.guanyador == "ordinador":
        st.error("🤖 Guanya l'ORDINADOR.")
    elif st.session_state.guanyador == "empat":
        st.warning("🤝 Hi ha EMPAT.")
else:
    with st.expander("📘 Regles del joc"):
        st.write("""
        - Pots tirar el dau tantes vegades com vulguis durant el teu torn.
        - Si treus un **1**, perds tots els punts de la ronda.
        - Si cliques **Acumular**, sumes els punts de ronda al marcador total.
        - Després del teu torn, juga l'ordinador.
        - Guanya qui arriba o supera primer els 100 punts després d'una ronda completa.
        """)

