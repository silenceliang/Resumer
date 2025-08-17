from typing import Optional
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.shared import OxmlElement, qn

from ..core.models import Resume, CoverLetter

class DOCXExporter:
    """Export resumes and cover letters to DOCX format."""
    
    def __init__(self):
        self.doc = None
    
    def export_resume(self, resume: Resume, output_path: str) -> str:
        """Export resume to DOCX."""
        self.doc = Document()
        self._setup_styles()
        
        # Header with name and contact info
        self._add_header(resume)
        
        # Professional summary
        if resume.summary:
            self._add_summary(resume.summary)
        
        # Experience section
        if resume.experience:
            self._add_experience(resume.experience)
        
        # Skills section
        if resume.skills:
            self._add_skills(resume.skills)
        
        # Education section
        if resume.education:
            self._add_education(resume.education)
        
        # Projects section
        if resume.projects:
            self._add_projects(resume.projects)
        
        # Certifications section
        if resume.certifications:
            self._add_certifications(resume.certifications)
        
        # Save document
        self.doc.save(output_path)
        return output_path
    
    def _setup_styles(self):
        """Set up custom styles for the document."""
        styles = self.doc.styles
        
        # Name/Header style
        if 'Resume Header' not in [s.name for s in styles]:
            header_style = styles.add_style('Resume Header', WD_STYLE_TYPE.PARAGRAPH)
            header_style.font.name = 'Calibri'
            header_style.font.size = Pt(20)
            header_style.font.bold = True
            header_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            header_style.paragraph_format.space_after = Pt(6)
        
        # Contact info style
        if 'Contact Info' not in [s.name for s in styles]:
            contact_style = styles.add_style('Contact Info', WD_STYLE_TYPE.PARAGRAPH)
            contact_style.font.name = 'Calibri'
            contact_style.font.size = Pt(11)
            contact_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            contact_style.paragraph_format.space_after = Pt(12)
        
        # Section header style
        if 'Section Header' not in [s.name for s in styles]:
            section_style = styles.add_style('Section Header', WD_STYLE_TYPE.PARAGRAPH)
            section_style.font.name = 'Calibri'
            section_style.font.size = Pt(14)
            section_style.font.bold = True
            section_style.font.color.rgb = None  # Default color
            section_style.paragraph_format.space_before = Pt(12)
            section_style.paragraph_format.space_after = Pt(6)
            
            # Add bottom border
            self._add_bottom_border(section_style)
        
        # Job title style
        if 'Job Title' not in [s.name for s in styles]:
            job_style = styles.add_style('Job Title', WD_STYLE_TYPE.PARAGRAPH)
            job_style.font.name = 'Calibri'
            job_style.font.size = Pt(12)
            job_style.font.bold = True
            job_style.paragraph_format.space_before = Pt(6)
            job_style.paragraph_format.space_after = Pt(2)
        
        # Company style
        if 'Company' not in [s.name for s in styles]:
            company_style = styles.add_style('Company', WD_STYLE_TYPE.PARAGRAPH)
            company_style.font.name = 'Calibri'
            company_style.font.size = Pt(11)
            company_style.font.italic = True
            company_style.paragraph_format.space_after = Pt(4)
    
    def _add_bottom_border(self, style):
        """Add bottom border to a paragraph style."""
        try:
            # This is a complex operation in python-docx
            # For simplicity, we'll skip the border for now
            pass
        except Exception:
            pass
    
    def _add_header(self, resume: Resume):
        """Add header with name and contact information."""
        # Name
        name = resume.personal_info.get('name', 'Your Name')
        name_para = self.doc.add_paragraph(name, 'Resume Header')
        
        # Contact information
        contact_parts = []
        if resume.personal_info.get('email'):
            contact_parts.append(resume.personal_info['email'])
        if resume.personal_info.get('phone'):
            contact_parts.append(resume.personal_info['phone'])
        if resume.personal_info.get('location'):
            contact_parts.append(resume.personal_info['location'])
        if resume.personal_info.get('linkedin'):
            contact_parts.append(f"LinkedIn: {resume.personal_info['linkedin']}")
        if resume.personal_info.get('github'):
            contact_parts.append(f"GitHub: {resume.personal_info['github']}")
        
        if contact_parts:
            contact_text = " | ".join(contact_parts)
            self.doc.add_paragraph(contact_text, 'Contact Info')
    
    def _add_summary(self, summary: str):
        """Add professional summary section."""
        self.doc.add_paragraph("PROFESSIONAL SUMMARY", 'Section Header')
        self.doc.add_paragraph(summary)
    
    def _add_experience(self, experiences):
        """Add experience section."""
        self.doc.add_paragraph("EXPERIENCE", 'Section Header')
        
        for exp in experiences:
            # Job title and dates
            date_range = f"{exp.start_date} - {exp.end_date or 'Present'}"
            title_line = f"{exp.title} | {date_range}"
            self.doc.add_paragraph(title_line, 'Job Title')
            
            # Company
            self.doc.add_paragraph(exp.company, 'Company')
            
            # Description bullets
            for desc in exp.description:
                para = self.doc.add_paragraph()
                para.style = 'List Bullet'
                para.add_run(desc)
            
            # Skills used (if any)
            if exp.skills:
                skills_para = self.doc.add_paragraph()
                skills_para.add_run("Technologies: ").bold = True
                skills_para.add_run(", ".join(exp.skills))
            
            # Add space between experiences
            self.doc.add_paragraph()
    
    def _add_skills(self, skills):
        """Add skills section."""
        self.doc.add_paragraph("TECHNICAL SKILLS", 'Section Header')
        
        # Create a table for better skill organization
        table = self.doc.add_table(rows=1, cols=3)
        table.style = 'Table Grid'
        
        # Fill table with skills
        skills_per_cell = len(skills) // 3 + 1
        for i, skill in enumerate(skills):
            col = i // skills_per_cell
            if col >= 3:
                col = 2  # Overflow to last column
            
            row_idx = i % skills_per_cell
            if row_idx == 0 and i > 0:
                # Add new row if needed
                if col == 0:
                    table.add_row()
            
            current_row = len(table.rows) - 1
            cell = table.cell(current_row, col)
            if cell.text:
                cell.text += f"\n{skill}"
            else:
                cell.text = skill
        
        self.doc.add_paragraph()
    
    def _add_education(self, education):
        """Add education section."""
        self.doc.add_paragraph("EDUCATION", 'Section Header')
        
        for edu in education:
            # Degree and date
            edu_line = f"{edu.degree} | {edu.graduation_date}"
            self.doc.add_paragraph(edu_line, 'Job Title')
            
            # Institution
            self.doc.add_paragraph(edu.institution, 'Company')
            
            # GPA if provided
            if edu.gpa:
                gpa_para = self.doc.add_paragraph()
                gpa_para.add_run("GPA: ").bold = True
                gpa_para.add_run(str(edu.gpa))
            
            # Relevant courses
            if edu.relevant_courses:
                courses_para = self.doc.add_paragraph()
                courses_para.add_run("Relevant Courses: ").bold = True
                courses_para.add_run(", ".join(edu.relevant_courses))
            
            self.doc.add_paragraph()
    
    def _add_projects(self, projects):
        """Add projects section."""
        self.doc.add_paragraph("PROJECTS", 'Section Header')
        
        for project in projects:
            # Project name
            project_para = self.doc.add_paragraph()
            project_para.add_run(project.name).bold = True
            if project.url:
                project_para.add_run(f" | {project.url}")
            
            # Description
            self.doc.add_paragraph(project.description)
            
            # Technologies
            if project.technologies:
                tech_para = self.doc.add_paragraph()
                tech_para.add_run("Technologies: ").bold = True
                tech_para.add_run(", ".join(project.technologies))
            
            # Achievements
            for achievement in project.achievements:
                para = self.doc.add_paragraph()
                para.style = 'List Bullet'
                para.add_run(achievement)
            
            self.doc.add_paragraph()
    
    def _add_certifications(self, certifications):
        """Add certifications section."""
        self.doc.add_paragraph("CERTIFICATIONS", 'Section Header')
        
        for cert in certifications:
            para = self.doc.add_paragraph()
            para.style = 'List Bullet'
            para.add_run(cert)
    
    def export_cover_letter(self, cover_letter: CoverLetter, output_path: str) -> str:
        """Export cover letter to DOCX."""
        self.doc = Document()
        
        # Date
        from datetime import datetime
        today = datetime.now().strftime("%B %d, %Y")
        self.doc.add_paragraph(today)
        self.doc.add_paragraph()
        
        # Address block
        if cover_letter.hiring_manager:
            self.doc.add_paragraph(cover_letter.hiring_manager)
        self.doc.add_paragraph(cover_letter.company)
        self.doc.add_paragraph()
        
        # Subject line
        subject = f"Re: {cover_letter.position} Position"
        subject_para = self.doc.add_paragraph(subject)
        subject_para.runs[0].bold = True
        self.doc.add_paragraph()
        
        # Salutation
        salutation = f"Dear {cover_letter.hiring_manager or 'Hiring Manager'},"
        self.doc.add_paragraph(salutation)
        self.doc.add_paragraph()
        
        # Opening paragraph
        self.doc.add_paragraph(cover_letter.opening_paragraph)
        self.doc.add_paragraph()
        
        # Body paragraphs
        for paragraph in cover_letter.body_paragraphs:
            self.doc.add_paragraph(paragraph)
            self.doc.add_paragraph()
        
        # Closing paragraph
        self.doc.add_paragraph(cover_letter.closing_paragraph)
        self.doc.add_paragraph()
        
        # Signature
        self.doc.add_paragraph("Sincerely,")
        self.doc.add_paragraph()
        self.doc.add_paragraph()
        self.doc.add_paragraph(cover_letter.signature)
        
        # Save document
        self.doc.save(output_path)
        return output_path