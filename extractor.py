import fitz  # PyMuPDF
import os

def extract_content(pdf_path, category):
    doc = fitz.open(pdf_path)
    text = ""
    image_paths = []
    
    output_dir = f"assets/{category}"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # We will use this to name files cleanly like "photo_1.jpg", "photo_2.jpg"
    valid_photo_counter = 1 

    for page_num in range(len(doc)):
        page = doc[page_num]
        text += page.get_text()
        
        # Extract images from PDF
        for img_index, img in enumerate(page.get_images(full=True)):
            xref = img[0]
            base_image = doc.extract_image(xref)
            image_bytes = base_image["image"]
            
            
            if len(image_bytes) > 15000: 
                img_ext = base_image["ext"]
                # Save with a clean, easy-to-find name
                filename = f"photo_{valid_photo_counter}.{img_ext}"
                filepath = os.path.join(output_dir, filename)
                
                with open(filepath, "wb") as f:
                    f.write(image_bytes)
                image_paths.append(filepath)
                
                valid_photo_counter += 1
                
    return text, image_paths