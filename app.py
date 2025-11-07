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
        /* Ensure cards have a minimum height to align better */
        min-height: 280px; 
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }

    /* Hover effect for animation */
    .tool-card:hover {
        transform: translateY(-5px); /* Lift effect */
        box-shadow: 0 8px 25px rgba(255, 0, 255, 0.4); /* Glow on hover */
    }

    /* --- UI FIX: Replaced stButton CSS with a Link-Button Style --- */
    .tool-link-button {
        display: inline-block;
        text-align: center;
        margin-top: 15px; /* Add space above the button */
        background-color: #00FFFF; /* Cyan background */
        color: #0A0A10 !important; /* Dark text (important to override link default) */
        font-weight: bold;
        border-radius: 5px;
        border: none;
        padding: 10px 20px;
        transition: background-color 0.3s;
        text-decoration: none; /* Remove underline from link */
    }

    .tool-link-button:hover {
        background-color: #66FFFF; /* Lighter Cyan on hover */
        color: #0A0A10 !important;
        text-decoration: none;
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
    
    /* Ensure the tag-container doesn't add extra space if empty */
    .tag-container {
        min-height: 20px;
        margin-top: 10px;
    }

</style>
""", unsafe_allow_html=True)

# --- 2. DATA (Easily scalable) ---

# Define your tools in a list of dictionaries. This makes it easy to add more later.
TOOLS = [
    {
        "name": "SMTP Tester",
        "icon": "📧",
        "description": "A simple, powerful web app to test your SMTP server settings, authentication, and encryption protocols (SSL/TLS, STARTTLS).",
        "url": "https://sspl-smtp-tester.streamlit.app/",
        "tags": ["Utility", "Tester", "SMTP", "Python"]
    },
    {
        "name": "Guided Mail Merge Sender",
        "icon": "📨",
        "description": "A 5-step guided tool for sending bulk personalized emails. Supports CSV upload, custom variable mapping, HTML templates, and SMTP testing.",
        "url": "https://tools-spa-mail-merge.streamlit.app/",
        "tags": ["Utility", "Email", "Mail Merge", "Streamlit"]
    },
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
    
    # Use a custom HTML container for the hover effect and layout
    st.markdown(f'<div class="tool-card">', unsafe_allow_html=True)
    
    # --- Card Top Section (Info) ---
    st.markdown("<div>", unsafe_allow_html=True) # Flex container for content
    
    # Title and Icon
    st.markdown(f"### {tool['icon']} {tool['name']}")
    
    # Description
    st.write(f"*{tool['description']}*")
    
    # Tags
    tag_html = "".join([f'<span class="tag">{tag}</span>' for tag in tool['tags']])
    st.markdown(f'<div class="tag-container">{tag_html}</div>', unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True) # Close content container

    # --- Card Bottom Section (Button) ---
    # --- UI FIX: Replaced st.button with a styled HTML <a> link ---
    # This opens in a new tab (target="_blank") and is more reliable.
    button_html = f'<a href="{tool["url"]}" target="_blank" class="tool-link-button">Launch Tool 🚀</a>'
    st.markdown(button_html, unsafe_allow_html=True)
    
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
col1, col2, col3 = st.columns(3)

# Iterate through the data and place cards into columns
columns = [col1, col2, col3]
for i, tool in enumerate(TOOLS):
    with columns[i % len(columns)]:
        create_tool_card(tool)

# Placeholder for future tools to demonstrate scalability
# This logic will now only show the "Coming Soon" card if a column is empty
has_empty_column = len(TOOLS) < 3
if has_empty_column:
    with columns[len(TOOLS)]: # Place in the next available column
        st.markdown(
            """
            <div style="margin-top: 30px; padding: 20px; text-align: center; border: 1px dashed #330033; border-radius: 10px; height: 280px; display: flex; align-items: center; justify-content: center;">
                <p style='color: #8888AA;'>
                ✨ **More Tools Coming Soon!** ✨ <br>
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
