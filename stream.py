import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# -------------------- APP CONFIG -------------------- #
st.set_page_config(
    page_title="FLOATCHAT",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------- ENHANCED DUMMY DATA -------------------- #
dummy_data = pd.DataFrame([
    {"place": "Hyderabad", "latitude": 17.3850, "longitude": 78.4867, 
     "salinity": 35, "temperature": 30, "ph": 8.1, "dissolved_oxygen": 7.5},
    {"place": "Chennai", "latitude": 13.0827, "longitude": 80.2707, 
     "salinity": 36, "temperature": 32, "ph": 8.2, "dissolved_oxygen": 7.2},
    {"place": "Kolkata", "latitude": 22.5726, "longitude": 88.3639, 
     "salinity": 34, "temperature": 28, "ph": 7.9, "dissolved_oxygen": 7.8},
    {"place": "Mumbai", "latitude": 19.0760, "longitude": 72.8777, 
     "salinity": 35.5, "temperature": 31, "ph": 8.0, "dissolved_oxygen": 7.4},
    {"place": "Visakhapatnam", "latitude": 17.6868, "longitude": 83.2185, 
     "salinity": 34.5, "temperature": 29, "ph": 8.15, "dissolved_oxygen": 7.6},
])

# -------------------- SESSION STATE -------------------- #
if "stage" not in st.session_state:
    st.session_state.stage = "home"
if "username" not in st.session_state:
    st.session_state.username = ""
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# -------------------- ENHANCED CUSTOM CSS -------------------- #
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

/* Global Styles */
.stApp {
    background: linear-gradient(135deg, #0f1419 0%, #1a237e 25%, #000051 50%, #1565c0 75%, #0d47a1 100%);
    animation: gradient 15s ease infinite;
    background-size: 400% 400%;
}

@keyframes gradient {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* Hero Section */
.hero {
    position: relative;
    min-height: 90vh;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    color: white;
    padding: 2rem;
}

.hero h1 {
    font-family: 'Poppins', sans-serif;
    font-size: clamp(3rem, 8vw, 6rem);
    font-weight: 800;
    margin: 0;
    background: linear-gradient(45deg, #ffffff, #64b5f6, #1976d2);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    text-shadow: 0 0 40px rgba(25, 118, 210, 0.5);
    animation: float 3s ease-in-out infinite;
}

@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-20px); }
}

.hero p {
    font-size: clamp(1.2rem, 3vw, 1.8rem);
    margin-top: 1.5rem;
    opacity: 0.95;
    font-weight: 300;
    color: #e3f2fd;
}

/* Glass Morphism Components */
.glass-card {
    background: rgba(13, 71, 161, 0.15);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid rgba(25, 118, 210, 0.3);
    border-radius: 20px;
    padding: 2rem;
    margin: 1rem 0;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
    transition: all 0.3s ease;
}

.glass-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.6);
    border-color: rgba(25, 118, 210, 0.5);
    background: rgba(13, 71, 161, 0.25);
}

/* Enhanced Buttons */
.stButton > button {
    background: linear-gradient(145deg, rgba(25, 118, 210, 0.3), rgba(13, 71, 161, 0.2));
    backdrop-filter: blur(10px);
    border: 2px solid rgba(25, 118, 210, 0.4);
    color: #ffffff;
    font-weight: 600;
    font-size: 1.1rem;
    border-radius: 50px;
    padding: 0.8rem 2rem;
    transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    text-transform: uppercase;
    letter-spacing: 1px;
    box-shadow: 0 5px 15px rgba(0, 0, 0, 0.4);
}

.stButton > button:hover {
    transform: translateY(-3px) scale(1.05);
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.6);
    background: linear-gradient(145deg, rgba(25, 118, 210, 0.5), rgba(13, 71, 161, 0.4));
    border-color: rgba(100, 181, 246, 0.7);
}

/* Input Fields */
.stTextInput > div > div > input,
.stPasswordInput > div > div > input {
    background: rgba(13, 71, 161, 0.2);
    border: 2px solid rgba(25, 118, 210, 0.4);
    border-radius: 15px;
    color: #ffffff;
    padding: 0.7rem 1rem;
    font-size: 1rem;
    backdrop-filter: blur(10px);
    transition: all 0.3s ease;
}

.stTextInput > div > div > input:focus,
.stPasswordInput > div > div > input:focus {
    border-color: rgba(100, 181, 246, 0.8);
    box-shadow: 0 0 20px rgba(25, 118, 210, 0.3);
    background: rgba(13, 71, 161, 0.3);
}

/* Chat Bubbles */
.chat-bubble-user {
    background: linear-gradient(135deg, #1565c0 0%, #0d47a1 100%);
    border-radius: 20px 20px 5px 20px;
    padding: 1rem 1.5rem;
    margin: 1rem 0;
    color: #ffffff;
    box-shadow: 0 5px 15px rgba(0, 0, 0, 0.4);
    animation: slideInRight 0.5s ease;
    max-width: 70%;
    margin-left: auto;
}

.chat-bubble-bot {
    background: linear-gradient(135deg, #263238 0%, #000000 100%);
    border: 1px solid rgba(25, 118, 210, 0.3);
    border-radius: 20px 20px 20px 5px;
    padding: 1rem 1.5rem;
    margin: 1rem 0;
    color: #e3f2fd;
    box-shadow: 0 5px 15px rgba(0, 0, 0, 0.4);
    animation: slideInLeft 0.5s ease;
    max-width: 70%;
}

@keyframes slideInRight {
    from { transform: translateX(50px); opacity: 0; }
    to { transform: translateX(0); opacity: 1; }
}

@keyframes slideInLeft {
    from { transform: translateX(-50px); opacity: 0; }
    to { transform: translateX(0); opacity: 1; }
}

/* Feature Cards */
.feature-card {
    background: rgba(13, 71, 161, 0.15);
    backdrop-filter: blur(20px);
    border-radius: 25px;
    padding: 2.5rem;
    margin: 1.5rem;
    border: 2px solid rgba(25, 118, 210, 0.3);
    transition: all 0.4s ease;
    text-align: center;
}

.feature-card:hover {
    transform: translateY(-10px) scale(1.02);
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.5);
    background: rgba(13, 71, 161, 0.25);
    border-color: rgba(25, 118, 210, 0.5);
}

.feature-card h2 {
    color: #ffffff;
    font-size: 2rem;
    margin-bottom: 1rem;
    font-weight: 700;
}

.feature-card p {
    color: rgba(227, 242, 253, 0.9);
    font-size: 1.1rem;
    line-height: 1.6;
}

/* Fullscreen Center */
.fullscreen-center {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    min-height: 85vh;
    text-align: center;
    color: #ffffff;
    padding: 2rem;
}

/* Labels */
.stTextInput > label,
.stPasswordInput > label {
    color: #ffffff !important;
    font-weight: 600;
    font-size: 1.1rem;
    margin-bottom: 0.5rem;
}

/* Headers */
h1, h2, h3 {
    color: #ffffff !important;
    font-family: 'Poppins', sans-serif;
}

/* Metrics */
.metric-card {
    background: rgba(13, 71, 161, 0.2);
    backdrop-filter: blur(10px);
    border-radius: 20px;
    padding: 1.5rem;
    text-align: center;
    border: 1px solid rgba(25, 118, 210, 0.3);
}

/* Metric text color fix */
.stMetric {
    background: rgba(13, 71, 161, 0.2);
    padding: 1rem;
    border-radius: 15px;
    border: 1px solid rgba(25, 118, 210, 0.3);
}

.stMetric > div {
    color: #ffffff !important;
}

.stMetric label {
    color: #e3f2fd !important;
}

/* Selectbox styling */
.stSelectbox > div > div > select {
    background: rgba(13, 71, 161, 0.2);
    border: 2px solid rgba(25, 118, 210, 0.4);
    border-radius: 15px;
    color: #ffffff;
}

.stSelectbox > label {
    color: #ffffff !important;
}

</style>
""", unsafe_allow_html=True)

# -------------------- HOME PAGE -------------------- #
if st.session_state.stage == "home":
    st.markdown("""
    <div class="hero">
        <h1>🌊 FLOATCHAT 🌊</h1>
        <p>Explore real-time oceanographic & coastal data with interactive AI</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        with st.container():
            username = st.text_input("👤 Username", placeholder="Enter your username")
            password = st.text_input("🔐 Password", type="password", placeholder="Enter your password")
            
            if st.button("🚀 DIVE IN", use_container_width=True):
                if username.strip() == "":
                    st.error("⚠️ Please enter a valid username!")
                else:
                    st.session_state.username = username
                    st.session_state.stage = "menu"
                    st.rerun()

# -------------------- MENU PAGE -------------------- #
elif st.session_state.stage == "menu":
    st.markdown('<div class="fullscreen-center">', unsafe_allow_html=True)
    st.markdown(f"<h1 style='font-size: 3.5rem; margin-bottom: 2rem;'>Welcome, {st.session_state.username}! 🌊</h1>", 
                unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 3, 1])
    with col2:
        st.markdown("<h2 style='margin-bottom: 2rem;'>What would you like to explore?</h2>", 
                    unsafe_allow_html=True)
        
        col_a, col_b = st.columns(2)
        with col_a:
            if st.button("📖 ABOUT US", use_container_width=True):
                st.session_state.stage = "about"
                st.rerun()
        with col_b:
            if st.button("💬 CHATBOT", use_container_width=True):
                st.session_state.stage = "chatbot"
                st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)

# -------------------- ABOUT US PAGE -------------------- #
elif st.session_state.stage == "about":
    st.markdown('<div class="fullscreen-center">', unsafe_allow_html=True)
    
    st.markdown("<h1 style='font-size: 3rem; margin-bottom: 3rem;'>About FLOATCHAT 🌊</h1>", 
                unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h2>🎯 Mission</h2>
            <p>Democratize oceanographic data access for researchers, students, and ocean enthusiasts worldwide through cutting-edge AI technology.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h2>🔮 Vision</h2>
            <p>Create an intelligent platform that transforms complex ocean data into actionable insights without requiring technical expertise.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <h2>🌍 Impact</h2>
            <p>Enable data-driven decisions for climate monitoring, marine conservation, and sustainable fisheries management globally.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🔙 BACK TO MENU", use_container_width=True):
            st.session_state.stage = "menu"
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)

# -------------------- CHATBOT PAGE -------------------- #
elif st.session_state.stage == "chatbot":
    # Header
    st.markdown("<h1 style='text-align: center; margin-bottom: 2rem;'>🤖 FLOATCHAT Assistant</h1>", 
                unsafe_allow_html=True)
    
    # Create two columns for layout
    col1, col2 = st.columns([2, 3])
    
    with col1:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### 📊 Quick Stats")
        
        # Display metrics
        col_a, col_b = st.columns(2)
        with col_a:
            st.metric("Locations", len(dummy_data))
            st.metric("Avg Temp", f"{dummy_data['temperature'].mean():.1f}°C")
        with col_b:
            st.metric("Avg Salinity", f"{dummy_data['salinity'].mean():.1f}")
            st.metric("Avg pH", f"{dummy_data['ph'].mean():.2f}")
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Visualization selector
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.markdown("### 🎨 Visualizations")
        
        viz_type = st.selectbox(
            "Choose visualization:",
            ["3D Scatter Map", "Radar Chart", "Heatmap", "Bar Comparison", "Box Plot"]
        )
        
        if st.button("📈 Generate Visualization", use_container_width=True):
            if viz_type == "3D Scatter Map":
                fig = px.scatter_3d(
                    dummy_data,
                    x='longitude',
                    y='latitude',
                    z='temperature',
                    color='salinity',
                    size='dissolved_oxygen',
                    hover_data=['place', 'ph'],
                    title="3D Ocean Data Visualization",
                    labels={'temperature': 'Temperature (°C)',
                           'salinity': 'Salinity',
                           'dissolved_oxygen': 'DO'},
                    color_continuous_scale='Blues'
                )
                fig.update_layout(
                    scene=dict(
                        xaxis_title="Longitude",
                        yaxis_title="Latitude",
                        zaxis_title="Temperature (°C)"
                    ),
                    height=500,
                    template="plotly_dark",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)"
                )
                st.plotly_chart(fig, use_container_width=True)
                
            elif viz_type == "Radar Chart":
                categories = ['Temperature', 'Salinity', 'pH', 'DO']
                
                fig = go.Figure()
                
                for _, row in dummy_data.iterrows():
                    fig.add_trace(go.Scatterpolar(
                        r=[row['temperature']/32*100, row['salinity']/36*100, 
                           row['ph']/8.2*100, row['dissolved_oxygen']/7.8*100],
                        theta=categories,
                        fill='toself',
                        name=row['place']
                    ))
                
                fig.update_layout(
                    polar=dict(
                        radialaxis=dict(
                            visible=True,
                            range=[0, 100]
                        )),
                    showlegend=True,
                    template="plotly_dark",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    height=500,
                    title="Multi-Parameter Ocean Data Comparison"
                )
                st.plotly_chart(fig, use_container_width=True)
                
            elif viz_type == "Heatmap":
                # Create correlation matrix
                corr_data = dummy_data[['temperature', 'salinity', 'ph', 'dissolved_oxygen']].corr()
                
                fig = px.imshow(
                    corr_data,
                    labels=dict(color="Correlation"),
                    x=['Temperature', 'Salinity', 'pH', 'DO'],
                    y=['Temperature', 'Salinity', 'pH', 'DO'],
                    color_continuous_scale='RdBu',
                    title="Parameter Correlation Heatmap"
                )
                fig.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
                
            elif viz_type == "Bar Comparison":
                fig = make_subplots(
                    rows=2, cols=2,
                    subplot_titles=('Temperature', 'Salinity', 'pH', 'Dissolved Oxygen'),
                    specs=[[{'type': 'bar'}, {'type': 'bar'}],
                          [{'type': 'bar'}, {'type': 'bar'}]]
                )
                
                fig.add_trace(
                    go.Bar(x=dummy_data['place'], y=dummy_data['temperature'],
                          marker_color='#1976d2', name='Temperature'),
                    row=1, col=1
                )
                fig.add_trace(
                    go.Bar(x=dummy_data['place'], y=dummy_data['salinity'],
                          marker_color='#0d47a1', name='Salinity'),
                    row=1, col=2
                )
                fig.add_trace(
                    go.Bar(x=dummy_data['place'], y=dummy_data['ph'],
                          marker_color='#1565c0', name='pH'),
                    row=2, col=1
                )
                fig.add_trace(
                    go.Bar(x=dummy_data['place'], y=dummy_data['dissolved_oxygen'],
                          marker_color='#42a5f5', name='DO'),
                    row=2, col=2
                )
                
                fig.update_layout(
                    showlegend=False,
                    template="plotly_dark",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    height=500,
                    title="Ocean Parameters by Location"
                )
                st.plotly_chart(fig, use_container_width=True)
                
            elif viz_type == "Box Plot":
                parameters = pd.melt(
                    dummy_data[['place', 'temperature', 'salinity', 'ph', 'dissolved_oxygen']], 
                    id_vars=['place'],
                    var_name='Parameter',
                    value_name='Value'
                )
                
                fig = px.box(
                    parameters,
                    x='Parameter',
                    y='Value',
                    color='Parameter',
                    title="Statistical Distribution of Ocean Parameters",
                    points="all",
                    color_discrete_sequence=['#1976d2', '#0d47a1', '#1565c0', '#42a5f5']
                )
                fig.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        if st.button("🔙 BACK TO MENU", use_container_width=True):
            st.session_state.stage = "menu"
            st.rerun()
    
    with col2:
        # Chat interface
        st.markdown("<div class='glass-card' style='height: 600px; overflow-y: auto;'>", 
                   unsafe_allow_html=True)
        
        # Display chat history
        for user_msg, bot_msg in st.session_state.chat_history:
            st.markdown(f'<div class="chat-bubble-user"><b>You:</b> {user_msg}</div>', 
                       unsafe_allow_html=True)
            st.markdown(f'<div class="chat-bubble-bot"><b>FLOATCHAT:</b> {bot_msg}</div>', 
                       unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Input area
        col_input, col_send = st.columns([5, 1])
        with col_input:
            query = st.text_input(
                "Ask about ocean data:",
                placeholder="e.g., 'Show me all temperatures' or 'What's the salinity in Chennai?'",
                label_visibility="collapsed"
            )
        with col_send:
            send_button = st.button("📤 Send", use_container_width=True)
        
        if send_button and query:
            q = query.lower()
            answer = "I'm not sure about that. Try asking about temperature, salinity, pH, dissolved oxygen, or coordinates!"
            
            # Enhanced query processing
            if "all places" in q or "all locations" in q or "list" in q:
                answer = f"Available locations: {', '.join(dummy_data['place'].tolist())}"
            elif "temperature" in q:
                if any(place.lower() in q for place in dummy_data['place']):
                    for place in dummy_data['place']:
                        if place.lower() in q:
                            temp = dummy_data[dummy_data['place'] == place]['temperature'].values[0]
                            answer = f"Temperature in {place}: {temp}°C"
                            break
                else:
                    answer = "Temperature data:\n" + dummy_data[['place','temperature']].to_string(index=False)
            elif "salinity" in q:
                if any(place.lower() in q for place in dummy_data['place']):
                    for place in dummy_data['place']:
                        if place.lower() in q:
                            sal = dummy_data[dummy_data['place'] == place]['salinity'].values[0]
                            answer = f"Salinity in {place}: {sal}"
                            break
                else:
                    answer = "Salinity data:\n" + dummy_data[['place','salinity']].to_string(index=False)
            elif "ph" in q:
                answer = "pH levels:\n" + dummy_data[['place','ph']].to_string(index=False)
            elif "oxygen" in q or "do" in q:
                answer = "Dissolved Oxygen:\n" + dummy_data[['place','dissolved_oxygen']].to_string(index=False)
            elif "coordinates" in q or "location" in q or "latitude" in q or "longitude" in q:
                answer = "Coordinates:\n" + dummy_data[['place','latitude','longitude']].to_string(index=False)
            elif "average" in q or "mean" in q:
                answer = f"""Average values across all locations:
- Temperature: {dummy_data['temperature'].mean():.1f}°C
- Salinity: {dummy_data['salinity'].mean():.1f}
- pH: {dummy_data['ph'].mean():.2f}
- Dissolved Oxygen: {dummy_data['dissolved_oxygen'].mean():.2f}"""
            elif "highest" in q or "maximum" in q:
                if "temperature" in q:
                    max_temp = dummy_data.loc[dummy_data['temperature'].idxmax()]
                    answer = f"Highest temperature: {max_temp['place']} with {max_temp['temperature']}°C"
                elif "salinity" in q:
                    max_sal = dummy_data.loc[dummy_data['salinity'].idxmax()]
                    answer = f"Highest salinity: {max_sal['place']} with {max_sal['salinity']}"
            elif "lowest" in q or "minimum" in q:
                if "temperature" in q:
                    min_temp = dummy_data.loc[dummy_data['temperature'].idxmin()]
                    answer = f"Lowest temperature: {min_temp['place']} with {min_temp['temperature']}°C"
            
            # Add to chat history
            st.session_state.chat_history.append((query, answer))
            st.rerun()

