import streamlit as st
import json
import os

# Set page config
st.set_page_config(page_title="Video Event Comparison", layout="wide")

# Custom CSS for better styling
st.markdown("""
    <style>
    .section-label {
        font-weight: bold;
        color: #1f77b4;
        font-size: 14px;
        margin-bottom: 8px;
        margin-top: 10px;
    }
    .section-value {
        margin-bottom: 5px;
        padding: 5px 0px;
        line-height: 1.6;
    }
    .model-header {
        font-size: 16px;
        font-weight: 600;
        margin-bottom: 15px;
    }
    hr.section-divider {
        margin: 12px 0;
        border: none;
        border-top: 1px solid #444;
    }
    </style>
""", unsafe_allow_html=True)

# Load JSON files
@st.cache_data
def load_json_files():
    with open('gpt4o_mini_data.json', 'r') as f:
        gpt_data = json.load(f)
    
    with open('gemini_3_pro_data.json', 'r') as f:
        gemini_data = json.load(f)
    

    gpt_dict = {item['video_id']: item for item in gpt_data}
    gemini_dict = {item['video_id']: item for item in gemini_data}
    
    return gpt_dict, gemini_dict


def display_conditions(data, model_name):
    st.markdown(f'<div class="model-header">{model_name}</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-label">Objects:</div>', unsafe_allow_html=True)
    st.write(", ".join(data["objects"]))
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)
    
    # Display event caption
    st.markdown('<div class="section-label">Event Caption:</div>', unsafe_allow_html=True)
    st.write(data["event_caption"])
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)
    
    # Display preconditions
    st.markdown('<div class="section-label">Preconditions:</div>', unsafe_allow_html=True)
    for i, precond in enumerate(data['conditions']['preconditions'], 1):
        st.write(f"{i}. {precond}")
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)
    
    # Display postconditions
    st.markdown('<div class="section-label">Postconditions:</div>', unsafe_allow_html=True)
    for i, postcond in enumerate(data['conditions']['postconditions'], 1):
        st.write(f"{i}. {postcond}")


# Main app
def main():
    st.markdown("### GPT Annotations vs Gemini Annotations")
    
    try:
        # Load data
        gpt_dict, gemini_dict = load_json_files()
        
        # Get list of video IDs (from GPT data)
        video_ids = sorted(list(gpt_dict.keys()))
        
        # Dropdown to select video
        selected_video_id = st.selectbox(
            "Select Video ID:",
            video_ids,
            index=0
        )
        
        st.markdown("---")
        
        col1, col2, col3 = st.columns([1, 0.8, 1])
        
        # Left column - GPT-4o Mini
        with col1:
            if selected_video_id in gpt_dict:
                display_conditions(gpt_dict[selected_video_id], "GPT-4o Mini")
            else:
                st.error(f"No GPT-4o Mini data for video {selected_video_id}")
        
        # Middle column - Video
        with col2:
            st.markdown('<div class="model-header">Video</div>', unsafe_allow_html=True)
            video_path = f"videos/{selected_video_id}.webm"
            
            if os.path.exists(video_path):
                video_file = open(video_path, 'rb')
                video_bytes = video_file.read()
                st.video(video_bytes)
            else:
                st.error(f"Video not found: {video_path}")
                st.info("Make sure videos are in the 'videos/' folder with format: video_id.webm")
        
        # Right column - Gemini
        with col3:
            if selected_video_id in gemini_dict:
                display_conditions(gemini_dict[selected_video_id], "Gemini 3 Pro")
            else:
                st.error(f"No Gemini 3 Pro data for video {selected_video_id}")
        
    except FileNotFoundError as e:
        st.error(f"Error loading files: {e}")
        st.info("Please make sure the JSON files are in the same directory as this script.")
        st.info("Expected files: 'gpt4o_mini_data.json' and 'gemini_2_flash_data.json'")
    
    except Exception as e:
        st.error(f"An error occurred: {e}")

if __name__ == "__main__":
    main()