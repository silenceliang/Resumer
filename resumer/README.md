# Resumer - AI-Powered Resume Tailoring Tool

An intelligent command-line tool that tailors your text resume to specific job descriptions and exports to PDF **without adding fake skills**.

## ✨ Core Workflow

### 🎯 **Resume Tailoring** 
- **Authentic customization**: Modifies your existing resume to highlight relevant skills without adding fake ones
- **Claude CLI integration**: Uses Claude Code CLI for advanced analysis and strategic insights
- **Smart skill matching**: Identifies direct matches and transferable skills
- **Enhanced content**: Reorders skills and optimizes descriptions based on job requirements

### 📤 **PDF Export**
- **Complete data preservation**: All information from text resume included in PDF
- **Professional formatting**: Clean, ATS-friendly layout
- **Direct conversion**: From tailored text resume to polished PDF

## Installation

1. Clone and setup:
   ```bash
   git clone <repository-url>
   cd resumer
   ```

2. Install with uv:
   ```bash
   uv sync
   ```

3. Install in development mode:
   ```bash
   uv pip install -e .
   ```

4. Setup environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

## 📁 Directory Structure

Organize your files using this recommended structure:

```
resumer/
├── job_descriptions/    # Store job descriptions here
├── cvs/                # Store your original CV/resume files
├── tailored_output/    # Output directory for tailored CV versions (txt/yaml/json)
├── pdf_output/         # Output directory for PDF exports
└── reports/            # Directory for summary reports
```

## 🚀 Quick Start

### **Two-Step Workflow**

1. **Tailor your resume to the job**:
   ```bash
   resumer tailor cvs/cv.txt job_descriptions/job_description.txt
   # Output: tailored_output/cv_tailored.txt + reports/cv_tailored_report.md
   ```

2. **Export to PDF**:
   ```bash
   resumer export tailored_output/cv_tailored.txt --format pdf
   # Output: pdf_output/cv_tailored.pdf (professional PDF with all information preserved)
   ```

## 📋 Commands

### **🎯 `resumer tailor`**
Tailor your text resume to fit a specific job description.

```bash
resumer tailor cvs/cv.txt job_descriptions/job_description.txt
```

**What it does:**
- ✅ Analyzes skill alignment between your resume and job requirements
- ✅ Uses Claude CLI for enhanced analysis and strategic insights
- ✅ Reorders skills to highlight relevant ones
- ✅ Enhances experience descriptions
- ✅ Generates detailed tailoring report

---

### **📤 `resumer export`**
Export tailored text resume to PDF format.

```bash
resumer export tailored_output/cv_tailored.txt --format pdf
```

**Features:**
- ✅ Preserves all information from text resume
- ✅ Professional formatting with proper sections
- ✅ ATS-friendly layout

## ⚙️ Configuration

### **Environment Variables (.env)**
The primary configuration method. Copy `.env.example` to `.env` and set:

- **`ANTHROPIC_API_KEY`**: Required for AI optimization features ([get key](https://console.anthropic.com/))
- **`LOG_LEVEL`**: Optional logging level (DEBUG, INFO, WARNING, ERROR)
- **`DEFAULT_EXPORT_FORMAT`**: Optional default format (pdf, docx, yaml, json)

## 📊 Example Output

### Resume Tailoring Results:
```
📊 Tailoring Summary:
  ✅ Direct Skill Matches: 2
  🔄 Partial Matches: 2  
  ⚠️ Missing Critical Skills: 0
  📈 Total Job Requirements: 10
  🎯 Overall Match: 40.0%

💪 Key Strengths Highlighted: Python, Go
🔧 Areas Enhanced:
  • Reordered skills to highlight direct matches
  • Enhanced experience descriptions
  • Optimized professional summary

🤖 Claude CLI Enhanced Analysis:
  🎯 Claude Match Score: 85.5%

💡 Strategic Insights:
  • Position yourself as a full-stack developer with strong backend focus
  • Emphasize your Go microservices experience for scalability discussions

🔧 Claude Recommendations:
  • Add quantified metrics to your Python project descriptions
  • Highlight distributed systems experience in your summary
```

## 🚀 Pro Tips

1. **Always tailor your resume** for each application - even small adjustments can significantly improve match rates
2. **Research the company** - understand their culture and recent developments before applying
3. **Review the tailoring report** - it shows exactly what skills you should emphasize in interviews
4. **Keep your base resume updated** - the more accurate your starting point, the better the tailoring results

## 📄 License

MIT License