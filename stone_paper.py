import streamlit as st
import random

# Initialize session state for scores
if "hscore" not in st.session_state:
    st.session_state.hscore = 0
if "cscore" not in st.session_state:
    st.session_state.cscore = 0

st.title("🎮 Rock-Paper-Scissors Game")
st.write("First to 5 points wins the game!")

# Function to play one round
def play(user_choice):
    com_choice = random.randint(1, 3)
    choices = {1: "Stone 🪨", 2: "Paper 📄", 3: "Scissors ✂️"}
    result_text = f"You chose **{choices[user_choice]}**, Computer chose **{choices[com_choice]}**.\n\n"

    # Determine winner
    if user_choice == com_choice:
        result_text += "It's a draw!"
    elif (user_choice == 1 and com_choice == 3) or \
         (user_choice == 2 and com_choice == 1) or \
         (user_choice == 3 and com_choice == 2):
        st.session_state.hscore += 1
        result_text += "You won this round! 🏆"
    else:
        st.session_state.cscore += 1
        result_text += "Computer won this round! 👾"

    st.write(result_text)
    st.write(f"**Scores:** You: {st.session_state.hscore} | Computer: {st.session_state.cscore}")

    # Check for game end
    if st.session_state.hscore == 5:
        st.success("🎉 Congratulations! You won the game! 🏅")
        reset_game()
    elif st.session_state.cscore == 5:
        st.error("👿 Computer won the game! Better luck next time!")
        reset_game()

# Function to reset the game
def reset_game():
    st.session_state.hscore = 0
    st.session_state.cscore = 0

st.write("### Make your move:")
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🪨 Stone"):
        play(1)
with col2:
    if st.button("📄 Paper"):
        play(2)
with col3:
    if st.button("✂️ Scissors"):
        play(3)

if st.button("Reset Game 🔄"):
    reset_game()
    st.write("Game reset! Make your move.")
