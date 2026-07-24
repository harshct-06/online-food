import streamlit as st

st.title("Online Food Ordering System")

name = st.text_input("Enter Customer Name")

restaurant = st.selectbox(
    "Select Restaurant",
    ["Domino's", "Pizza Hut", "KFC", "McDonald's"]
)

food_items = st.multiselect(
    "Choose Food Items",
    ["Pizza", "Burger", "French Fries", "Chicken", "Soft Drink"]
)

quantity = st.slider(
    "Select Quantity",
    min_value=1,
    max_value=10,
    value=1
)

instructions = st.text_area("Delivery Instructions")

payment = st.radio(
    "Payment Method",
    ["Cash on Delivery", "UPI", "Credit Card"]
)

confirm = st.checkbox("Confirm Order")

if st.button("Place Order"):
    if confirm:
        st.success("Order Placed Successfully!")

        order = {
            "Customer Name": name,
            "Restaurant": restaurant,
            "Food Items": food_items,
            "Quantity": quantity,
            "Delivery Instructions": instructions,
            "Payment Method": payment
        }

        st.json(order)
    else:
        st.warning("Please confirm your order.")