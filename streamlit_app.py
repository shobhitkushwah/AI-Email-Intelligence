import streamlit as st
import pandas as pd
from predictor import analyze_email

st.set_page_config(
    page_title="AI Email Intelligence",
    page_icon="📧",
    layout="wide"
)

st.title("📧 AI Email Intelligence System")
st.caption("NLP-Powered Email Classification, Priority Scoring & Automated Triage")

tab1, tab2 = st.tabs(["🔍 Single Email Analyzer", "📂 Batch CSV Triage"])

# --- TAB 1: SINGLE EMAIL ---
with tab1:
    st.subheader("Analyze an Incoming Email")

    sample_options = {
        "Custom Email (Type your own)": "",
        "Finance Alert (High)": "Alert: A transaction of $1,250.00 was debited from your checking account. Please verify immediately.",
        "Work Deadline (High)": "Client requested urgent changes to the API authentication module by EOD today.",
        "Customer Support (Medium)": "We have received your refund request #4920 and will process it within 5 business days.",
        "Promotions (Low)": "Flat 60% OFF on all winter fashion! Limited time weekend flash sale.",
        "Spam Phishing (Low)": "CONGRATULATIONS! You have won $1,000,000 in the international lottery! Click here to claim!"
    }

    selected_sample = st.selectbox("Try a sample email or type your own:", list(sample_options.keys()))
    email_input = st.text_area(
        "Email Content:",
        value=sample_options[selected_sample],
        height=160,
        placeholder="Paste email subject and body here..."
    )

    if st.button("🚀 Analyze Email", type="primary"):
        if not email_input.strip():
            st.warning("Please enter some email text first.")
        else:
            result = analyze_email(email_input)

            st.divider()
            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("📂 Category", result["category"])
                st.progress(result["category_confidence"] / 100)
                st.caption(f"Confidence: **{result['category_confidence']}%**")

            with col2:
                pri = result["priority"]
                pri_icon = "🔴" if pri.lower() == "high" else ("🟡" if pri.lower() == "medium" else "🟢")
                st.metric("⚡ Priority", f"{pri_icon} {pri}")
                st.progress(result["priority_confidence"] / 100)
                st.caption(f"Confidence: **{result['priority_confidence']}%**")

            with col3:
                st.metric("🎯 Overall Confidence", f"{result['overall_confidence']}%")
                if result["needs_review"]:
                    st.error("⚠️ Needs Manual Review")
                else:
                    st.success("✅ Auto-Triage Ready")

            st.info(f"**💡 Recommended Action:** {result['suggested_action']}")

# --- TAB 2: BATCH CSV UPLOAD ---
with tab2:
    st.subheader("Bulk Classify Emails from CSV")
    st.write("Upload a CSV file containing a **`text`** column (or test with `data/emails.csv`).")

    uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

    if uploaded_file is not None:
        df_batch = pd.read_csv(uploaded_file)

        if "text" not in df_batch.columns:
            st.error("CSV file must contain a column named 'text'.")
        else:
            if st.button("⚡ Run Batch Classification"):
                results = [analyze_email(str(t)) for t in df_batch["text"]]
                res_df = pd.DataFrame(results)

                final_df = pd.concat([df_batch[["text"]], res_df], axis=1)

                st.success(f"Processed {len(final_df)} emails successfully!")

                c1, c2 = st.columns(2)
                with c1:
                    st.write("**Category Breakdown**")
                    st.bar_chart(final_df["category"].value_counts())
                with c2:
                    st.write("**Priority Breakdown**")
                    st.bar_chart(final_df["priority"].value_counts())

                st.dataframe(final_df, use_container_width=True)

                csv_export = final_df.to_csv(index=False).encode("utf-8")
                st.download_button(
                    label="📥 Download Classified Emails (CSV)",
                    data=csv_export,
                    file_name="classified_emails_output.csv",
                    mime="text/csv"
                )