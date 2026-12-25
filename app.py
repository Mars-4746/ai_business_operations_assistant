import json
import os
from datetime import datetime

import streamlit as st
from dotenv import load_dotenv

from logic import blockers, demo_analysis, openai_analysis

load_dotenv()
st.set_page_config(page_title="AI Business Operations Assistant", page_icon="🤖", layout="wide")
queue = st.session_state.setdefault("queue", [])

with st.sidebar:
    st.header("Settings")
    modes = ["Demo mode"] + (["OpenAI API"] if os.getenv("OPENAI_API_KEY") else [])
    mode = st.radio("Processing mode", modes)
    context = st.text_area("Business context", "We are a home services company doing repairs and quotes.")
    prices = st.text_area("Verified prices or policies", placeholder="Standard inspection fee: R450")
    st.caption("Demo mode uses keyword rules, not an AI model.")

st.title("🤖 AI Business Operations Assistant")
st.caption("Triage enquiries, draft replies, check quality and keep a person in control.")
new_tab, review_tab, dash_tab = st.tabs(["New enquiry", "Review queue", "Dashboard"])

with new_tab:
    with st.form("enquiry", clear_on_submit=True):
        name = st.text_input("Customer name (optional)")
        message = st.text_area("Customer enquiry", height=150)
        submitted = st.form_submit_button("Analyse and add to queue", type="primary")
    if submitted and not message.strip():
        st.warning("Please enter an enquiry first.")
    elif submitted:
        try:
            with st.spinner("Processing..."):
                if mode == "OpenAI API":
                    result = openai_analysis(message, context, prices)
                else:
                    result = demo_analysis(message, prices)
            queue.append({**result, "id": len(queue) + 1, "customer": name or "Unknown",
                          "message": message, "status": "Needs review"})
            st.success(f"Added as enquiry #{len(queue)}. Open the Review queue tab.")
        except Exception as exc:
            st.error(f"Could not process the enquiry: {exc}")

with review_tab:
    if not queue:
        st.info("No enquiries yet.")
    # High urgency first
    for item in sorted(queue, key=lambda i: i.get("urgency") != "High"):
        n = item["id"]
        icon = "🔴" if item.get("urgency") == "High" else "🟢"
        title = f"{icon} #{n} · {item['customer']} · {item.get('category')} · {item['status']}"
        with st.expander(title):
            st.markdown("**Original message**")
            st.text(item["message"])
            st.markdown("**Summary**")
            st.text(item.get("summary", ""))
            st.markdown("**Missing information**")
            st.text("\n".join(item.get("missing_information", [])) or "None identified")
            for flag in item.get("risk_flags", []):
                st.warning(flag)
            done = item["status"] != "Needs review"
            draft = st.text_area("Draft reply", item.get("draft_reply", ""), height=180,
                                 key=f"draft{n}", disabled=done)
            problems = blockers(draft, prices)
            for problem in problems:
                st.error(problem)
            checked = st.checkbox("I have reviewed the message, flags and reply.",
                                  key=f"ok{n}", disabled=done)
            left, right = st.columns(2)
            approve = left.button("Approve", key=f"a{n}", type="primary",
                                  disabled=done or bool(problems) or not checked)
            reject = right.button("Reject", key=f"r{n}", disabled=done)
            if approve or reject:
                item.update(status="Approved" if approve else "Rejected", draft_reply=draft,
                            reviewed_at=datetime.now().isoformat(timespec="seconds"))
                st.rerun()

with dash_tab:
    columns = st.columns(4)
    columns[0].metric("Total", len(queue))
    for column, status in zip(columns[1:], ["Needs review", "Approved", "Rejected"]):
        column.metric(status, sum(i["status"] == status for i in queue))
    if queue:
        counts = {}
        for i in queue:
            key = str(i.get("category"))
            counts[key] = counts.get(key, 0) + 1
        st.subheader("Enquiries by category")
        st.bar_chart(counts)
        st.download_button("Download review records (JSON)", json.dumps(queue, indent=2),
                           "review_records.json", "application/json")

st.divider()
st.caption("Portfolio prototype by Mars Marcel. No messages are sent. "
           "The queue is cleared when the page is refreshed.")