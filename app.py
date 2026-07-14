import streamlit as st
import PyPDF2

# --- 1. Our Core Functions (Same logic as before) ---
def extract_text_from_pdf(file_object):
    # Streamlit passes a file stream, so we read it directly
    pdf_reader = PyPDF2.PdfReader(file_object)
    extracted_text = ""
    for page in pdf_reader.pages:
        extracted_text += page.extract_text()
    return extracted_text

def calculate_match_score(resume_text, keywords_list):
    lowercase_resume = resume_text.lower()
    found_keywords = []
    missing_keywords = []
    
    for keyword in keywords_list:
        if keyword.lower() in lowercase_resume:
            found_keywords.append(keyword)
        else:
            missing_keywords.append(keyword)
            
    total_keywords = len(keywords_list)
    score = (len(found_keywords) / total_keywords) * 100 if total_keywords > 0 else 0
    return round(score, 2), found_keywords, missing_keywords

# --- 2. Streamlit Web Interface Design ---
st.title("📄 AI Resume Screener & Matcher")
st.write("Upload a resume PDF to analyze its keyword match against job requirements.")

# Sidebar for Keywords input
st.sidebar.header("Job Keywords Setup")
st.sidebar.write("Add or modify the keywords you want to scan for:")

# Default keywords list that the user can change right on the webpage!
default_keywords = "Python, SQL, Java, GMAT, Leadership, Internship, Data Analytics"
user_keywords_input = st.sidebar.text_area("Keywords (separated by commas)", default_keywords)

# Convert the comma-separated string from the user into a clean Python list
target_keywords = [kw.strip() for kw in user_keywords_input.split(",") if kw.strip()]

# File Uploader component on the main webpage
uploaded_file = st.file_uploader("Choose a Resume PDF file", type=["pdf"])

# --- 3. Run Application Logic when file is uploaded ---
if uploaded_file is not None:
    try:
        # Extract text from the uploaded file
        text = extract_text_from_pdf(uploaded_file)
        
        # Run matching logic
        match_score, matched, missing = calculate_match_score(text, target_keywords)
        
        # Display Results Beautifully
        st.subheader("📊 Screening Results")
        
        # Progress bar visually showing the match percentage
        st.progress(match_score / 100)
        st.metric(label="Overall Match Score", value=f"{match_score}%")
        
        # Display layout split into two neat columns
        col1, col2 = st.columns(2)
        
        with col1:
            st.success(f"✅ Found ({len(matched)})")
            for kw in matched:
                st.write(f"- {kw}")
                
        with col2:
            st.error(f"❌ Missing ({len(missing)})")
            for kw in missing:
                st.write(f"- {kw}")
                
    except Exception as e:
        st.error(f"An error occurred while processing the PDF: {e}")