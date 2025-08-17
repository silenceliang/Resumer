from typing import Optional
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas

from ..core.models import Resume, CoverLetter

class PDFExporter:
    """Export resumes and cover letters to PDF format."""
    
    def __init__(self, page_size=letter):
        self.page_size = page_size
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """Set up custom paragraph styles."""
        # Header style for name
        self.styles.add(ParagraphStyle(
            name='ResumeHeader',
            parent=self.styles['Title'],
            fontSize=20,
            spaceAfter=12,
            alignment=1,  # Center alignment
            textColor=colors.HexColor('#2c3e50')
        ))
        
        # Section header style
        self.styles.add(ParagraphStyle(
            name='SectionHeader',
            parent=self.styles['Heading1'],
            fontSize=14,
            spaceAfter=6,
            spaceBefore=12,
            textColor=colors.HexColor('#34495e'),
            borderWidth=1,
            borderColor=colors.HexColor('#bdc3c7'),
            borderPadding=3,
        ))
        
        # Contact info style
        self.styles.add(ParagraphStyle(
            name='ContactInfo',
            parent=self.styles['Normal'],
            fontSize=10,
            alignment=1,  # Center alignment
            spaceAfter=8
        ))
        
        # Job title style
        self.styles.add(ParagraphStyle(
            name='JobTitle',
            parent=self.styles['Normal'],
            fontSize=12,
            fontName='Helvetica-Bold',
            spaceBefore=6,
            spaceAfter=2
        ))
        
        # Company style
        self.styles.add(ParagraphStyle(
            name='Company',
            parent=self.styles['Normal'],
            fontSize=11,
            fontName='Helvetica-Oblique',
            spaceAfter=4
        ))
    
    def export_resume(self, resume: Resume, output_path: str) -> str:
        """Export resume to PDF."""
        doc = SimpleDocTemplate(
            output_path,
            pagesize=self.page_size,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=18
        )
        
        story = []
        
        # Profile section (combines header and summary)
        story.extend(self._build_profile(resume))
        
        # Experience section
        if resume.experience:
            story.extend(self._build_experience(resume.experience))
        
        # Skills section
        if resume.skills:
            story.extend(self._build_skills(resume.skills))
        
        # Education section
        if resume.education:
            story.extend(self._build_education(resume.education))
        
        # Projects section
        if resume.projects:
            story.extend(self._build_projects(resume.projects))
        
        # Certifications section
        if resume.certifications:
            story.extend(self._build_certifications(resume.certifications))
        
        # Build PDF
        doc.build(story)
        return output_path
    
    def _build_profile(self, resume: Resume) -> list:
        """Build profile section with name, contact info, and summary without big title."""
        elements = []
        
        # Name (large, bold)
        name = resume.personal_info.get('name', 'Your Name')
        elements.append(Paragraph(f"<b>{name}</b>", self.styles['ResumeHeader']))
        
        # Professional title/summary (if available, use as subtitle)
        if resume.summary:
            elements.append(Paragraph(resume.summary, self.styles['ContactInfo']))
        
        # Contact information
        contact_parts = []
        if resume.personal_info.get('email'):
            contact_parts.append(f"📧 {resume.personal_info['email']}")
        if resume.personal_info.get('phone'):
            contact_parts.append(f"📱 {resume.personal_info['phone']}")
        if resume.personal_info.get('location'):
            contact_parts.append(f"📍 {resume.personal_info['location']}")
        if resume.personal_info.get('linkedin'):
            contact_parts.append(f"LinkedIn: {resume.personal_info['linkedin']}")
        
        if contact_parts:
            contact_text = " | ".join(contact_parts)
            elements.append(Paragraph(contact_text, self.styles['ContactInfo']))
        
        elements.append(Spacer(1, 16))
        return elements
    
    def _build_experience(self, experiences) -> list:
        """Build experience section with proper formatting."""
        elements = []
        elements.append(Paragraph("PROFESSIONAL EXPERIENCE", self.styles['SectionHeader']))
        
        for i, exp in enumerate(experiences):
            # Add extra spacing before each company (except the first)
            if i > 0:
                elements.append(Spacer(1, 16))
            
            # Company name (bold, larger)
            elements.append(Paragraph(f"<b>{exp.company}</b>", self.styles['JobTitle']))
            
            # Job title and dates on same line
            date_range = f"{exp.start_date} – {exp.end_date or 'Present'}"
            title_line = f"{exp.title} | {date_range}"
            elements.append(Paragraph(title_line, self.styles['Company']))
            
            # Description bullets with proper spacing
            for desc in exp.description:
                bullet_text = f"• {desc}"
                elements.append(Paragraph(bullet_text, self.styles['Normal']))
        
        return elements
    
    def _build_skills(self, skills) -> list:
        """Build skills section."""
        elements = []
        elements.append(Paragraph("TECHNICAL SKILLS", self.styles['SectionHeader']))
        
        # Create skills table for better formatting
        skills_per_row = 3
        skills_rows = []
        for i in range(0, len(skills), skills_per_row):
            row = skills[i:i+skills_per_row]
            # Pad row if necessary
            while len(row) < skills_per_row:
                row.append('')
            skills_rows.append(row)
        
        if skills_rows:
            skills_table = Table(skills_rows, colWidths=[2*inch, 2*inch, 2*inch])
            skills_table.setStyle(TableStyle([
                ('FONTNAME', (0,0), (-1,-1), 'Helvetica'),
                ('FONTSIZE', (0,0), (-1,-1), 10),
                ('ALIGN', (0,0), (-1,-1), 'LEFT'),
                ('VALIGN', (0,0), (-1,-1), 'TOP'),
                ('TOPPADDING', (0,0), (-1,-1), 3),
                ('BOTTOMPADDING', (0,0), (-1,-1), 3),
            ]))
            elements.append(skills_table)
        
        elements.append(Spacer(1, 12))
        return elements
    
    def _build_education(self, education) -> list:
        """Build education section."""
        elements = []
        elements.append(Paragraph("EDUCATION", self.styles['SectionHeader']))
        
        for edu in education:
            # Institution name (bold)
            elements.append(Paragraph(f"<b>{edu.institution}</b>", self.styles['JobTitle']))
            
            # Degree and date
            edu_line = f"{edu.degree} | {edu.graduation_date}"
            elements.append(Paragraph(edu_line, self.styles['Company']))
            
            # GPA if provided
            if edu.gpa:
                elements.append(Paragraph(f"• Overall GPA: {edu.gpa} / 5.0", self.styles['Normal']))
            
            # Thesis or relevant courses
            if edu.thesis:
                elements.append(Paragraph(f"• Thesis: {edu.thesis}", self.styles['Normal']))
            elif edu.relevant_courses:
                courses_text = f"• Relevant Courses: {', '.join(edu.relevant_courses)}"
                elements.append(Paragraph(courses_text, self.styles['Normal']))
            
            elements.append(Spacer(1, 8))
        
        return elements
    
    def _build_projects(self, projects) -> list:
        """Build projects section."""
        elements = []
        elements.append(Paragraph("PROJECTS", self.styles['SectionHeader']))
        
        for project in projects:
            # Project name and URL
            if project.url:
                project_line = f'<b>{project.name}</b> | <a href="{project.url}" color="blue">{project.url}</a>'
            else:
                project_line = f"<b>{project.name}</b>"
            elements.append(Paragraph(project_line, self.styles['Normal']))
            
            # Description
            elements.append(Paragraph(project.description, self.styles['Normal']))
            
            # Technologies
            if project.technologies:
                tech_text = f"<b>Technologies:</b> {', '.join(project.technologies)}"
                elements.append(Paragraph(tech_text, self.styles['Normal']))
            
            # Achievements
            for achievement in project.achievements:
                bullet_text = f"• {achievement}"
                elements.append(Paragraph(bullet_text, self.styles['Normal']))
            
            elements.append(Spacer(1, 8))
        
        return elements
    
    def _build_certifications(self, certifications) -> list:
        """Build certifications section."""
        elements = []
        elements.append(Paragraph("CERTIFICATIONS", self.styles['SectionHeader']))
        
        for cert in certifications:
            bullet_text = f"• {cert}"
            elements.append(Paragraph(bullet_text, self.styles['Normal']))
        
        elements.append(Spacer(1, 12))
        return elements
    
    def export_cover_letter(self, cover_letter: CoverLetter, output_path: str) -> str:
        """Export cover letter to PDF."""
        doc = SimpleDocTemplate(
            output_path,
            pagesize=self.page_size,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=72
        )
        
        story = []
        
        # Date
        from datetime import datetime
        today = datetime.now().strftime("%B %d, %Y")
        story.append(Paragraph(today, self.styles['Normal']))
        story.append(Spacer(1, 12))
        
        # Address block
        if cover_letter.hiring_manager:
            story.append(Paragraph(cover_letter.hiring_manager, self.styles['Normal']))
        story.append(Paragraph(cover_letter.company, self.styles['Normal']))
        story.append(Spacer(1, 12))
        
        # Subject line
        subject = f"Re: {cover_letter.position} Position"
        story.append(Paragraph(subject, self.styles['Normal']))
        story.append(Spacer(1, 12))
        
        # Salutation
        salutation = f"Dear {cover_letter.hiring_manager or 'Hiring Manager'},"
        story.append(Paragraph(salutation, self.styles['Normal']))
        story.append(Spacer(1, 12))
        
        # Opening paragraph
        story.append(Paragraph(cover_letter.opening_paragraph, self.styles['Normal']))
        story.append(Spacer(1, 12))
        
        # Body paragraphs
        for paragraph in cover_letter.body_paragraphs:
            story.append(Paragraph(paragraph, self.styles['Normal']))
            story.append(Spacer(1, 12))
        
        # Closing paragraph
        story.append(Paragraph(cover_letter.closing_paragraph, self.styles['Normal']))
        story.append(Spacer(1, 12))
        
        # Signature
        story.append(Paragraph("Sincerely,", self.styles['Normal']))
        story.append(Spacer(1, 24))
        story.append(Paragraph(cover_letter.signature, self.styles['Normal']))
        
        # Build PDF
        doc.build(story)
        return output_path