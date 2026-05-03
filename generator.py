import os
import re
import markdown
import glob
from xhtml2pdf import pisa

def fetch_resources(uri, rel):
    path = os.path.abspath(uri)
    return path.replace('\\', '/')


def create_downloadable_report(report_content):
    if not os.path.exists("outputs"):
        os.makedirs("outputs")
        
    pdf_path = "outputs/DDR_Report.pdf"
    
    raw_html = markdown.markdown(report_content)
    
    assets_dir = os.path.abspath("assets/inspection")
    
    def replace_with_img(match):
        photo_num = match.group(1)
        search_pattern = os.path.join(assets_dir, f"photo_{photo_num}.*")
        matching_files = glob.glob(search_pattern)
        
        if matching_files:
            img_path = matching_files[0].replace('\\', '/')
            return f'<br><img src="{img_path}" width="300" style="border:1px solid #ccc; margin:10px 0;"><br>'
            
        return f'<br><i style="color:red;">[Image Not Available: {match.group(0)}]</i><br>'

    processed_html = re.sub(r'(?:Photo|Image)\s*:?\s*(\d+)', replace_with_img, raw_html, flags=re.IGNORECASE)

    styled_html = f"""
    <html>
    <head>
        <style>
            body {{ font-family: Helvetica, Arial, sans-serif; font-size: 13px; color: #333; line-height: 1.6; }}
            h1 {{ color: #2C3E50; font-size: 22px; border-bottom: 2px solid #3498DB; padding-bottom: 5px; }}
            h2 {{ color: #2980B9; font-size: 18px; margin-top: 20px; }}
            h3 {{ color: #34495E; font-size: 14px; }}
            p {{ margin-bottom: 10px; }}
        </style>
    </head>
    <body>
        <h1>Detailed Diagnostic Report (DDR)</h1>
        {processed_html}
    </body>
    </html>
    """
    
    with open(pdf_path, "w+b") as pdf_file:
        pisa_status = pisa.CreatePDF(
            src=styled_html, 
            dest=pdf_file,
            link_callback=fetch_resources
        )
        
    if pisa_status.err:
        raise Exception("Error creating PDF")
        
    return pdf_path