# build.py
import os
import re

def md_to_html_text(text):
    # Convert bold **text** to <strong>text</strong>
    text = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)
    # Convert italic *text* to <em>text</em>
    text = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', text)
    return text

def parse_contact(lines):
    contacts = []
    regex = re.compile(r'^-\s*\*\*([^*]+):\*\*\s*(.*)')
    for line in lines:
        match = regex.match(line.strip())
        if match:
            contacts.append({
                'label': match.group(1).strip(),
                'value': match.group(2).strip()
            })
    return contacts

def parse_summary(lines):
    cleaned = [l.strip() for l in lines if l.strip() != '']
    paragraph = ' '.join(cleaned)
    return f"<p>{md_to_html_text(paragraph)}</p>"

def parse_tech_stack(lines):
    categories = []
    current_cat = None
    
    for line in lines:
        trimmed = line.strip()
        if trimmed.startswith('### '):
            if current_cat:
                categories.append(current_cat)
            current_cat = {
                'name': trimmed.replace('### ', '').strip(),
                'items': []
            }
        elif trimmed.startswith('- ') and current_cat:
            item_text = trimmed.replace('- ', '').strip()
            bold_match = re.match(r'^\*\*([^*]+):\*\*\s*(.*)', item_text)
            if bold_match:
                sub_label = bold_match.group(1).strip()
                values = [v.strip() for v in bold_match.group(2).split(',')]
                current_cat['items'].append({
                    'sub_label': sub_label,
                    'values': values
                })
            else:
                current_cat['items'].append(item_text)
                
    if current_cat:
        categories.append(current_cat)
    return categories

def parse_experience(lines):
    experiences = []
    current_exp = None
    
    for line in lines:
        trimmed = line.strip()
        if trimmed.startswith('### '):
            if current_exp:
                experiences.append(current_exp)
            header = trimmed.replace('### ', '').strip()
            parts = [p.strip() for p in header.split('|')]
            current_exp = {
                'title': parts[0] if len(parts) > 0 else '',
                'company': parts[1] if len(parts) > 1 else '',
                'dates': parts[2] if len(parts) > 2 else '',
                'context': '',
                'achievements': []
            }
        elif trimmed.startswith('**Context:**'):
            if current_exp:
                current_exp['context'] = trimmed.replace('**Context:**', '').strip()
        elif trimmed.startswith('- ') or trimmed.startswith('* '):
            if current_exp:
                # Remove markdown list bullet
                ach_text = trimmed[2:].strip()
                current_exp['achievements'].append(ach_text)
                
    if current_exp:
        experiences.append(current_exp)
    return experiences

def parse_education(lines):
    education = []
    for line in lines:
        trimmed = line.strip()
        if trimmed.startswith('- ') or trimmed.startswith('* '):
            text = trimmed[2:].strip()
            parts = [p.strip() for p in text.split('|')]
            if len(parts) >= 2:
                degree = parts[0].replace('**', '').strip()
                inst_with_dates = parts[1]
                date_match = re.match(r'(.*)\s*\(([^)]+)\)', inst_with_dates)
                if date_match:
                    education.append({
                        'degree': degree,
                        'institution': date_match.group(1).strip(),
                        'dates': date_match.group(2).strip()
                    })
                else:
                    education.append({
                        'degree': degree,
                        'institution': inst_with_dates,
                        'dates': ''
                    })
            else:
                education.append({
                    'degree': text.replace('**', '').strip(),
                    'institution': '',
                    'dates': ''
                })
    return education

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    portfolio_path = os.path.join(base_dir, 'portfolio.md')
    css_path = os.path.join(base_dir, 'resume.css')
    output_path = os.path.join(base_dir, 'resume.html')
    
    with open(portfolio_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    with open(css_path, 'r', encoding='utf-8') as f:
        css_content = f.read()
        
    sections = {}
    current_section = None
    current_block = []
    
    lines = content.split('\n')
    for line in lines:
        trimmed = line.strip()
        if trimmed.startswith('# '):
            sections['name'] = trimmed.replace('# ', '').replace(' - Master Portfolio', '').strip()
            continue
        if trimmed.startswith('## '):
            if current_section:
                sections[current_section] = current_block
            current_section = trimmed.replace('## ', '').strip().lower().replace(' & ', '_and_').replace(' ', '_')
            current_block = []
            continue
        if current_section:
            current_block.append(line)
            
    if current_section:
        sections[current_section] = current_block
        
    # SVG icons
    icons = {
        'email': '<svg viewBox="0 0 24 24" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path><polyline points="22,6 12,13 2,6"></polyline></svg>',
        'phone': '<svg viewBox="0 0 24 24" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"></path></svg>',
        'address': '<svg viewBox="0 0 24 24" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path><circle cx="12" cy="10" r="3"></circle></svg>',
        'default': '<svg viewBox="0 0 24 24" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><line x1="2" y1="12" x2="22" y2="12"></line><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"></path></svg>'
    }
    
    def get_icon(label):
        lower = label.lower()
        if 'email' in lower: return icons['email']
        if 'phone' in lower: return icons['phone']
        if 'address' in lower: return icons['address']
        return icons['default']
        
    contacts = parse_contact(sections.get('contact_information', []))
    summary_html = parse_summary(sections.get('professional_summary', []))
    tech_categories = parse_tech_stack(sections.get('core_competencies_and_tech_stack', []))
    experiences = parse_experience(sections.get('professional_experience', []))
    education = parse_education(sections.get('education_and_certifications', []))
    
    contact_items_html = []
    for c in contacts:
        contact_items_html.append(f"<li>{get_icon(c['label'])}<span>{c['value']}</span></li>")
    contact_html = '\n'.join(contact_items_html)
    
    tech_cats_html = []
    for cat in tech_categories:
        list_items = []
        has_strings = False
        for item in cat['items']:
            if isinstance(item, str):
                has_strings = True
                list_items.append(f'<span class="badge">{item}</span>')
            else:
                badges = ''.join([f'<span class="badge">{v}</span>' for v in item['values']])
                list_items.append(f'<div class="tech-group"><div class="tech-group-title">{item["sub_label"]}</div><div class="badge-container">{badges}</div></div>')
                
        if has_strings:
            # Group all strings at the beginning in a badge-container
            strings_html = ''.join([item for item in list_items if item.startswith('<span')])
            groups_html = ''.join([item for item in list_items if not item.startswith('<span')])
            rendered_items = f'<div class="badge-container">{strings_html}</div>{groups_html}'
        else:
            rendered_items = ''.join(list_items)
            
        tech_cats_html.append(f'<div class="tech-category"><h2>{cat["name"]}</h2>{rendered_items}</div>')
        
    tech_html = '\n'.join(tech_cats_html)
    
    exp_items_html = []
    for exp in experiences:
        ach_items_html = []
        for ach in exp['achievements']:
            ach_items_html.append(f"<li>{md_to_html_text(ach)}</li>")
        ach_html = '\n'.join(ach_items_html)
        
        context_html = f'<p class="context-text"><strong>Context:</strong> {exp["context"]}</p>' if exp['context'] else ''
        exp_items_html.append(f"""
        <div class="experience-item">
            <h3>{exp['title']} <span class="company">| {exp['company']}</span></h3>
            <div class="job-meta">{exp['dates']}</div>
            {context_html}
            <ul class="achievements-list">
                {ach_html}
            </ul>
        </div>
        """)
    experience_html = '\n'.join(exp_items_html)
    
    edu_items_html = []
    for edu in education:
        date_info = f'<div style="font-size: 0.75rem; color: var(--color-primary); font-weight: 500;">{edu["dates"]}</div>' if edu["dates"] else ''
        edu_items_html.append(f"""
        <div class="education-item">
            <div class="education-title">{edu['degree']}</div>
            <div>{edu['institution']}</div>
            {date_info}
        </div>
        """)
    education_html = '\n'.join(edu_items_html)
    
    name = sections.get('name', 'Stanislav Petrenko')
    job_title = 'Senior Android Developer'
    
    final_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{name} - CV</title>
  <style>
    {css_content}
  </style>
</head>
<body>
  <div class="resume-container">
    <!-- Sidebar Column -->
    <div class="sidebar">
      <div class="header-name">{name}</div>
      <div class="header-title">{job_title}</div>
      
      <h2>Contact</h2>
      <ul class="contact-list">
        {contact_html}
      </ul>
      
      {tech_html}
      
      <h2>Education</h2>
      {education_html}
    </div>
    
    <!-- Main Content Column -->
    <div class="main-content">
      <h2>Professional Summary</h2>
      <div class="professional-summary">
        {summary_html}
      </div>
      
      <h2>Professional Experience</h2>
      <div class="experience-timeline">
        {experience_html}
      </div>
    </div>
  </div>
</body>
</html>
"""
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(final_html)
        
    print("Successfully built resume.html using Python!")

if __name__ == '__main__':
    main()
