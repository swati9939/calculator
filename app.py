
# app.py

import streamlit as st
from calculator import calculate, percentage

# Page configuration
st.set_page_config(
    page_title="Python Calculator",
    page_icon="🧮",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #101827, #243b55);
    color: white;
}

.calculator-title {
    text-align: center;
    color: #00e5ff;
    font-size: 35px;
    font-weight: bold;
}

.display {
    background: #172337;
    color: #00e5ff;
    padding: 20px;
    border-radius: 12px;
    text-align: right;
    font-size: 35px;
    font-weight: bold;
    border: 1px solid #00e5ff;
}

.stButton button {
    width: 100%;
    height: 55px;
    border-radius: 12px;
    font-size: 22px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="calculator-title">🧮 Python Calculator</div>',
    unsafe_allow_html=True
)

st.write("")

# Initialize session state
if "display" not in st.session_state:
    st.session_state.display = "0"

if "first_number" not in st.session_state:
    st.session_state.first_number = None

if "operator" not in st.session_state:
    st.session_state.operator = None

if "new_input" not in st.session_state:
    st.session_state.new_input = True


def enter_digit(value):
    if st.session_state.new_input:
        st.session_state.display = value
        st.session_state.new_input = False
    else:
        if st.session_state.display == "0":
            st.session_state.display = value
        else:
            st.session_state.display += value


def enter_decimal():
    if st.session_state.new_input:
        st.session_state.display = "0."
        st.session_state.new_input = False
    elif "." not in st.session_state.display:
        st.session_state.display += "."


def clear():
    st.session_state.display = "0"
    st.session_state.first_number = None
    st.session_state.operator = None
    st.session_state.new_input = True


def delete():
    if not st.session_state.new_input:
        st.session_state.display = (
            st.session_state.display[:-1] or "0"
        )


def choose_operator(op):
    if st.session_state.operator and not st.session_state.new_input:
        calculate_result()
        
    st.session_state.first_number = float(st.session_state.display)
    st.session_state.operator = op
    st.session_state.new_input = True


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

        st.session_state.display = str(result)
        st.session_state.first_number = None
        st.session_state.operator = None
        st.session_state.new_input = True

    except ZeroDivisionError as error:
        st.session_state.display = str(error)
        st.session_state.first_number = None
        st.session_state.operator = None
        st.session_state.new_input = True

    except (ValueError, OverflowError):
        st.session_state.display = "Error"
        clear()


def show_percentage():
    try:
        result = percentage(float(st.session_state.display))
        st.session_state.display = str(result)
        st.session_state.new_input = True
    except ValueError:
        clear()


# Calculator display
st.markdown(
    f'<div class="display">{st.session_state.display}</div>',
    unsafe_allow_html=True
)

st.write("")

# First row
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.button("C", on_click=clear, key="clear", type="secondary")
with c2:
    st.button("⌫", on_click=delete, key="delete")
with c3:
    st.button("%", on_click=show_percentage, key="percent")
with c4:
    st.button("÷", on_click=choose_operator, args=("/",), key="divide")

# Second row
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.button("7", on_click=enter_digit, args=("7",), key="seven")
with c2:
    st.button("8", on_click=enter_digit, args=("8",), key="eight")
with c3:
    st.button("9", on_click=enter_digit, args=("9",), key="nine")
with c4:
    st.button("×", on_click=choose_operator, args=("*",), key="multiply")

# Third row
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.button("4", on_click=enter_digit, args=("4",), key="four")
with c2:
    st.button("5", on_click=enter_digit, args=("5",), key="five")
with c3:
    st.button("6", on_click=enter_digit, args=("6",), key="six")
with c4:
    st.button("−", on_click=choose_operator, args=("-",), key="subtract")

# Fourth row
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.button("1", on_click=enter_digit, args=("1",), key="one")
with c2:
    st.button("2", on_click=enter_digit, args=("2",), key="two")
with c3:
    st.button("3", on_click=enter_digit, args=("3",), key="three")
with c4:
    st.button("+", on_click=choose_operator, args=("+",), key="add")

# Fifth row
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.button("0", on_click=enter_digit, args=("0",), key="zero")
with c2:
    st.button(".", on_click=enter_decimal, key="decimal")
with c3:
    st.button("=", on_click=calculate_result, key="equals", type="primary")
with c4:
    st.button("AC", on_click=clear, key="all_clear")

st.write("---")
st.caption("Built with Python 🐍 and Streamlit")

# calculator.py

def calculate(num1, operator, num2):
    """Perform mathematical calculations."""

    if operator == "+":
        return num1 + num2

    elif operator == "-":
        return num1 - num2

    elif operator == "*":
        return num1 * num2

    elif operator == "/":
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero!")
        return num1 / num2

    else:
        raise ValueError("Invalid operator")


def percentage(number):
    return number / 100
