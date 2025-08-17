from typing import Dict, Any

from ..core.models import Resume, Experience, Education, Project

class TemplateManager:
    """Converts resume data to Resume objects."""
    
    def _template_to_resume(self, template_data: Dict[str, Any]) -> Resume:
        """Convert template data to Resume object."""
        # Convert experience entries
        experience_list = []
        for exp_data in template_data.get('experience', []):
            # Handle both standard format and text-parsed format
            title = exp_data.get('title', '')
            company = exp_data.get('company', '')
            
            # For text-parsed resumes, extract title and company from mixed fields
            if not title and company and '|' not in company:
                # If company field contains job title (from text parsing issue)
                if any(word in company.lower() for word in ['engineer', 'scientist', 'analyst', 'manager', 'developer']):
                    title = company
                    company = ''
            
            # Handle case where title is empty but company has data
            if not title and not company:
                continue  # Skip empty entries
            
            # Get description from either description or responsibilities
            description_list = exp_data.get('description', [])
            responsibilities = exp_data.get('responsibilities', [])
            
            if not description_list and responsibilities:
                description_list = responsibilities
            elif isinstance(description_list, str):
                description_list = [description_list]
            
            # Ensure we have at least some description
            if not description_list:
                description_list = ['Experience details not specified']
            
            # Clean up start/end dates
            start_date = exp_data.get('start_date', '').strip()
            end_date = exp_data.get('end_date', '').strip()
            
            # Handle "Present" case
            if end_date.lower() == 'present':
                end_date = 'Present'
            
            experience_list.append(Experience(
                title=title or 'Position',
                company=company or 'Company',
                start_date=start_date,
                end_date=end_date,
                description=description_list,
                skills=exp_data.get('skills', []),
                achievements=exp_data.get('achievements', [])
            ))
        
        # Convert education entries
        education_list = []
        for edu_data in template_data.get('education', []):
            education_list.append(Education(
                degree=edu_data.get('degree', ''),
                institution=edu_data.get('institution', ''),
                graduation_date=edu_data.get('graduation_date', ''),
                gpa=edu_data.get('gpa'),
                relevant_courses=edu_data.get('relevant_courses', []),
                thesis=edu_data.get('thesis')
            ))
        
        # Convert project entries
        projects_list = []
        for proj_data in template_data.get('projects', []):
            projects_list.append(Project(
                name=proj_data.get('name', ''),
                description=proj_data.get('description', ''),
                technologies=proj_data.get('technologies', []),
                url=proj_data.get('url'),
                achievements=proj_data.get('achievements', [])
            ))
        
        # Flatten skills if they're organized by category
        skills_data = template_data.get('skills', [])
        if isinstance(skills_data, dict):
            # Skills are categorized, flatten them
            all_skills = []
            for category_skills in skills_data.values():
                if isinstance(category_skills, list):
                    all_skills.extend(category_skills)
            skills_list = all_skills
        else:
            skills_list = skills_data if isinstance(skills_data, list) else []
        
        return Resume(
            personal_info=template_data.get('personal_info', {}),
            summary=template_data.get('summary', ''),
            experience=experience_list,
            education=education_list,
            skills=skills_list,
            projects=projects_list,
            certifications=template_data.get('certifications', []),
            languages=template_data.get('languages', [])
        )