import streamlit as st
from extractor import extract_content
from processor import analyze_data
from generator import create_downloadable_report 
import os

st.title("AI DDR Report Generator")

uploaded_inspection = st.file_uploader("Upload Inspection PDF", type=['pdf'])
uploaded_thermal = st.file_uploader("Upload Thermal PDF", type=['pdf'])

if st.button("Generate Detailed Diagnostic Report"):
    if uploaded_inspection and uploaded_thermal:
        with st.spinner("Extracting and Analyzing..."):
            if not os.path.exists("inputs"):
                os.makedirs("inputs")
                
            # Save files locally
            with open("inputs/inspection.pdf", "wb") as f:
                f.write(uploaded_inspection.getbuffer())
            with open("inputs/thermal.pdf", "wb") as f:
                f.write(uploaded_thermal.getbuffer())
            
            # Extract content
            i_text, _ = extract_content("inputs/inspection.pdf", "inspection")
            t_text, _ = extract_content("inputs/thermal.pdf", "thermal")
            
            # LLM Analysis
            final_report = analyze_data(i_text, t_text)
            
            # Display it on screen
            st.markdown(final_report)


            # Generate the file and create a download button
            report_path = create_downloadable_report(final_report)
            
            # Note: We now use "rb" (read-binary) because PDFs are binary files
            with open(report_path, "rb") as file:
                st.download_button(
                    label="Download DDR Report (PDF)",
                    data=file,
                    file_name="Final_DDR_Report.pdf",
                    mime="application/pdf"
                )
                
            st.success("DDR PDF Generated Successfully!")
            
           
    else:
        st.error("Please upload both required PDFs.")