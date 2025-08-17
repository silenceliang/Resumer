# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with this resume tailoring tool.

## Development Commands

### Setup and Installation
```bash
# Install in development mode
uv pip install -e .

# Setup environment variables (required for AI features)
cp .env.example .env
# Edit .env with ANTHROPIC_API_KEY

# Test CLI is working
resumer --help
```

### Core Development Workflow
```bash
# Test the streamlined workflow
resumer tailor cvs/cv.txt job_descriptions/job_description.txt
resumer export tailored_output/cv_tailored.txt --format pdf
```

### Directory Structure
```
resumer/
├── job_descriptions/    # Store job descriptions here
├── cvs/                # Store your original CV/resume files
├── tailored_output/    # Output directory for tailored CV versions (txt/yaml/json)
├── pdf_output/         # Output directory for PDF exports
└── reports/            # Directory for summary reports
```

### Claude CLI Integration Testing
The ResumeTailor integrates with Claude CLI for enhanced resume analysis:
```bash
# The tailor command automatically calls Claude CLI for deeper analysis
resumer tailor cvs/cv.txt job_descriptions/job_description.txt

# Claude CLI analysis provides:
# - More accurate match percentages
# - Strategic positioning insights  
# - Enhanced keyword optimization
# - Advanced enhancement suggestions
```

## Architecture Overview

### Core Philosophy
This is a **streamlined resume tailoring tool** focused on one workflow: text resume → tailored text resume → professional PDF. The system performs authentic skill matching and strategic enhancement without adding fake information.

### Key Components Architecture

**CLI Layer (`cli/main.py`)**
- Two core commands: `tailor` and `export`
- Rich console interface for beautiful terminal output
- Streamlined for the essential workflow only

**Services Layer** - The core business logic:
- **`JobAnalyzer`**: NLP-based job description parsing using spaCy
- **`ResumeTailor`**: The flagship service with Claude CLI integration for enhanced skill matching and resume optimization
- **`TemplateManager`**: Minimal service for converting resume data to Resume objects

**Data Models (`core/models.py`)**
- Pydantic models for structured data: `JobAnalysis`, `JobRequirement`, `Experience`, `Resume`
- Type-safe data flow throughout the system

**Export Layer (`exporters/`)**
- PDF generation via ReportLab with complete data preservation
- DOCX generation via python-docx

### Resume Processing Pipeline

1. **Text Input Parsing**: Intelligent parsing of text resume format
2. **Job Analysis**: Extracts requirements, skills, and importance rankings from job descriptions
3. **Skill Alignment**: Matches existing skills against job requirements without fabrication
4. **Claude CLI Enhancement**: Integrates Claude CLI for advanced analysis and strategic insights
5. **Strategic Enhancement**: Reorders content, optimizes summaries, enhances descriptions using Claude insights
6. **Text Generation**: Creates enhanced text resume with improved structure
7. **PDF Export**: Professional PDF generation preserving all information

### Key Data Flow

```
cvs/cv.txt → JobAnalyzer → JobAnalysis
     ↓                         ↓
ResumeTailor ← JobAnalysis + Claude CLI Analysis
     ↓
tailored_output/cv_tailored.txt → PDF Export → pdf_output/cv_tailored.pdf
                                      ↓
                               reports/cv_tailored_report.md
```

## Important Implementation Details

### Resume Authenticity Enforcement
The `ResumeTailor` class enforces authenticity through:
- **Skill Verification**: Only highlights existing skills, never adds new ones
- **Experience Enhancement**: Reframes existing experience rather than creating new content
- **Transferable Skills**: Maps related skills but doesn't claim non-existent expertise
- **Strategic Positioning**: Reorders and emphasizes content for relevance

### Text Resume Processing
- Intelligent parsing of text resume format with section detection
- Enhanced text generation with proper structure for PDF export
- Preserves all original information while improving presentation
- Handles job titles, companies, dates, and responsibilities correctly

### Claude CLI Integration
The ResumeTailor integrates with Claude CLI through the `_analyze_with_claude_cli()` method:
- Creates temporary files for resume and job data
- Executes `claude -p` with structured analysis prompts
- Parses JSON or text responses for enhanced insights
- Merges Claude's recommendations with rule-based analysis
- Provides strategic positioning advice and keyword optimization

Key integration methods:
- `_format_job_for_claude()`: Formats job analysis for Claude CLI input
- `_create_claude_analysis_prompt()`: Creates structured analysis prompts
- `_parse_claude_analysis()`: Handles JSON and text response parsing
- `_merge_claude_insights()`: Combines Claude insights with existing analysis

### Configuration
- **Environment variables (.env file)**: Primary configuration method
- **ANTHROPIC_API_KEY**: Required for AI features
- **LOG_LEVEL**: Optional logging configuration

## Development Notes

### Extending Skills Recognition
Skill patterns are defined in `ResumeTailor.extract_skills_from_text_resume()`. Add new patterns to the regex arrays for different categories (programming languages, frameworks, tools, etc.).

### Text Resume Format
The system uses a specific text format for optimal parsing:
- Job titles with dates: "Job Title | Start Date – End Date"
- Company information on separate lines
- Bullet points for responsibilities using "*" prefix
- Section headers in ALL CAPS with dashes

### PDF Export Enhancement
The PDF export preserves complete information from text resumes by:
- Proper parsing of job titles, companies, and dates
- Including all responsibility bullet points
- Professional formatting with consistent sections
- ATS-friendly layout and styling