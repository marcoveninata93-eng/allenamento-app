"""Allenamento — app Streamlit mobile-first per un piano di allenamento in sedute A/B/C."""
import streamlit as st

st.set_page_config(page_title="Allenamento", page_icon="docs/app/favicon.png", layout="centered", initial_sidebar_state="collapsed")

import importlib  # noqa: E402
import sys  # noqa: E402
from pathlib import Path  # noqa: E402

import lib  # noqa: E402

# Su Streamlit Cloud un aggiornamento del codice riesegue le pagine ma lascia in memoria i moduli di lib/
# già importati: se i file sono cambiati li ricarica, dipendenze prima, così pagine e moduli combaciano.
_LIB_ORDER = ["plan", "auth", "logic", "storage", "timer", "ui", "services"]
_stamp = tuple((p.name, p.stat().st_mtime_ns, p.stat().st_size) for p in sorted(Path(lib.__file__).parent.glob("*.py")))
if getattr(lib, "_stamp", None) != _stamp:  # mai visto (processo già avviato col codice vecchio) o cambiato
    for _name in _LIB_ORDER:
        _mod = sys.modules.get(f"lib.{_name}")
        if _mod is not None:
            importlib.reload(_mod)
lib._stamp = _stamp

from lib import services as S  # noqa: E402
from lib import ui as U  # noqa: E402

U.inject_css()

pages = [
    st.Page("views/allenamento.py", title="Allenamento", url_path="allenamento", default=True),
    st.Page("views/progressi.py", title="Progressi", url_path="progressi"),
    st.Page("views/storico.py", title="Storico", url_path="storico"),
    st.Page("views/piano.py", title="Piano", url_path="piano"),
    st.Page("views/impostazioni.py", title="Impostazioni", url_path="impostazioni"),
]
# la navigazione va dichiarata prima del login: così, dopo l'accesso, si resta sulla pagina richiesta
nav = st.navigation(pages, position="hidden")
S.require_login()
S.bootstrap()
U.nav_bar(pages, nav)
nav.run()
