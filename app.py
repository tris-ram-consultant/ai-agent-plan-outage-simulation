import streamlit as st
import time

st.set_page_config(page_title="AI Agent – Plan and Outage Checker", layout="wide")

st.title("AI Agent – Plan and Outage Checker")
st.caption("Live simulation of backend validation checks")

progress = st.progress(0)
log = st.empty()

events = [
    "REQUEST — Request received from front-facing Agentic AI",
    "VALIDATION — Extracting customer profile",
    "VALIDATION — Checking plan & entitlement",
    "VALIDATION — Querying outage database",
    "DECISION — Correlating customer impact",
    "RESPONSE — Results sent to front-facing Agentic AI",
]

output = ""
for i, e in enumerate(events, start=1):
    time.sleep(1)
    progress.progress(i / len(events))
    output += f"{e}\n"
    log.code(output)

st.success("Simulation completed")
