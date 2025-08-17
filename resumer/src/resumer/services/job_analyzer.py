import re
import yaml
from typing import List, Dict, Any
from pathlib import Path

from ..core.models import JobAnalysis, JobRequirement

class JobAnalyzer:
    """Analyzes job descriptions to extract requirements and keywords."""
    
    def __init__(self):
        self.technical_skills = self._load_skill_database()
        self.soft_skills = [
            'communication', 'leadership', 'teamwork', 'problem-solving',
            'analytical', 'creative', 'adaptable', 'organized', 'detail-oriented'
        ]
    
    def _load_skill_database(self) -> Dict[str, List[str]]:
        """Load technical skills database by category."""
        return {
            'programming': [
                'python', 'java', 'javascript', 'typescript', 'c++', 'c#', 'go', 'rust',
                'swift', 'kotlin', 'php', 'ruby', 'scala', 'r', 'matlab'
            ],
            'web': [
                'react', 'vue', 'angular', 'node.js', 'express', 'django', 'flask',
                'spring', 'asp.net', 'html', 'css', 'sass', 'webpack', 'babel'
            ],
            'data': [
                'sql', 'postgresql', 'mysql', 'mongodb', 'redis', 'elasticsearch',
                'pandas', 'numpy', 'scikit-learn', 'tensorflow', 'pytorch', 'spark'
            ],
            'cloud': [
                'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'terraform',
                'jenkins', 'gitlab', 'github actions', 'circleci'
            ],
            'mobile': [
                'ios', 'android', 'react native', 'flutter', 'xamarin', 'ionic'
            ]
        }
    
    def analyze_job_description(self, text: str) -> JobAnalysis:
        """Analyze job description text and extract structured information."""
        text_lower = text.lower()
        
        # Extract basic information
        title = self._extract_job_title(text)
        company = self._extract_company_name(text)
        location = self._extract_location(text)
        experience_level = self._determine_experience_level(text_lower)
        
        # Extract requirements
        requirements = self._extract_requirements(text_lower)
        keywords = self._extract_keywords(text_lower)
        
        # Determine industry
        industry = self._determine_industry(text_lower)
        
        # Check remote friendliness
        remote_friendly = self._is_remote_friendly(text_lower)
        
        return JobAnalysis(
            title=title,
            company=company,
            requirements=requirements,
            keywords=keywords,
            experience_level=experience_level,
            industry=industry,
            location=location,
            remote_friendly=remote_friendly
        )
    
    def _extract_job_title(self, text: str) -> str:
        """Extract job title from job description."""
        # Look for common patterns
        title_patterns = [
            r'job title[:\s]+([^\n]+)',
            r'position[:\s]+([^\n]+)',
            r'role[:\s]+([^\n]+)',
        ]
        
        for pattern in title_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        # Fallback: return first line if it looks like a title
        first_line = text.split('\n')[0].strip()
        if len(first_line) < 100:  # Reasonable title length
            return first_line
        
        return "Unknown Position"
    
    def _extract_company_name(self, text: str) -> str:
        """Extract company name from job description."""
        company_patterns = [
            r'company[:\s]+([^\n]+)',
            r'organization[:\s]+([^\n]+)',
            r'employer[:\s]+([^\n]+)',
        ]
        
        for pattern in company_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        return "Unknown Company"
    
    def _extract_location(self, text: str) -> str:
        """Extract location from job description."""
        location_patterns = [
            r'location[:\s]+([^\n]+)',
            r'based in[:\s]+([^\n]+)',
            r'office[:\s]+([^\n]+)',
        ]
        
        for pattern in location_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        return "Location not specified"
    
    def _determine_experience_level(self, text: str) -> str:
        """Determine experience level from job description."""
        if any(term in text for term in ['entry level', 'junior', 'new grad', '0-2 years']):
            return 'entry'
        elif any(term in text for term in ['senior', 'lead', 'principal', '5+ years', '7+ years']):
            return 'senior'
        elif any(term in text for term in ['director', 'manager', 'executive', '10+ years']):
            return 'executive'
        else:
            return 'mid'
    
    def _extract_requirements(self, text: str) -> List[JobRequirement]:
        """Extract job requirements with importance scores."""
        requirements = []
        
        # Extract technical skills
        for category, skills in self.technical_skills.items():
            for skill in skills:
                if skill in text:
                    importance = self._calculate_importance(skill, text)
                    requirements.append(JobRequirement(
                        skill=skill,
                        importance=importance,
                        category='technical'
                    ))
        
        # Extract soft skills
        for skill in self.soft_skills:
            if skill in text:
                importance = self._calculate_importance(skill, text)
                requirements.append(JobRequirement(
                    skill=skill,
                    importance=importance,
                    category='soft'
                ))
        
        # Extract experience requirements
        experience_patterns = [
            r'(\d+)\s*\+?\s*years?\s+(?:of\s+)?experience',
            r'(\d+)\s*\+?\s*years?\s+(?:of\s+)?(?:relevant\s+)?experience',
        ]
        
        for pattern in experience_patterns:
            matches = re.findall(pattern, text)
            for match in matches:
                requirements.append(JobRequirement(
                    skill=f"{match} years experience",
                    importance=0.9,
                    category='experience'
                ))
        
        return sorted(requirements, key=lambda x: x.importance, reverse=True)
    
    def _calculate_importance(self, skill: str, text: str) -> float:
        """Calculate importance of a skill based on frequency and context."""
        count = text.count(skill.lower())
        
        # Base importance on frequency
        importance = min(count * 0.2, 1.0)
        
        # Boost importance if in requirements section
        if 'requirements' in text or 'qualifications' in text:
            req_section = text[text.find('requirements'):text.find('requirements') + 500]
            if skill in req_section:
                importance = min(importance + 0.3, 1.0)
        
        # Boost if marked as required
        if any(phrase in text for phrase in [f'required {skill}', f'{skill} required']):
            importance = min(importance + 0.4, 1.0)
        
        return importance
    
    def _extract_keywords(self, text: str) -> List[str]:
        """Extract relevant keywords from job description."""
        # This is a simplified version - in production, you'd use more sophisticated NLP
        words = re.findall(r'\b[a-zA-Z]{3,}\b', text)
        
        # Filter out common words
        stop_words = {
            'the', 'and', 'for', 'are', 'but', 'not', 'you', 'all', 'can', 'had', 'her',
            'was', 'one', 'our', 'out', 'day', 'get', 'has', 'him', 'his', 'how', 'its',
            'may', 'new', 'now', 'old', 'see', 'two', 'who', 'boy', 'did', 'way', 'use'
        }
        
        keywords = [word.lower() for word in words if word.lower() not in stop_words]
        
        # Return most frequent keywords
        from collections import Counter
        word_counts = Counter(keywords)
        return [word for word, count in word_counts.most_common(20)]
    
    def _determine_industry(self, text: str) -> str:
        """Determine industry based on job description content."""
        industry_keywords = {
            'technology': ['software', 'tech', 'programming', 'developer', 'engineer'],
            'finance': ['finance', 'banking', 'investment', 'trading', 'fintech'],
            'healthcare': ['healthcare', 'medical', 'hospital', 'clinical', 'pharma'],
            'education': ['education', 'teaching', 'academic', 'university', 'school'],
            'retail': ['retail', 'ecommerce', 'sales', 'customer', 'merchandise']
        }
        
        for industry, keywords in industry_keywords.items():
            if any(keyword in text for keyword in keywords):
                return industry
        
        return 'general'
    
    def _is_remote_friendly(self, text: str) -> bool:
        """Check if job supports remote work."""
        remote_indicators = [
            'remote', 'work from home', 'distributed', 'telecommute',
            'virtual', 'anywhere', 'location independent'
        ]
        return any(indicator in text for indicator in remote_indicators)