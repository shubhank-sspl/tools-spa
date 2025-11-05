import streamlit as st
from urllib.parse import quote
import time # Used for the subtle animation effect

# --- 1. CONFIGURATION AND STYLING (Sci-Fi / Dark Theme) ---

st.set_page_config(
    page_title="My Dev Tools Portfolio",
    page_icon="🛠️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for a Tech/Sci-Fi look, subtle animation, and modern buttons
st.markdown("""
<style>
    /* Global Background and Text Color for Dark Mode */
    .stApp {
        background-color: #0A0A10; /* Very Dark Blue/Black */
        color: #E0E0FF; /* Light Lavender/Blue for text */
    }

    /* Main Header Styling */
    h1 {
        font-family: 'Space Mono', monospace; /* Use a techy font (Streamlit default supports some) */
        color: #00FFFF; /* Cyan/Aqua Accent */
        text-shadow: 0 0 10px #00FFFF, 0 0 20px #00FFFF; /* Neon Glow Effect */
        letter-spacing: 2px;
        text-transform: uppercase;
        padding-bottom: 0.5rem;
    }
    
    /* Subheader/Section Title Styling */
    h2 {
        color: #FF00FF; /* Magenta/Fuchsia Accent */
        border-bottom: 2px solid #330033;
        padding-bottom: 5px;
        margin-top: 2rem;
    }

    /* Tool Card Container Styling */
    .tool-card {
        background-color: #1A1A2E; /* Slightly Lighter Dark Blue for cards */
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 20px;
        border: 1px solid #330033; /* Subtle border */
        transition: transform 0.3s ease-in-out, box-shadow 0.3s ease-in-out;
    }

    /* Hover effect for animation */
    .tool-card:hover {
        transform: translateY(-5px); /* Lift effect */
        box-shadow: 0 8px 25px rgba(255, 0, 255, 0.4); /* Glow on hover */
    }

    /* Button Styling */
    .stButton>button {
        background-color: #00FFFF; /* Cyan background */
        color: #0A0A10; /* Dark text */
        font-weight: bold;
        border-radius: 5px;
        border: none;
        padding: 10px 20px;
        transition: background-color 0.3s;
    }

    .stButton>button:hover {
        background-color: #66FFFF; /* Lighter Cyan on hover */
        color: #0A0A10;
    }
    
    /* Tags Styling */
    .tag {
        display: inline-block;
        background-color: #330033; /* Darker background for tags */
        color: #FF66FF; /* Pink/Magenta text for tags */
        padding: 4px 10px;
        border-radius: 5px;
        font-size: 0.8em;
        margin-right: 5px;
        margin-top: 5px;
    }

</style>
""", unsafe_allow_html=True)

# --- 2. DATA (Easily scalable) ---

# Define your tools in a list of dictionaries. This makes it easy to add more later.
TOOLS = [
    {
        "name": "SMTP Tester",
        "icon": "📧",
        "description": "A simple, powerful, single-page web application built with Streamlit and Python's smtplib library to test your SMTP server settings, authentication, and encryption protocols (SSL/TLS, STARTTLS).",
        "url": "https://sspl-smtp-tester.streamlit.app/",
        "tags": ["Utility", "Tester", "SMTP", "Python"]
    },
    # Future Tool 2 Placeholder
    # {
    #     "name": "Tool Name 2",
    #     "icon": "🤖",
    #     "description": "Description of Tool 2...",
    #     "url": "https://link-to-tool-2.com/",
    #     "tags": ["AI", "Data", "Analysis"]
    # },
    # Future Tool 3 Placeholder
    # {
    #     "name": "Tool Name 3",
    #     "icon": "📊",
    #     "description": "Description of Tool 3...",
    #     "url": "https://link-to-tool-3.com/",
    #     "tags": ["Visualization", "Frontend"]
    # },
]

# --- 3. HELPER FUNCTIONS ---

def create_tool_card(tool):
    """Generates the Streamlit elements for a single tool card."""
    
    # Use a custom HTML container for the hover effect
    st.markdown(f'<div class="tool-card">', unsafe_allow_html=True)

    # Title and Icon
    st.markdown(f"### {tool['icon']} {tool['name']}")
    
    # Description
    st.write(f"*{tool['description']}*")
    
    # Tags
    tag_html = "".join([f'<span class="tag">{tag}</span>' for tag in tool['tags']])
    st.markdown(tag_html, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True) # Spacer

    # Redirect Button
    # Streamlit buttons are best used with st.button() for interaction
    if st.button(f"Launch {tool['name']}", key=f"btn_{tool['name']}"):
        st.toast(f"Redirecting to {tool['name']}...", icon='🚀')
        time.sleep(0.5) # Slight pause for the toast to show
        # JavaScript redirection requires markdown link or component, 
        # but for simple deployment, we'll use a standard markdown link inside the button logic
        st.markdown(f'<meta http-equiv="refresh" content="0; url={tool["url"]}">', unsafe_allow_html=True)
        # Note: Streamlit buttons are designed for internal app state changes. 
        # For a true external redirect, a direct HTML/markdown link is often cleaner for tool links.
        # We will use a link styled like a button below the description for simplicity and reliability.
        pass

    # The more reliable way to link out without a full page refresh and Python logic:
    st.markdown(f'[**Go to Tool**]({tool["url"]})', unsafe_allow_html=True)
    
    st.markdown(f'</div>', unsafe_allow_html=True) # Close the custom HTML container


# --- 4. APP LAYOUT ---

# Header Section (Sci-Fi Mood)
st.markdown("<h1>PROJECTS & UTILITIES HUB</h1>", unsafe_allow_html=True)
st.markdown(
    """
    <p style='font-size: 1.1em; color: #AAAAFF;'>
    Welcome to my Tech & Dev utility showcase. 
    A collection of simple, powerful web tools built for specific tasks. 
    Click any card to launch the application.
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown("---")


# Tools Section
st.markdown("<h2>🛠️ My Created Tools</h2>", unsafe_allow_html=True)

# Use columns for a grid layout, which is better for multiple tools
# Since you have 1 tool now, it will take the full space, but this scales easily
col1, col2, col3 = st.columns(3)

# Iterate through the data and place cards into columns
columns = [col1, col2, col3]
for i, tool in enumerate(TOOLS):
    with columns[i % len(columns)]:
        create_tool_card(tool)

# Placeholder for future tools to demonstrate scalability
if len(TOOLS) < 3:
    st.markdown(
        """
        <div style="margin-top: 30px; padding: 20px; text-align: center; border: 1px dashed #330033; border-radius: 10px;">
            <p style='color: #8888AA;'>
            ✨ **More Tools Coming Soon!** ✨ <br>
            The layout is ready to seamlessly accommodate new utilities.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("---")

# Footer/Contact
st.markdown(
    """
    <div style="text-align: center; padding-top: 20px;">
        <p style='color: #6666AA; font-size: 0.9em;'>
        Built with Streamlit and Python. | Feedback & Suggestions Welcome.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
