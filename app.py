import streamlit as st

st.set_page_config(page_title="Solo Living Companion", page_icon="🌍", layout="centered")

st.title("🌍 Solo Living Companion")
st.write("A practical support tool for students living abroad alone.")

# Mood check-in
st.header("1. Mood Check-In")

mood = st.selectbox(
    "How are you feeling today?",
    ["Select one", "Happy", "Stressed", "Lonely", "Overwhelmed"]
)

if mood == "Happy":
    st.success("That’s great. Write down one thing that made today feel good.")
elif mood == "Stressed":
    st.warning("Take a short break and focus on one task at a time.")
elif mood == "Lonely":
    st.info("Call someone from home, listen to familiar music, or cook something comforting.")
elif mood == "Overwhelmed":
    st.error("Slow down and start with one small task first.")

# Cultural anchor
st.header("2. Cultural Anchor")

anchor = st.text_input("Write one habit that keeps you connected to your culture:")

if anchor:
    st.success(f"Your cultural anchor: {anchor}")

# Weekly reset
st.header("3. Weekly Reset")

meal = st.checkbox("Meal prep")
laundry = st.checkbox("Do laundry")
clean = st.checkbox("Clean room")
family = st.checkbox("Call family")
plan = st.checkbox("Plan next week")

completed = sum([meal, laundry, clean, family, plan])
st.write(f"Tasks completed: {completed}/5")

if completed == 5:
    st.balloons()
    st.success("Amazing — you completed your weekly reset.")

# Grocery budget
st.header("4. Weekly Grocery Budget Planner")

budget = st.number_input("Enter your weekly grocery budget ($):", min_value=0.0, step=1.0)
spent = st.number_input("Enter how much you have spent so far ($):", min_value=0.0, step=1.0)

if budget > 0 and spent >0:
    percent_used = (spent / budget) * 100
    st.write(f"You have used {percent_used:.1f}% of your grocery budget.")
    remaining = budget - spent
    st.write(f"Remaining budget: ${remaining:.2f}")

    if remaining > 0:
        st.success("You are still within your weekly grocery budget.")
    elif remaining == 0:
        st.warning("You have used your full grocery budget for this week.")
    else:
        st.error(f"You are over budget by ${abs(remaining):.2f}")

# Overspending tracker
st.header("5. Overspending Tracker")

overspend_reason = st.selectbox(
    "What usually causes overspending?",
    ["Select one", "Eating out", "Impulse shopping", "Transportation", "Snacks/Coffee", "Other"]
)

if overspend_reason == "Eating out":
    st.info("Try meal-prepping before busy days so you are less likely to buy food outside.")
elif overspend_reason == "Impulse shopping":
    st.info("Wait 24 hours before buying non-essential items.")
elif overspend_reason == "Transportation":
    st.info("Set a weekly transport budget and track it separately.")
elif overspend_reason == "Snacks/Coffee":
    st.info("Plan a small weekly amount for treats so spending stays controlled.")
elif overspend_reason == "Other":
    st.info("Try writing down every extra expense for one week to identify patterns.")

# Reflection
st.header("6. Weekly Reflection")

reflection = st.text_area("Write one short reflection about your week:")

if reflection:
    st.success("Reflection saved.")
    st.write(reflection)

st.caption("Created as a low-fidelity creative sprint prototype.")