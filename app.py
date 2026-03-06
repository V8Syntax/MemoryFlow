import streamlit as st
import pandas as pd
import plotly.express as px
from algorithms import *
from metrics import *

st.set_page_config(
    page_title="MemoryFlow Simulator",
    layout="wide",
    page_icon="🧠"
)

# ---------- UI STYLE ----------

st.markdown("""
<style>

.main {
    background-color: #0e1117;
}

h1 {
    color: #00d4ff;
}

.metric-card {
    background-color:#161b22;
    padding:15px;
    border-radius:10px;
}

</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------

st.title("🧠 MemoryFlow – Interactive Memory Allocation Simulator")
st.caption("Visual Analysis of Contiguous Memory Allocation & Fragmentation")

# ---------- SIDEBAR ----------

st.sidebar.header("Memory Configuration")

blocks_input = st.sidebar.text_input(
    "Memory Blocks (space separated)",
    "100 500 200 300 600"
)

process_input = st.sidebar.text_input(
    "Process Sizes",
    "212 417 112 426"
)

algorithm = st.sidebar.selectbox(
    "Select Algorithm",
    ["First Fit","Best Fit","Worst Fit","Next Fit"]
)

run = st.sidebar.button("Run Simulation")

blocks = list(map(int, blocks_input.split()))
processes = list(map(int, process_input.split()))

# ---------- RUN SIMULATION ----------

if run:

    if algorithm == "First Fit":
        alloc, rem = first_fit(blocks, processes)

    elif algorithm == "Best Fit":
        alloc, rem = best_fit(blocks, processes)

    elif algorithm == "Worst Fit":
        alloc, rem = worst_fit(blocks, processes)

    else:
        alloc, rem = next_fit(blocks, processes)

    total, used, free, frag = calculate_metrics(blocks, rem)

    # ---------- METRICS ----------

    col1,col2,col3,col4 = st.columns(4)

    col1.metric("Total Memory", f"{total} KB")
    col2.metric("Used Memory", f"{used} KB")
    col3.metric("Free Memory", f"{free} KB")
    col4.metric("Fragmentation", f"{frag} KB")

    st.divider()

    # ---------- PROCESS TABLE ----------

    st.subheader("Process Allocation Table")

    table_data = []

    for i,p in enumerate(processes):

        if alloc[i] != -1:
            block = f"B{alloc[i]+1}"
        else:
            block = "Not Allocated"

        table_data.append({
            "Process":f"P{i+1}",
            "Process Size":p,
            "Allocated Block":block
        })

    df = pd.DataFrame(table_data)

    st.dataframe(df, use_container_width=True)

    st.divider()

    # ---------- MEMORY VISUALIZATION ----------

    st.subheader("Memory Block Visualization")

    mem_data = []

    for i in range(len(blocks)):
        used_block = blocks[i] - rem[i]

        mem_data.append({
            "Block":f"B{i+1}",
            "Used":used_block,
            "Free":rem[i]
        })

    df_mem = pd.DataFrame(mem_data)

    fig = px.bar(
        df_mem,
        x="Block",
        y=["Used","Free"],
        title="Memory Usage per Block",
        color_discrete_map={
            "Used":"red",
            "Free":"green"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ---------- ALGORITHM COMPARISON ----------

    st.subheader("Algorithm Fragmentation Comparison")

    algorithms = {
        "First Fit": first_fit,
        "Best Fit": best_fit,
        "Worst Fit": worst_fit,
        "Next Fit": next_fit
    }

    comp = {}

    for name, func in algorithms.items():
        _, r = func(blocks, processes)
        _,_,_,f = calculate_metrics(blocks, r)
        comp[name] = f

    df_comp = pd.DataFrame({
        "Algorithm":list(comp.keys()),
        "Fragmentation":list(comp.values())
    })

    fig2 = px.bar(
        df_comp,
        x="Algorithm",
        y="Fragmentation",
        color="Algorithm",
        title="Fragmentation Comparison Between Algorithms"
    )

    st.plotly_chart(fig2, use_container_width=True)