import streamlit as st

# Custom Page Config
st.set_page_config(page_title="AI Ally Mastery Scorecard", page_icon="🚀")

st.title("AI Ally: 2025 Mastery Scorecard")
st.subheader("Are you a Literacy Learner or a Mastery Orchestrator?")

st.markdown("""
Move the sliders to reflect your current AI habits. 
*Be honest—Mastery starts with a clear baseline!*
""")

# Categories and Descriptions
categories = {
    "Prompt Logic": ("I ask basic questions (e.g., 'Write a list.')", "I use multi-step personas and complex constraints."),
    "Workflow": ("I copy-paste text between apps manually.", "I use Agents/APIs to move data automatically."),
    "Verification": ("I trust the output without checking facts.", "I use **Agent-in-the-Loop** to audit AI logic."),
    "Data Security": ("I use public tools with sensitive data.", "I only use the **AI Ally** secure cloud moat."),
    "Strategy": ("I use AI to save 5 minutes on a task.", "I use AI to redesign how my whole team works.")
}

total_score = 0

# UI Sliders
for cat, (label_min, label_max) in categories.items():
    st.write(f"### {cat}")
    col1, col2 = st.columns([1, 1])
    with col1: st.caption(f"1: {label_min}")
    with col2: st.caption(f"5: {label_max}")
    
    score = st.slider(f"Select your {cat} score", 1, 5, 3, label_visibility="collapsed")
    total_score += score
    st.divider()

# Result Logic and Content
if st.button("Calculate My Mastery Level", type="primary"):
    st.header(f"Your Score: {total_score}/25")
    
    if total_score >= 21:
        st.balloons()
        st.success("### LEVEL: MASTERY ORCHESTRATOR 👑")
        st.markdown("""
        **The Verdict:** You aren't just using AI; you are directing an orchestra. You understand the shift to **Agent-in-the-Loop** and are likely already reclaiming 20%+ of your work week.
        
        **Your 2026 Move:** Start mentoring. You are an **AI Champion**. Your goal for next year is to help one other person move from Literacy to Mastery.
        """)
        
    elif 13 <= total_score <= 20:
        st.info("### LEVEL: ADAPTIVE ARCHITECT 🏗️")
        st.markdown("""
        **The Verdict:** You have moved past the 'What is a prompt?' phase. You are building workflows, but you might still be doing too much 'manual' checking.
        
        **Your 2026 Move:** Trust the Agents. Focus on moving from 'Human-in-the-Loop' to 'Agent-in-the-Loop.' Look for one process you can automate end-to-end.
        """)
        
    else:
        st.warning("### LEVEL: LITERACY LEARNER 📚")
        st.markdown("""
        **The Verdict:** You are in the foundational phase. You're experimenting, which is great, but you’re likely still treating AI as a search engine rather than a colleague.
        
        **Your 2026 Move:** Audit your 'Grunt Work.' Pick your most repetitive weekly task and use the **AI Ally** roadmap to build your first automated prompt strategy.
        """)

st.sidebar.markdown("---")
st.sidebar.write("Powered by **AI Ally** | Efficiency with Empathy")