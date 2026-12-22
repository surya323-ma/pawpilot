"""Browser version: MuJoCo renders on the server."""
import json
import os
import streamlit as st
from simulation import Simulation
from robot_controller import RobotController

ROOT = os.path.dirname(os.path.abspath(__file__))
st.set_page_config(page_title="PawPilot", layout="wide")
st.title("PawPilot")


def make():
    cfg = json.load(open(os.path.join(ROOT, "config", "config.json")))
    cfg["sim"].update(render_w=640, render_h=440)
    sim = Simulation(cfg, ROOT)
    return cfg, sim, RobotController(cfg, sim)


if "bot" not in st.session_state:
    st.session_state.bot = make()
cfg, sim, rc = st.session_state.bot
CMDS = {"Forward": (1, False, False), "Back": (-1, False, False), "Sit": (0, True, False),
        "Stand": (0, False, False), "Jump": (0, False, True)}
choice = None
for col, name in zip(st.columns(len(CMDS)), CMDS):
    if col.button(name, use_container_width=True):
        choice = name
reset = st.button("Reset robot")
view = st.empty()
if reset:
    sim.reset()
    rc.reset()
if choice:
    vx, sit, jump = CMDS[choice]
    rc.set_command(vx, 0, 0)
    rc.set_sit(sit)
    if jump:
        rc.request_jump()
    every = max(1, round(1 / (cfg["sim"]["control_hz"] * sim.dt)))
    for k in range(int(3 / sim.dt)):
        if k == int(2 / sim.dt):
            rc.set_command(0, 0, 0)
        if k % every == 0:
            rc.update(every * sim.dt)
        sim.step()
        if k % int(0.1 / sim.dt) == 0:
            view.image(sim.render())
view.image(sim.render())
st.caption(f"State: {rc.state}")
