import streamlit as st

st.set_page_config(page_title="Mechanical Lab App", page_icon="⚙️")

st.title("⚙️ Mechanical Engineering Lab Web App")
st.write("Simple lab tools for Mechanical Engineering students (UET Taxila style 🚀)")

menu = st.sidebar.selectbox(
    "Select Experiment",
    ["Stress & Strain", "Young's Modulus", "Beam Deflection (Simple)"]
)

# ---------------- STRESS & STRAIN ----------------
if menu == "Stress & Strain":
    st.header("🔩 Stress & Strain Calculator")

    force = st.number_input("Force (N)", min_value=0.0)
    area = st.number_input("Area (m²)", min_value=0.0)
    original_length = st.number_input("Original Length (m)", min_value=0.0)
    change_length = st.number_input("Change in Length (m)", min_value=0.0)

    if st.button("Calculate Stress & Strain"):
        if area > 0 and original_length > 0:
            stress = force / area
            strain = change_length / original_length

            st.success(f"Stress = {stress:.2f} Pa")
            st.success(f"Strain = {strain:.6f}")
        else:
            st.error("Area and Length must be greater than 0")

# ---------------- YOUNG'S MODULUS ----------------
elif menu == "Young's Modulus":
    st.header("📐 Young's Modulus Calculator")

    force = st.number_input("Force (N)", min_value=0.0, key="f2")
    area = st.number_input("Area (m²)", min_value=0.0, key="a2")
    length = st.number_input("Original Length (m)", min_value=0.0, key="l2")
    extension = st.number_input("Extension (m)", min_value=0.0, key="e2")

    if st.button("Calculate Young's Modulus"):
        if area > 0 and length > 0 and extension > 0:
            stress = force / area
            strain = extension / length
            youngs_modulus = stress / strain

            st.success(f"Young's Modulus = {youngs_modulus:.2f} Pa")
        else:
            st.error("Invalid inputs")

# ---------------- BEAM DEFLECTION ----------------
elif menu == "Beam Deflection (Simple)":
    st.header("🏗 Beam Deflection (Simply Supported Beam)")

    load = st.number_input("Load (N)", min_value=0.0)
    length = st.number_input("Length of Beam (m)", min_value=0.0)
    E = st.number_input("Young's Modulus (Pa)", min_value=0.0)
    I = st.number_input("Moment of Inertia (m⁴)", min_value=0.0)

    # formula: δ = (F * L^3) / (48 * E * I)
    if st.button("Calculate Deflection"):
        if E > 0 and I > 0:
            deflection = (load * length**3) / (48 * E * I)
            st.success(f"Beam Deflection = {deflection:.6f} m")
        else:
            st.error("E and I must be greater than 0")
