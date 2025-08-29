import streamlit as st

st.title("Aplikasi Multifungsi dengan Streamlit")

# Sidebar untuk memilih fitur
menu = st.sidebar.selectbox(
    "Pilih Fitur", 
    ["Kalkulator", "Konversi Suhu", "Fibonacci"]
)

# ======================================================
# Fitur 1: Kalkulator
# ======================================================
if menu == "Kalkulator":
    st.header("Kalkulator Sederhana")

    # Input angka
    a = st.number_input("Masukkan angka pertama", value=0.0)
    b = st.number_input("Masukkan angka kedua", value=0.0)

    # Pilih operator
    operator = st.selectbox("Pilih operator", ["+", "-", "×", "÷"])

    if st.button("Hitung"):
        if operator == "+":
            hasil = a + b
        elif operator == "-":
            hasil = a - b
        elif operator == "×":
            hasil = a * b
        elif operator == "÷":
            if b != 0:
                hasil = a / b
            else:
                hasil = "Error (pembagian dengan nol)"
        st.success(f"Hasil: {hasil}")

# ======================================================
# Fitur 2: Konversi Suhu
# ======================================================
elif menu == "Konversi Suhu":
    st.header("Konversi Suhu")

    # Input suhu
    suhu = st.number_input("Masukkan nilai suhu", value=0.0)
    asal = st.selectbox("Dari", ["Celcius", "Reamur", "Fahrenheit"])
    tujuan = st.selectbox("Ke", ["Celcius", "Reamur", "Fahrenheit"])

    def konversi(suhu, asal, tujuan):
        # Konversi asal -> Celcius
        if asal == "Celcius":
            c = suhu
        elif asal == "Reamur":
            c = suhu * 5/4
        elif asal == "Fahrenheit":
            c = (suhu - 32) * 5/9

        # Konversi Celcius -> tujuan
        if tujuan == "Celcius":
            return c
        elif tujuan == "Reamur":
            return c * 4/5
        elif tujuan == "Fahrenheit":
            return (c * 9/5) + 32

    if st.button("Konversi"):
        hasil = konversi(suhu, asal, tujuan)
        st.success(f"Hasil: {hasil:.2f} {tujuan}")

# ======================================================
# Fitur 3: Fibonacci
# ======================================================
elif menu == "Fibonacci":
    st.header("Deret Fibonacci")

    n = st.number_input("Masukkan jumlah bilangan Fibonacci", min_value=1, step=1)

    def fibonacci(n):
        seq = []
        a, b = 0, 1
        for _ in range(n):
            seq.append(a)
            a, b = b, a+b
        return seq

    if st.button("Generate"):
        st.write(f"Deret Fibonacci sebanyak {n} bilangan:")
        st.success(fibonacci(n))
