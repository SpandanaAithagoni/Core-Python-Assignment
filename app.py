import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Mini Projects Dashboard",
    page_icon="🚀",
    layout="wide"
)

st.sidebar.title("🚀 Mini Projects Dashboard")

menu = st.sidebar.radio(
    "Select Project",
    [
        "Home",
        "Shopping Cart Calculator",
        "Restaurant Menu Manager",
        "Student Performance Analyzer",
        "Seat Reservation System",
        "Patient Disease Search",
        "Customer Feedback Analyzer",
        "Ride Fare Calculator"
    ]
)

if menu == "Home":

    st.title("🚀 Mini Projects Dashboard")

    st.markdown("""
    ### Available Projects

    🛒 Shopping Cart Calculator

    🍽️ Restaurant Menu Manager

    🎓 Student Performance Analyzer

    🚌 Seat Reservation System

    🏥 Patient Disease Search

    ⭐ Customer Feedback Analyzer

    🚕 Ride Fare Calculator
    """)

elif menu == "Shopping Cart Calculator":

    st.title("🛒 Shopping Cart Calculator")

    items_text = st.text_area(
        "Enter prices separated by commas",
        "50000,2000,500,1500"
    )

    if st.button("Calculate Bill"):

        try:
            prices = [
                float(x.strip())
                for x in items_text.split(",")
                if x.strip()
            ]

            total = sum(prices)

            discount = 0

            if len(prices) > 5:
                discount = total * 0.10
                total -= discount

            st.metric("Total Price", f"₹{total:.2f}")

            if discount:
                st.success(
                    f"Discount Applied: ₹{discount:.2f}"
                )

        except:
            st.error("Invalid input")

elif menu == "Restaurant Menu Manager":

    st.title("🍽️ Restaurant Menu Manager")

    if "restaurant_menu" not in st.session_state:
        st.session_state.restaurant_menu = [
            "Pizza",
            "Burger",
            "Pasta",
            "Salad"
        ]

    item = st.text_input("Menu Item")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("Add Item"):

            if item:
                st.session_state.restaurant_menu.append(item)

    with col2:

        if st.button("Remove Item"):

            if item in st.session_state.restaurant_menu:
                st.session_state.restaurant_menu.remove(item)

    if st.button("Check Availability"):

        if item in st.session_state.restaurant_menu:
            st.success(f"{item} is available")
        else:
            st.error(f"{item} is not available")

    st.subheader("Current Menu")

    st.write(st.session_state.restaurant_menu)

elif menu == "Student Performance Analyzer":

    st.title("🎓 Student Performance Analyzer")

    data = st.text_area(
        "Enter students and marks",
        """John:85,78,92
Alice:88,79,95
Bob:70,75,80"""
    )

    if st.button("Analyze"):

        students = {}

        for line in data.split("\n"):

            if ":" in line:

                name, marks = line.split(":")
                students[name.strip()] = [
                    float(x)
                    for x in marks.split(",")
                ]

        averages = {}

        for student, marks in students.items():
            averages[student] = round(
                sum(marks) / len(marks),
                2
            )

        top = max(
            averages,
            key=averages.get
        )

        st.dataframe(
            pd.DataFrame(
                {
                    "Student": averages.keys(),
                    "Average": averages.values()
                }
            )
        )

        st.success(
            f"Top Performer: {top}"
        )

elif menu == "Seat Reservation System":

    st.title("🚌 Seat Reservation System")

    total = st.number_input(
        "Total Seats",
        min_value=1,
        value=10
    )

    if "booked_seats" not in st.session_state:
        st.session_state.booked_seats = [2, 5, 7]

    seat = st.number_input(
        "Seat Number",
        min_value=1,
        value=1
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button("Book Seat"):

            if seat not in st.session_state.booked_seats:
                st.session_state.booked_seats.append(seat)

    with col2:

        if st.button("Cancel Seat"):

            if seat in st.session_state.booked_seats:
                st.session_state.booked_seats.remove(seat)

    available = [
        s
        for s in range(
            1,
            total + 1
        )
        if s not in st.session_state.booked_seats
    ]

    st.write(
        "Booked Seats:",
        sorted(st.session_state.booked_seats)
    )

    st.write(
        "Available Seats:",
        available
    )

elif menu == "Patient Disease Search":

    st.title("🏥 Patient Disease Search")

    patients = [
        {
            "Name": "Alice",
            "Age": 30,
            "Disease": "Flu"
        },
        {
            "Name": "Bob",
            "Age": 45,
            "Disease": "Diabetes"
        },
        {
            "Name": "Charlie",
            "Age": 35,
            "Disease": "Flu"
        }
    ]

    disease = st.text_input(
        "Enter Disease"
    )

    if st.button("Search"):

        result = []

        for patient in patients:

            if patient["Disease"].lower() == disease.lower():
                result.append(
                    patient["Name"]
                )

        if result:
            st.success(result)
        else:
            st.warning(
                "No patients found"
            )

    st.dataframe(
        pd.DataFrame(patients)
    )

elif menu == "Customer Feedback Analyzer":

    st.title("⭐ Customer Feedback Analyzer")

    ratings = st.text_input(
        "Enter Ratings",
        "5,4,3,5,2,4,1,5"
    )

    if st.button("Analyze Feedback"):

        values = [
            int(x)
            for x in ratings.split(",")
        ]

        positive = 0

        for rating in values:

            if rating >= 4:
                positive += 1

        percent = round(
            positive /
            len(values)
            * 100,
            2
        )

        st.metric(
            "Positive Feedback",
            f"{percent}%"
        )

elif menu == "Ride Fare Calculator":

    st.title("🚕 Ride Fare Calculator")

    trips = st.text_input(
        "Trip Distances",
        "5,10,3"
    )

    if st.button("Calculate Fare"):

        distances = [
            float(x)
            for x in trips.split(",")
        ]

        fares = []

        total = 0

        for distance in distances:

            fare = 50 + (10 * distance)

            fares.append(
                {
                    "Distance": distance,
                    "Fare": fare
                }
            )

            total += fare

        st.dataframe(
            pd.DataFrame(fares)
        )

        st.success(
            f"Total Fare: ₹{total:.2f}"
        )
