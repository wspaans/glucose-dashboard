import streamlit as st
from dotenv import load_dotenv

from auth import require_auth

load_dotenv()  # laadt .env als die bestaat; bestaande env vars blijven leidend

st.set_page_config(page_title="Glucose dashboard", page_icon="📊", layout="wide")
require_auth()

st.title("Glucose dashboard")
st.write("Kies een pagina in de zijbalk.")
st.markdown(
    """
    - **Live** — rollend overzicht van de laatste uren, met insuline/koolhydraten/pomp-/sensorwissels
    - **Samenvatting** — AGP-samenvattingsstatistieken en tijd-in-bereik over een gekozen periode
    - **AGP profiel** — percentielgrafiek over een 24-uurs samengesteld beeld
    - **Dagoverzicht** — losse glucosegrafiek per dag
    - **Hypo events** / **Hyper events** — detectie en analyse van te lage/hoge periodes
    - **Trends** — geschat HbA1c (GMI) over tijd en overige statistieken
    - **Export** — PDF-rapport van geselecteerde onderdelen
    """
)
