import markdown
from weasyprint import HTML, CSS

# Read the markdown file
with open('strategic_position_paper_active_crisis.md', 'r', encoding='utf-8') as f:
    md_content = f.read()

# Convert to HTML
html_content = markdown.markdown(md_content, extensions=['tables'])

# Add some basic styling and a specific font that supports Arabic (like Amiri or just a generic sans-serif with RTL direction)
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
    </style>
</head>
<body>
    {html_content}
</body>
</html>
"""

# Save temporary HTML (optional but good for debugging)
with open('temp.html', 'w', encoding='utf-8') as f:
    f.write(full_html)

# Generate PDF
HTML(string=full_html).write_pdf('strategic_position_paper_active_crisis.pdf')
print("PDF generated successfully.")
