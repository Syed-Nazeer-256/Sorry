import json
from pathlib import Path
from urllib.parse import urlencode

import streamlit as st

st.set_page_config(page_title="I'm sorry", page_icon="💌", layout="wide")
st.html(
    "<style>[data-testid=stHeader],[data-testid=stToolbar],footer{display:none!important}"
    ".stMain .block-container{padding:0!important;max-width:100%!important}"
    ".stApp{background:#14101a}iframe{height:100vh!important;border:0;display:block}</style>"
)

# The page runs in a frame and can't see the app's URL, so pass ?to= &from= &lang= in.
html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
query = "?" + urlencode(st.query_params.to_dict())
st.iframe(html.replace("location.search", json.dumps(query)), height=800)
