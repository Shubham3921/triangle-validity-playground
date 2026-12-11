# 📐 Triangle Validity Playground

An interactive, beginner-friendly Python app built with **Streamlit** that checks whether three side lengths can form a valid triangle and visually explains the result.

---

## Features

| Feature | Description |
|---|---|
| **Side-length sliders** | Three sliders (range 1–100, default 5) for sides A, B, and C |
| **Live validation** | Instantly shows VALID or INVALID as you drag the sliders |
| **Inequality breakdown** | Shows which of the three triangle-inequality checks pass or fail |
| **Triangle sketch** | Draws the triangle with labelled sides and vertices (valid only) |
| **Classification** | Identifies equilateral / isosceles / scalene and acute / right / obtuse |
| **Quick presets** | One-click buttons for equilateral (5,5,5), right (3,4,5), and invalid (1,2,5) |
| **Reset button** | Restores all sides to their default value of 5 |

---

## Requirements

- Python 3.10 or higher
- pip

---

## Setup & Run

### 1 — Clone or download the project

```bash
git clone <your-repo-url>
cd Triangle_Validity_Playground
```

Or simply place `app.py` and `requirements.txt` in the same folder.

### 2 — (Recommended) Create a virtual environment

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

### 3 — Install dependencies

```bash
pip install -r requirements.txt
```

### 4 — Launch the app

```bash
streamlit run app.py
```

Streamlit will print a local URL (usually `http://localhost:8501`). Open it in your browser and start experimenting!

---

## How the triangle inequality works

A set of three lengths **a**, **b**, **c** forms a valid triangle if and only if **all three** of the following conditions hold:

```
a + b > c
b + c > a
a + c > b
```

If any single condition fails, the sides cannot close into a triangle.

---

## Triangle classification quick reference

### By sides
| Type | Rule |
|---|---|
| Equilateral | a = b = c |
| Isosceles | Exactly two sides are equal |
| Scalene | All three sides are different |

### By angles (law of cosines)
Let **s** be the longest side.

| Type | Rule |
|---|---|
| Right | s² = a² + b² |
| Acute | s² < a² + b² |
| Obtuse | s² > a² + b² |

---

## Project structure

```
Triangle_Validity_Playground/
├── app.py            # Main Streamlit application
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

---

## License

MIT — free to use and modify for learning purposes.
