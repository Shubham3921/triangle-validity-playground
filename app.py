"""
Triangle Validity Playground
A beginner-friendly Streamlit app that checks whether three side lengths
can form a valid triangle and visually explains the result.
"""

import math
import streamlit as st
import matplotlib.pyplot as plt

# ── Page configuration ────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Triangle Validity Playground",
    page_icon="📐",
    layout="centered",
)

# ── Helper functions ───────────────────────────────────────────────────────────

def is_valid_triangle(a: float, b: float, c: float) -> bool:
    """Return True only when all three triangle-inequality conditions hold."""
    return a > 0 and b > 0 and c > 0 and (a + b > c) and (b + c > a) and (a + c > b)


def classify_sides(a: float, b: float, c: float) -> str:
    """Classify by side lengths: equilateral, isosceles, or scalene."""
    if a == b == c:
        return "Equilateral"
    elif a == b or b == c or a == c:
        return "Isosceles"
    else:
        return "Scalene"


def classify_angles(a: float, b: float, c: float) -> str:
    """
    Classify by angles using the law of cosines.
    Compare the square of the longest side with the sum of squares of the other two.
    """
    sides = sorted([a, b, c])
    s1, s2, s3 = sides  # s3 is the longest side

    lhs = s3 ** 2
    rhs = s1 ** 2 + s2 ** 2

    if math.isclose(lhs, rhs, rel_tol=1e-9):
        return "Right"
    elif lhs < rhs:
        return "Acute"
    else:
        return "Obtuse"


def get_inequality_details(a: float, b: float, c: float) -> list[dict]:
    """
    Return a list of dicts describing each of the three inequality checks,
    so the UI can show which ones pass and which fail.
    """
    checks = [
        {"expr": f"{a} + {b} > {c}", "label": "a + b > c", "passes": a + b > c},
        {"expr": f"{b} + {c} > {a}", "label": "b + c > a", "passes": b + c > a},
        {"expr": f"{a} + {c} > {b}", "label": "a + c > b", "passes": a + c > b},
    ]
    return checks


def draw_triangle(a: float, b: float, c: float):
    """
    Draw a triangle using coordinates computed from the three side lengths.
    Side 'a' lies along the x-axis; vertex C is found via trigonometry.
    Returns a Matplotlib figure.
    """
    # Place A at origin, B at (a, 0)
    ax_coord = 0.0
    ay_coord = 0.0
    bx_coord = float(a)
    by_coord = 0.0

    # Find C using the law of cosines for angle A
    cos_A = (a**2 + c**2 - b**2) / (2 * a * c)
    # Clamp to [-1, 1] to avoid floating-point issues in acos
    cos_A = max(-1.0, min(1.0, cos_A))
    angle_A = math.acos(cos_A)

    cx_coord = c * math.cos(angle_A)
    cy_coord = c * math.sin(angle_A)

    # Triangle vertices
    xs = [ax_coord, bx_coord, cx_coord, ax_coord]
    ys = [ay_coord, by_coord, cy_coord, ay_coord]

    fig, ax = plt.subplots(figsize=(5, 4))
    ax.fill(xs[:-1], ys[:-1], color="#dbeafe", alpha=0.6, zorder=1)
    ax.plot(xs, ys, color="#2563eb", linewidth=2.5, zorder=2)

    # Label the vertices
    offset = max(a, b, c) * 0.04
    ax.text(ax_coord - offset, ay_coord - offset, "A", fontsize=12, fontweight="bold", color="#1e40af")
    ax.text(bx_coord + offset * 0.3, by_coord - offset, "B", fontsize=12, fontweight="bold", color="#1e40af")
    ax.text(cx_coord, cy_coord + offset * 0.5, "C", fontsize=12, fontweight="bold", color="#1e40af")

    # Label the sides at their midpoints
    mid_ab = ((ax_coord + bx_coord) / 2, (ay_coord + by_coord) / 2 - offset * 1.2)
    mid_bc = ((bx_coord + cx_coord) / 2 + offset * 0.5, (by_coord + cy_coord) / 2)
    mid_ac = ((ax_coord + cx_coord) / 2 - offset * 1.5, (ay_coord + cy_coord) / 2)

    ax.text(mid_ab[0], mid_ab[1], f"a={a}", fontsize=10, ha="center", color="#374151")
    ax.text(mid_bc[0], mid_bc[1], f"b={b}", fontsize=10, ha="center", color="#374151")
    ax.text(mid_ac[0], mid_ac[1], f"c={c}", fontsize=10, ha="center", color="#374151")

    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Triangle Sketch", fontsize=13, fontweight="bold", color="#1f2937", pad=12)
    fig.tight_layout()
    return fig


# ── Session state initialisation ──────────────────────────────────────────────

def reset_defaults():
    """Reset all three sides to the default value of 5."""
    st.session_state["side_a"] = 5
    st.session_state["side_b"] = 5
    st.session_state["side_c"] = 5


# Initialise session state on first run
if "side_a" not in st.session_state:
    st.session_state["side_a"] = 5
if "side_b" not in st.session_state:
    st.session_state["side_b"] = 5
if "side_c" not in st.session_state:
    st.session_state["side_c"] = 5


# ── UI: Header ─────────────────────────────────────────────────────────────────

st.title("📐 Triangle Validity Playground")
st.markdown(
    "Adjust the three side lengths using the sliders below and instantly see "
    "whether they form a **valid triangle**, along with a sketch and a full explanation."
)
st.divider()

# ── UI: Educational presets ────────────────────────────────────────────────────

st.subheader("⚡ Quick Presets")
st.markdown("Click any button to load a classic example:")

col_p1, col_p2, col_p3, col_reset = st.columns(4)

with col_p1:
    if st.button("🟢 Equilateral\n(5, 5, 5)", use_container_width=True):
        st.session_state["side_a"] = 5
        st.session_state["side_b"] = 5
        st.session_state["side_c"] = 5

with col_p2:
    if st.button("🔵 Right Triangle\n(3, 4, 5)", use_container_width=True):
        st.session_state["side_a"] = 3
        st.session_state["side_b"] = 4
        st.session_state["side_c"] = 5

with col_p3:
    if st.button("🔴 Invalid\n(1, 2, 5)", use_container_width=True):
        st.session_state["side_a"] = 1
        st.session_state["side_b"] = 2
        st.session_state["side_c"] = 5

with col_reset:
    if st.button("↩️ Reset\nDefaults", use_container_width=True):
        reset_defaults()

st.divider()

# ── UI: Sliders ────────────────────────────────────────────────────────────────

st.subheader("📏 Set Side Lengths")
st.markdown("Each side length must be between **1** and **100**.")

col_a, col_b, col_c = st.columns(3)

with col_a:
    a = st.slider("Side A", min_value=1, max_value=100, key="side_a", help="Length of side A")

with col_b:
    b = st.slider("Side B", min_value=1, max_value=100, key="side_b", help="Length of side B")

with col_c:
    c = st.slider("Side C", min_value=1, max_value=100, key="side_c", help="Length of side C")

st.divider()

# ── Core logic ─────────────────────────────────────────────────────────────────

valid = is_valid_triangle(a, b, c)
checks = get_inequality_details(a, b, c)

# ── UI: Validity result ────────────────────────────────────────────────────────

st.subheader("✅ Result")

if valid:
    st.success(f"**VALID TRIANGLE** — sides ({a}, {b}, {c}) satisfy all three triangle inequalities.")
else:
    st.error(f"**INVALID TRIANGLE** — sides ({a}, {b}, {c}) do not satisfy all triangle inequalities.")

# ── UI: Inequality breakdown ───────────────────────────────────────────────────

st.subheader("🔍 Triangle Inequality Checks")
st.markdown(
    "A valid triangle must satisfy **all three** conditions below. "
    "The sum of any two sides must be strictly greater than the third side."
)

for check in checks:
    icon = "✅" if check["passes"] else "❌"
    status = "Passes" if check["passes"] else "Fails"
    color = "green" if check["passes"] else "red"
    result_val = eval(check["expr"])  # safe: only numeric arithmetic
    st.markdown(
        f"{icon} &nbsp; `{check['label']}` &nbsp;→&nbsp; "
        f"`{check['expr']}` &nbsp;=&nbsp; `{result_val}` &nbsp;— "
        f"<span style='color:{color}'>**{status}**</span>",
        unsafe_allow_html=True,
    )

st.divider()

# ── UI: Classification (valid triangles only) ──────────────────────────────────

if valid:
    st.subheader("📊 Triangle Classification")

    side_class = classify_sides(a, b, c)
    angle_class = classify_angles(a, b, c)

    col_cl1, col_cl2 = st.columns(2)

    with col_cl1:
        st.metric(label="By Sides", value=side_class)
        if side_class == "Equilateral":
            st.caption("All three sides are equal.")
        elif side_class == "Isosceles":
            st.caption("Exactly two sides are equal.")
        else:
            st.caption("All three sides are different.")

    with col_cl2:
        st.metric(label="By Angles", value=angle_class)
        if angle_class == "Right":
            st.caption("One angle is exactly 90°.")
        elif angle_class == "Acute":
            st.caption("All angles are less than 90°.")
        else:
            st.caption("One angle is greater than 90°.")

    st.divider()

# ── UI: Triangle sketch ────────────────────────────────────────────────────────

st.subheader("🖼️ Triangle Sketch")

if valid:
    try:
        fig = draw_triangle(a, b, c)
        st.pyplot(fig)
        plt.close(fig)  # free memory
    except Exception as e:
        # This should not happen for valid triangles, but handle it gracefully
        st.warning(f"Could not render the triangle sketch: {e}")
else:
    st.info(
        "💡 **No sketch available** — the selected side lengths do not form a valid triangle, "
        "so drawing one would be misleading. Adjust the sliders until all three inequality "
        "checks pass to see a sketch."
    )

st.divider()

# ── UI: Footer / tip ───────────────────────────────────────────────────────────

st.markdown(
    "<small style='color:#6b7280;'>**Tip:** The triangle inequality theorem states that "
    "the sum of any two sides of a triangle must always be greater than the third side. "
    "This is a fundamental rule of Euclidean geometry.</small>",
    unsafe_allow_html=True,
)
