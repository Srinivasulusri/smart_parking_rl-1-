# app_pages/admin_dashboard.py
import streamlit as st
import io, csv

def page(goto, ASSETS):
    st.title("Admin Dashboard")
    bookings = st.session_state.get("all_bookings", [])
    # add current booking if not included
    cur = st.session_state.get("booking")
    if cur and cur not in bookings:
        bookings.append(cur)
        st.session_state["all_bookings"] = bookings

    if not bookings:
        st.info("No bookings yet")
    else:
        total = sum(b.get("cost",0) for b in bookings if b.get("paid_at"))
        st.write(f"Total collected: ₹{total}")
        for i,b in enumerate(bookings):
            st.write(f"{i+1}. {b.get('vehicle')} | Slot:{b.get('slot')} | Paid:{bool(b.get('paid_at'))} | Time:{b.get('time')}")
            if not b.get("admin_verified"):
                if st.button(f"Verify {i+1}", key=f"v{i}"):
                    bookings[i]["admin_verified"] = True
                    st.success("Verified")
        # CSV export
        if st.button("Export CSV"):
            output = io.StringIO()
            writer = csv.writer(output)
            writer.writerow(["vehicle","vehicle_number","slot","cost","paid_at","floor","time","admin_verified"])
            for b in bookings:
                writer.writerow([b.get("vehicle"), b.get("vehicle_number"), b.get("slot"), b.get("cost"), b.get("paid_at"), b.get("floor"), b.get("time"), b.get("admin_verified", False)])
            st.download_button("Download bookings.csv", data=output.getvalue(), file_name="bookings.csv")
    if st.button("Back to Home"):
        goto("home")
