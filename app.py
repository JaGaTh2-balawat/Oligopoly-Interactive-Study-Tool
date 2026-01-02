import streamlit as st
import matplotlib.pyplot as plt
import pyttsx3
import tempfile
import threading
import os

engine = pyttsx3.init('sapi5')
engine.setProperty('rate', 160)  

voices = engine.getProperty('voices')
if len(voices) > 1:
    engine.setProperty('voice', voices[1].id) 
else:
    engine.setProperty('voice', voices[0].id)  

def speak_text(text):
    def run():
        engine.say(text)
        engine.runAndWait()
    thread = threading.Thread(target=run, daemon=True)
    thread.start()

def generate_audio_file(text):
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    filename = temp_file.name
    temp_file.close()  
    
    engine.save_to_file(text, filename)
    engine.runAndWait() 
    
    return filename

def get_ai_response(user_input):
    query = user_input.lower()
    
    if "game theory" in query or "prisoner" in query or "payoff" in query or "nash" in query:
        return ("Game theory helps explain firm behaviour in oligopoly due to interdependence. "
                "The classic example is the Prisoner's Dilemma: two firms can set high or low prices.\n\n"
                "• If both set high price → both earn £3m profit\n"
                "• If one sets low while the other sets high → low-price firm earns £4m, high-price earns only £0.5m\n"
                "• If both set low → both earn £1m\n\n"
                "Each firm has a dominant strategy to set low price, leading to the Nash equilibrium where both earn £1m — worse than if they both cooperated.\n\n"
                "This explains why prices tend to be low in non-collusive oligopolies and why firms are tempted to collude, but collusion is unstable due to cheating incentives.")

    elif "kinked" in query or "demand curve" in query or "price rigidity" in query:
        return ("The kinked demand curve explains price rigidity in oligopoly.\n\n"
                "The demand curve has a kink at the current market price:\n"
                "• Above the kink → elastic: if one firm raises price, rivals don't follow → firm loses lots of sales\n"
                "• Below the kink → inelastic: if one firm cuts price, rivals match → firm gains little extra sales\n\n"
                "Result: Firms are reluctant to change price. Prices stay stable even if costs change within a range.")

    elif "oligopoly" in query and ("what" in query or "define" in query or "feature" in query):
        return ("Oligopoly is a market structure dominated by a few large firms.\n\n"
                "Key features:\n"
                "• High barriers to entry\n"
                "• Interdependence between firms\n"
                "• Product differentiation\n"
                "• Non-price competition (advertising, branding, loyalty schemes)\n"
                "• Possibility of collusion\n\n"
                "Examples: supermarkets, airlines, banking, mobile networks.")

    elif "collusion" in query or "collude" in query or "cartel" in query:
        return ("Collusion is when oligopoly firms agree to restrict competition to earn higher profits like a monopoly.\n\n"
                "Types:\n"
                "• Overt collusion → formal cartels (often illegal)\n"
                "• Tacit collusion → unspoken understanding\n\n"
                "Game theory shows it's unstable because each firm has incentive to cheat.")

    elif "non-price" in query or "advertising" in query or "competition" in query:
        return ("In oligopoly, firms often avoid price wars and compete through non-price methods:\n"
                "• Heavy advertising and branding\n"
                "• Loyalty schemes and discounts\n"
                "• Product improvements and innovation\n"
                "• Better service and packaging\n\n"
                "This builds brand loyalty and raises barriers to entry.")

    else:
        return ("Great question about oligopoly! Common topics include the kinked demand curve, game theory (Prisoner's Dilemma), collusion, and non-price competition. "
                "Please ask about one of these and I'll explain clearly!")

def draw_kinked_demand():
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.plot([0, 6], [12, 6], 'b-', linewidth=3, label='Elastic (above kink)')
    ax.plot([6, 12], [6, 0], 'b-', linewidth=3, label='Inelastic (below kink)')
    ax.vlines(6, 0, 6, linestyles='dashed', colors='gray')
    ax.hlines(6, 0, 6, linestyles='dashed', colors='gray')
    ax.set_xlabel('Quantity')
    ax.set_ylabel('Price (£)')
    ax.set_title('Kinked Demand Curve in Oligopoly')
    ax.legend()
    ax.grid(True)
    return fig

def draw_prisoners_dilemma():
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.axis('off')
    table_data = [
        ["", "Firm B: High Price", "Firm B: Low Price"],
        ["Firm A: High Price", "£3m , £3m", "£0.5m , £4m"],
        ["Firm A: Low Price", "£4m , £0.5m", "£1m , £1m"]
    ]
    ax.table(cellText=table_data[1:], colLabels=table_data[0], cellLoc='center', loc='center')
    ax.set_title("Prisoner's Dilemma Payoff Matrix\n(Profits for Firm A, Firm B)", fontsize=14)
    return fig

# Streamlit UI
st.set_page_config(page_title="Oligopoly Study Tool", layout="wide")
st.title("🧑‍🏫 Oligopoly Interactive Study Tool")
st.markdown("**Inspired by NotebookLM • Full Offline Audio Dialogue**")

tab1, tab2 = st.tabs(["💬 Dialogue Mode (Audio Enabled)", "📹 Video Summaries & Visualizations"])

with tab1:
    st.header("Teacher-Student Conversation")
    st.markdown("Type a question — the teacher will **speak aloud** and provide playable audio!")

    if 'messages' not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg["role"] == "assistant" and "audio" in msg:
                st.audio(msg["audio"], format="audio/mp3")

    if prompt := st.chat_input("Ask about oligopoly, game theory, kinked demand..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Teacher responding..."):
                response = get_ai_response(prompt)
            st.markdown(response)
            
            # Generate audio file
            audio_path = generate_audio_file(response)
            st.audio(audio_path, format="audio/mp3")
            
            # Speak aloud in background
            speak_text(response)
            
            st.session_state.messages.append({"role": "assistant", "content": response, "audio": audio_path})

with tab2:
    st.header("Video Summaries, Diagrams & Exam Tips")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Video 1: Kinked Demand Curve")
        st.video("https://www.youtube.com/watch?v=Ec19ljjvlCI")
        st.markdown("**Exam Tip**: Draw the kink clearly, label elastic/inelastic parts, mention MR discontinuity.")
        st.pyplot(draw_kinked_demand())
    with col2:
        st.subheader("Video 2: Game Theory")
        st.video("https://www.youtube.com/watch?v=Z_S0VA4jKes")
        st.markdown("**Exam Tip**: Draw payoff matrix, identify dominant strategy & Nash equilibrium.")
        st.pyplot(draw_prisoners_dilemma())

st.caption("Complete Offline MVP with Real Audio • Ready for Markaroo Internship • December 2025")