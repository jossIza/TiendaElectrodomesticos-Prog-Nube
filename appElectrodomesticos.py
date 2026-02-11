import streamlit as st
import pandas as pd

catalogo = {
    "Refrigeradora": 15000,
    "Lavadora": 12000,
    "Microondas": 3500,
    "Licuadora": 1200,
    "Aire acondicionado": 18000,
    "Plancha": 800,
    "Televisor": 9500,
    "Cafetera": 2500
}


if "factura" not in st.session_state:
    st.session_state.factura = pd.DataFrame(columns=["Producto", "Precio", "Cant", "Subtotal"])

st.title(" Electrodomésticos Jeenthor-Izaguirre")
st.divider()


with st.form("compra"):
    col1, col2 = st.columns(2)
    
    with col1:
        
        producto = st.selectbox("Seleccione Producto", list(catalogo.keys()))
        cantidad = st.number_input("Cantidad", min_value=1, step=1)
        
    with col2:
        
        cliente = st.text_input("Nombre del Cliente")
        rtn = st.text_input("RTN / Identidad")

    btn = st.form_submit_button("Agregar a Factura")

    if btn:
        
        precio_unitario = catalogo[producto]
        subtotal_item = precio_unitario * cantidad
        
        nueva_fila = {
            "Producto": producto, 
            "Precio": precio_unitario, 
            "Cant": cantidad, 
            "Subtotal": subtotal_item
        }
        
        st.session_state.factura = pd.concat([st.session_state.factura, pd.DataFrame([nueva_fila])], ignore_index=True)


st.subheader("Lista de Facturación")
if not st.session_state.factura.empty:
    st.write(f"Cliente:** {cliente} | **RTN:** {rtn}")
    st.table(st.session_state.factura) # Tabla sencilla

    
    sub_total = st.session_state.factura["Subtotal"].sum()
    impuesto = sub_total * 0.15
    total_pagar = sub_total + impuesto

    
    c1, c2, c3 = st.columns(3)
    c1.metric("Subtotal", f"L. {sub_total}")
    c2.metric("ISV (15%)", f"L. {impuesto}")
    c3.metric("TOTAL", f"L. {total_pagar}")
else:
    st.info("No existen productos en la factura.")