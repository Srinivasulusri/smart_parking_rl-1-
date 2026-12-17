# app_pages/3_booking.py
import streamlit as st
import os
from datetime import datetime
from PIL import Image
from utils.qr_generator import make_qr_data_url

def page(goto, ASSETS):
    st.title("Choose a Slot & Book")

    # require vehicle selected
    if st.session_state.get("vehicle_type") is None:
        st.warning("Please select vehicle first.")
        if st.button("Go to Vehicle Selection"):
            goto("vehicle")
        return

    size = st.slider("Grid size (N x N)", 6, 12, 10)
    st.session_state.grid_size = size

    # define parking tile coordinates (a row of parking spots near middle-right)
    park_y = size // 2
    parking_coords = [[size - 1 - i, park_y] for i in range(5)]  # 5 slots at right side

    # images
    slot_empty = Image.open(os.path.join(ASSETS, "slot_empty.png"))
    slot_parking = Image.open(os.path.join(ASSETS, "slot_parking.png"))
    vehicle_icons = {
        "Car": Image.open(os.path.join(ASSETS, "icons", "car.png")).resize((48,48), Image.Resampling.LANCZOS),
        "EV": Image.open(os.path.join(ASSETS, "icons", "ev.png")).resize((48,48), Image.Resampling.LANCZOS),
        "Bike": Image.open(os.path.join(ASSETS, "icons", "bike.png")).resize((36,36), Image.Resampling.LANCZOS),
        "Auto": Image.open(os.path.join(ASSETS, "icons", "auto.png")).resize((48,48), Image.Resampling.LANCZOS),
    }

    st.markdown("Click a parking tile to select & book:")

    # render grid as rows of images with buttons
    selected = st.session_state.get("booking", {}).get("slot")
    for y in range(size):
        cols = st.columns(size, gap="small")
        for x in range(size):
            is_parking = [x,y] in parking_coords
            with cols[x]:
                # show either parking tile or empty
                if is_parking:
                    img = slot_parking
                else:
                    img = slot_empty
                # if this is the booked & paid slot, overlay vehicle icon
                if selected == [x,y] and st.session_state.get("booking", {}).get("paid_at"):
                    base = img.copy().convert("RGBA")
                    icon = vehicle_icons.get(st.session_state.get("vehicle_type"), vehicle_icons["Car"])
                    # paste center
                    bx, by = base.size
                    ix, iy = icon.size
                    pos = ((bx - ix)//2, (by - iy)//2)
                    base.paste(icon, pos, icon.convert("RGBA"))
                    st.image(base, width="stretch")
                else:
                    st.image(img, width="stretch")

                # tile button:
                label = f"{x},{y}"
                if st.button(label, key=f"btn_{x}_{y}"):
                    if not is_parking:
                        st.warning("Not a parking slot.")
                    else:
                        price = st.session_state.get("vehicle_price", 50)
                        st.session_state.booking = {
                            "vehicle": st.session_state.vehicle_type,
                            "slot": [x, y],
                            "cost": price,
                            "vehicle_number": "",
                            "time": str(datetime.now()),
                            "paid_at": None,
                            "floor": 1
                        }
                        st.success(f"Selected slot {x},{y} — ₹{price}")

    st.markdown("---")
    if st.session_state.get("booking"):
        b = st.session_state.booking
        # Clean booking display
        st.markdown("### Booking Details")
        st.markdown(f"- **Vehicle:** {b.get('vehicle','')}")
        st.markdown(f"- **Slot:** ({b.get('slot',[None,None])[0]}, {b.get('slot',[None,None])[1]})")
        st.markdown(f"- **Amount:** ₹{b.get('cost')}")
        st.markdown(f"- **Time:** {b.get('time')}")

        b["vehicle_number"] = st.text_input("Vehicle number", value=b.get("vehicle_number",""))
        st.markdown("### Payment (Mock QR)")
        qr = make_qr_data_url(f"PAY:{b.get('cost')}")
        st.image(qr, width=200)
        received = st.number_input("Received amount (₹)", min_value=0, value=0, step=10)

        if st.button("Confirm Payment"):
            if received >= b.get("cost", 0):
                st.session_state.booking["paid_at"] = str(datetime.now())
                st.success("Payment received (mock). Proceed to simulation.")
            else:
                st.error("Received less than required cost.")

        if st.session_state.booking.get("paid_at"):
            if st.button("Proceed to Simulation"):
                # create and store env object
                from rl.parking_env import ParkingEnv
                env = ParkingEnv(size=size, start_position=(0,0),
                                 target_position=tuple(b["slot"]),
                                 parking_lot_coor=parking_coords)
                st.session_state.env = env
                goto("simulation")

    if st.button("Back to Vehicle"):
        goto("vehicle")
