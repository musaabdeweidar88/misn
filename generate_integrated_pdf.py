import markdown
import os
from weasyprint import HTML, CSS

# Read the markdown file
with open('strategic_position_paper_active_crisis.md', 'r', encoding='utf-8') as f:
    md_content = f.read()

# Convert to HTML
html_content = markdown.markdown(md_content, extensions=['tables'])

# Get the absolute path for the image so WeasyPrint can find it
img_path = "file://" + os.path.abspath("infographic.png")

# Add basic styling, font (Cairo), and the image at the end
full_html = f"""
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <title>ورقة تحليل موقف استراتيجي طارئ</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;700&display=swap');
        body {{
            font-family: 'Cairo', Arial, sans-serif;
            direction: rtl;
            text-align: right;
            padding: 20px;
            color: #333;
            line-height: 1.6;
        }}
        h1, h2, h3 {{
            color: #0056b3;
        }}
        h1 {{
            border-bottom: 2px solid #0056b3;
            padding-bottom: 10px;
            font-size: 24px;
        }}
        hr {{
            border: 0;
            height: 1px;
            background: #ccc;
            margin: 20px 0;
        }}
        li {{
            margin-bottom: 10px;
        }}
        .image-container {{
            text-align: center;
            margin-top: 40px;
            page-break-before: always;
        }}
        .image-container img {{
            max-width: 100%;
            height: auto;
            border: 1px solid #ddd;
            padding: 5px;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }}
        .image-caption {{
            font-weight: bold;
            margin-top: 10px;
            color: #555;
        }}
    </style>
</head>
<body>
    {html_content}

    <div class="image-container">
        <h2>ملحق: المؤشرات الرقمية (الإنفوجرافيك)</h2>
        <img src="{img_path}" alt="Strategic Impact Analysis Infographic" />
        <p class="image-caption">الشكل 1: مسارات أسعار النفط، مؤشر سلاسل الإمداد، والتأثير على الناتج المحلي ومبيعات القناة</p>
    </div>
</body>
</html>
"""

# Save temporary HTML for debugging (optional)
with open('temp_integrated.html', 'w', encoding='utf-8') as f:
    f.write(full_html)

# Generate PDF with base_url explicitly set so images load
HTML(string=full_html, base_url=os.path.abspath(".")).write_pdf('strategic_position_paper_active_crisis.pdf')
print("Integrated PDF generated successfully.")
