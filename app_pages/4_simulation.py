# app_pages/4_simulation.py
import streamlit as st
from PIL import Image, ImageDraw
import time
import os
import numpy as np
from rl.train_qlearning import train_qlearning

def page(goto, ASSETS):
    st.title("Simulation — Animated Car Movement")

    if st.session_state.get("env") is None:
        st.warning("Environment missing. Book a slot first.")
        if st.button("Go Booking"):
            goto("booking")
        return

    env = st.session_state.env
    vehicle_type = st.session_state.get("vehicle_type", "Car")
    icon_path = os.path.join(ASSETS, "icons", f"{vehicle_type.lower()}.png")
    if not os.path.exists(icon_path):
        icon_path = os.path.join(ASSETS, "icons", "car.png")
    car_img = Image.open(icon_path).convert("RGBA")
    car_img = car_img.resize((40,40), Image.Resampling.LANCZOS)

    # train Q if not present
    if st.session_state.get("Q_table") is None:
        if st.button("Train Q-Learning (600 eps)"):
            with st.spinner("Training..."):
                Q, rewards = train_qlearning(env, episodes=600)
                st.session_state.Q_table = Q
                st.success("Training complete")
        st.info("Train Q-table then Run Simulation")
        return

    # Run animated simulation using Q-table
    if st.button("Run Animated Simulation"):
        placeholder = st.empty()
        Q = st.session_state.Q_table
        state = env.reset()
        done = False
        path = [env.position]
        max_steps = 500
        step = 0

        grid = env.build_grid()
        tile = 50
        canvas_w = env.size * tile
        canvas_h = env.size * tile

        while not done and step < max_steps:
            action = int(np.argmax(Q[state]))
            next_state, reward, done, _ = env.step(action)
            pos = env.position  # (x,y)
            path.append(pos)
            # draw frame
            canvas = Image.new("RGBA", (canvas_w, canvas_h), (255,255,255,255))
            draw = ImageDraw.Draw(canvas)
            # draw grid
            for y in range(env.size):
                for x in range(env.size):
                    rect = [x*tile, (env.size-1-y)*tile, (x+1)*tile, (env.size-y)*tile]
                    cell = grid[y][x]
                    if cell["type"] == "parking":
                        draw.rectangle(rect, fill=(235,245,230), outline=(200,200,200))
                    else:
                        draw.rectangle(rect, fill=(250,250,250), outline=(220,220,220))
            # draw path dots
            for p in path:
                cx = p[0]*tile + tile//2
                cy = (env.size-1-p[1])*tile + tile//2
                draw.ellipse((cx-6,cy-6,cx+6,cy+6), fill=(255,77,109))
            # paste car
            cx = pos[0]*tile + (tile - car_img.width)//2
            cy = (env.size-1-pos[1])*tile + (tile - car_img.height)//2
            canvas.paste(car_img, (cx, cy), car_img)
            placeholder.image(canvas, width=min(800, canvas_w))
            time.sleep(0.12)
            state = next_state
            step += 1

        st.session_state.path_taken = path
        st.success(f"Simulation finished in {len(path)} steps")
        goto("summary")
