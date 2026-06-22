import streamlit as st
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CATALOG = ROOT / "data/catalog/episodes.csv"

st.set_page_config(page_title="Robot Episode Viewer", layout="wide")
st.title("Robot Research Platform - Episode Viewer")

if not CATALOG.exists():
    st.error(f"Catalog not found: {CATALOG}")
    st.stop()

df = pd.read_csv(CATALOG)
st.metric("Total episodes", len(df))
st.dataframe(df, width='stretch')

episode_id = st.selectbox("Choose episode", df["episode_id"].tolist())
row = df[df["episode_id"] == episode_id].iloc[0]

st.subheader("Metadata")
st.json(row.to_dict())

video_path = ROOT / str(row["video_front"])
if video_path.exists():
    st.subheader("Front camera")
    st.video(str(video_path))
else:
    st.warning(f"Video not found: {video_path}")
