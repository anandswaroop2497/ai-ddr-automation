import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

# Configure the API key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def get_working_model():
    # Defensive Programming: Auto-discover an available model
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"Auto-selected model: {m.name}") # This will print in your VS Code terminal
            return m.name
            
    raise Exception("No supported models found for this API key.")

def analyze_data(inspection_text, thermal_text):
    try:
       
        safe_model_name = get_working_model()
        model = genai.GenerativeModel(safe_model_name)
        
        prompt = f"""
        You are a building diagnostic expert. Your goal is to convert technical inspection data 
        into a structured, client-ready Detailed Diagnostic Report (DDR).
        
        Extract relevant observations from these inputs:
        INSPECTION REPORT: {inspection_text}
        THERMAL DATA: {thermal_text}
        
        Format the report with these 7 exact sections:
        1. Property Issue Summary: (Overall health overview)
        2. Area-wise Observations: (Group findings by room, including Photo IDs)
        3. Probable Root Cause: (e.g., capillary action or joint leakage)
        4. Severity Assessment: (High/Moderate/Low with reasoning)
        5. Recommended Actions: (Technical therapies)
        6. Additional Notes: (Any extra observations) 
        7. Missing or Unclear Information: (Explicitly list any "Not Available" items)
        
        Rules: 
        - Use simple, client-friendly language and avoid technical jargon.
        - Do not invent facts not present in the documents[cite: 5]. 
        - If information conflicts between the inspection and thermal data, you must explicitly mention the conflict[cite: 5].
        - If an expected image is missing, mention "Image Not Available"[cite: 5].
        """
        
        response = model.generate_content(prompt)
        return response.text
        
    except Exception as e:
        return f"Error connecting to Gemini API: {str(e)}"