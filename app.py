
# app.py

import streamlit as st
from calculator import calculate, percentage

# Page configuration
st.set_page_config(
    page_title="Python Calculator",
    page_icon="🧮",
    layout="centered"
)

# Custom CSS design
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #101827, #243b55);
    color: white;
}

.title {
    text-align: center;
    color: #00e5ff;
    font-size: 36px;
    font-weight: bold;
}

.display {
    background-color: #172337;
    color: #00e5ff;
    padding: 20px;
    border-radius: 12px;
    text-align: right;
    font-size: 32px;
    font-weight: bold;
    border: 2px solid #00e5ff;
    overflow-wrap: anywhere;
}

.stButton button {
    width: 100%;
    height: 55px;
    border-radius: 10px;
    font-size: 20px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# Application title
st.markdown(
    '<div class="title">🧮 Python Calculator</div>',
    unsafe_allow_html=True
)

st.write("")

# Initialize session state
defaults = {
    "display": "0",
    "first_number": None,
    "operator": None,
    "new_input": True
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# Number input function
def enter_digit(value):
    if st.session_state.new_input:
        st.session_state.display = value
        st.session_state.new_input = False
    elif st.session_state.display == "0":
        st.session_state.display = value
    else:
        st.session_state.display += value


# Decimal function
def enter_decimal():
    if st.session_state.new_input:
        st.session_state.display = "0."
        st.session_state.new_input = False
    elif "." not in st.session_state.display:
        st.session_state.display += "."


# Clear function
def clear():
    st.session_state.display = "0"
    st.session_state.first_number = None
    st.session_state.operator = None
    st.session_state.new_input = True


# Delete function
def delete():
    if not st.session_state.new_input:
        st.session_state.display = (
            st.session_state.display[:-1] or "0"
        )


# Operator selection
def choose_operator(op):
    if st.session_state.operator is not None:
        if not st.session_state.new_input:
            calculate_result()
            if st.session_state.display == "Error":
                return

    st.session_state.first_number = float(
        st.session_state.display
    )
    st.session_state.operator = op
    st.session_state.new_input = True


# Calculation function
def calculate_result():
    if st.session_state.operator is None:
        return

    try:
        second_number = float(st.session_state.display)

        result = calculate(
            st.session_state.first_number,
            st.session_state.operator,
            second_number
        )

        if not result == result or abs(result) == float("inf"):
            raise ValueError("Invalid result")

        if result == int(result):
            result = int(result)

        st.session_state.display = str(result)
        st.session_state.first_number = None
        st.session_state.operator = None
        st.session_state.new_input = True

    except (ZeroDivisionError, ValueError, OverflowError):
        st.session_state.display = "Error"
        st.session_state.first_number = None
        st.session_state.operator = None
        st.session_state.new_input = True


# Percentage function
def show_percentage():
    try:
        result = percentage(float(st.session_state.display))
        st.session_state.display = str(result)
        st.session_state.new_input = True
    except ValueError:
        clear()


# Display
st.markdown(
    f'<div class="display">{st.session_state.display}</div>',
    unsafe_allow_html=True
)

st.write("")

# Row 1
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.button("AC", on_click=clear, key="clear")

with c2:
    st.button("⌫", on_click=delete, key="delete")

with c3:
    st.button("%", on_click=show_percentage, key="percent")

with c4:
    st.button("÷", on_click=choose_operator, args=("/",), key="divide")


# Row 2
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.button("7", on_click=enter_digit, args=("7",), key="seven")

with c2:
    st.button("8", on_click=enter_digit, args=("8",), key="eight")

with c3:
    st.button("9", on_click=enter_digit, args=("9",), key="nine")

with c4:
    st.button("×", on_click=choose_operator, args=("*",), key="multiply")


# Row 3
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.button("4", on_click=enter_digit, args=("4",), key="four")

with c2:
    st.button("5", on_click=enter_digit, args=("5",), key="five")

with c3:
    st.button("6", on_click=enter_digit, args=("6",), key="six")

with c4:
    st.button("−", on_click=choose_operator, args=("-",), key="subtract")


# Row 4
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.button("1", on_click=enter_digit, args=("1",), key="one")

with c2:
    st.button("2", on_click=enter_digit, args=("2",), key="two")

with c3:
    st.button("3", on_click=enter_digit, args=("3",), key="three")

with c4:
    st.button("+", on_click=choose_operator, args=("+",), key="add")


# Row 5
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.button("0", on_click=enter_digit, args=("0",), key="zero")

with c2:
    st.button(".", on_click=enter_decimal, key="decimal")

with c3:
    st.button("=", on_click=calculate_result, key="equals", type="primary")

with c4:
    st.button("C", on_click=clear, key="reset")


st.divider()

st.caption("Built with Python 🐍 and Streamlit")
st.caption("Basic Calculator | Addition | Subtraction | Multiplication | Division")
