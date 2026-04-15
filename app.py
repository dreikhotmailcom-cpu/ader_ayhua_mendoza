import streamlit as st
from producto_service import validar_producto

st.title("Registro de Productos - Dulcino")

nombre = st.text_input("Nombre del producto")
precio = st.text_input("Precio del producto")

categorias = st.multiselect(
    "Categorías",
    ["Chocolates","Caramelos","Mashmelos","Galletas","Salados","Gomas de mascar"]
)

venta = st.radio("¿El producto está en venta?", ["Sí", "No"])

if st.button("Guardar"):
    mensaje = validar_producto(nombre, precio, categorias, venta)
    st.write(mensaje)
