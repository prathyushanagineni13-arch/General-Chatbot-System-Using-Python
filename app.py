
import streamlit as st

st.title("🤖 Personal Assistant Chatbot")
st.write("Hello! I am your personal assistant. Let's get started!")

user_name = st.text_input("What is your name?")

if user_name:
    st.write(f"Hi {user_name}! What would you like to do today? 😊")

    categories = {
        'Book Tickets 🎟️': ['Train Ticket', 'Flight Ticket', 'Metro Ticket'],
        'Shopping 🛍️': ['Online', 'Offline'],
        'Entertainment 🎧': ['Music', 'Movies'],
        'Food & Delivery 🍕': ['Order Food'],
        'Health & Medicine 💊': ['Order Medicine'],
        'Set Reminders ⏰': ['Set Reminder'],
        'Exit 🚪': ['Bye']
    }

    category = st.selectbox("Choose a category:", list(categories.keys()))
    action = st.selectbox(
        f"What would you like to do in {category}?",
        categories[category]
    )

    if category == 'Shopping 🛍️':
        shop_type = st.radio(
            "Do you want to shop Online or Offline?",
            ["Online", "Offline"]
        )

        if shop_type == "Online":
            product = st.text_input("What product are you looking for?")
            website = st.selectbox("Choose website:", ["Amazon", "Flipkart", "Myntra"])
        else:
            city = st.text_input("Which city?")
            store_type = st.text_input("What kind of store?")

    if category == 'Set Reminders ⏰':
        task = st.text_input("What task should I remind you about?")
        reminder_time = st.time_input("At what time?")

    if st.button("Submit"):
        if category == 'Shopping 🛍️':
            if shop_type == "Online" and product:
                output = f"{user_name}, you can shop for {product} at {website}."
            elif shop_type == "Offline" and city and store_type:
                output = f"{user_name}, find {store_type} stores in {city}."
            else:
                output = "Please provide complete shopping details."

        elif category == 'Book Tickets 🎟️':
            links = {
                'Train Ticket': 'https://www.irctc.co.in/',
                'Flight Ticket': 'https://www.makemytrip.com/',
                'Metro Ticket': 'https://www.irctc.co.in/'
            }
            output = f"Book your {action}: {links[action]}"

        elif category == 'Entertainment 🎧':
            links = {
                'Music': 'https://open.spotify.com/',
                'Movies': 'https://www.youtube.com/'
            }
            output = f"Enjoy {action}: {links[action]}"

        elif category == 'Food & Delivery 🍕':
            output = "Order food from Swiggy or Zomato."

        elif category == 'Health & Medicine 💊':
            output = "Visit MedPlus to order medicines."

        elif category == 'Set Reminders ⏰':
            if task:
                output = f"Reminder details: {task} at {reminder_time}. Note: this does not schedule a notification."
            else:
                output = "Please enter a task."

        elif category == 'Exit 🚪':
            output = f"Goodbye, {user_name}!"

        st.success(output)
      
