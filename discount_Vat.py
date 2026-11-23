
import streamlit as st

st.title("โปรแกรมคำนวณส่วนลดสินค้าและ VAT 7%")

# Input
price = st.number_input("กรอกราคาสินค้า (บาท)", min_value=0.0, value=1000.0)
discount_percent = st.number_input("กรอกส่วนลด (%)", min_value=0.0, max_value=100.0, value=20.0)

# Process และ Output
if st.button("คำนวณราคา"):

    # คำนวณส่วนลด
    discount = price * discount_percent / 100

    # คำนวณราคาหลังหักส่วนลด
    price_after_discount = price - discount

    # คำนวณ VAT 7%
    vat = price_after_discount * 0.07

    # คำนวณราคาสุทธิ
    total = price_after_discount + vat

    # แสดงผลลัพธ์
    st.subheader("ผลการคำนวณ")

    st.write(f"ราคาสินค้า: {price:,.2f} บาท")
    st.write(f"ส่วนลด: {discount_percent:.2f}%")
    st.write(f"จำนวนเงินส่วนลด: {discount:,.2f} บาท")
    st.write(f"ภาษี VAT 7%: {vat:,.2f} บาท")

    st.success(f"ราคาสุทธิที่ต้องจ่าย: {total:,.2f} บาท")
