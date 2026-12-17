# app_pages/5_summary.py
import streamlit as st
import matplotlib.pyplot as plt

def page(goto, ASSETS):
    st.title("Summary & Receipt")

    b = st.session_state.get("booking")
    if not b:
        st.warning("No booking data.")
        if st.button("Go to Booking"):
            goto("booking")
        return

    st.markdown("### Booking Summary")
    st.write("Vehicle:", b.get("vehicle"))
    st.write("Vehicle number:", b.get("vehicle_number"))
    st.write("Slot:", b.get("slot"))
    st.write("Amount:", b.get("cost"))
    st.write("Paid at:", b.get("paid_at"))

    # show final grid with path if available
    env = st.session_state.get("env")
    if env:
        path = st.session_state.get("path_taken", [])
        fig, ax = plt.subplots(figsize=(4,4))
        ax.set_xlim(-0.5, env.size-0.5)
        ax.set_ylim(-0.5, env.size-0.5)
        ax.invert_yaxis()
        ax.set_xticks(range(env.size))
        ax.set_yticks(range(env.size))
        ax.grid(True)
        xs = [p[0] for p in path]
        ys = [p[1] for p in path]
        ax.plot(xs, ys, marker='o', color='red')
        st.pyplot(fig)
    else:
        st.info("No environment to display.")

    if st.button("Download Receipt (PDF)"):
        from utils.pdf_generator import make_pdf_receipt
        pdf_bytes = make_pdf_receipt(b)
        st.download_button("Download PDF", data=pdf_bytes, file_name="receipt.pdf", mime="application/pdf")

    if st.button("Back to Home"):
        goto("home")
