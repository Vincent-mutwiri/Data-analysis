# 📊 Needs Assessment Analysis Dashboard

A comprehensive, interactive dashboard system for analyzing startup needs assessment data from the Safaricom Spark Accelerator Program.

## 🎯 Overview

This dashboard provides detailed analysis across multiple categories:
- **💰 Funding & Investment Analysis**
- **⚖️ Governance & Legal Compliance**
- **☁️ AWS & Technical Infrastructure**
- **🤝 Expert Support & Mentorship**
- **📈 Monitoring & Evaluation**
- **🎯 Goals & Milestones**
- **🔄 Consolidated Dashboard**

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pnpm (for package management)

### Installation

1. Install Python dependencies:
```bash
pnpm install
# or if you prefer pip directly:
pip install -r requirements.txt
```

2. Ensure the CSV file is in the project directory:
```
Copy of [C2]Needs Assessment Form (Responses).xlsx - Form Responses 1.csv
```

### Running the Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your default browser at `http://localhost:8501`

## 📁 Project Structure

```
Excel 3/
├── app.py                          # Main Streamlit dashboard application
├── data_processor.py               # Data processing and analysis module
├── requirements.txt                # Python dependencies
├── README.md                       # This file
└── Copy of [C2]Needs Assessment... # Source CSV data
```

## 📊 Dashboard Features

### 1. Overview Dashboard
- Quick metrics and KPIs
- High-level insights across all categories
- Navigation hub to detailed analyses

### 2. Funding Analysis
- Funding received status
- Types of funding (equity, debt, grants, etc.)
- Fundraising readiness stages
- Investment support needs
- Pitch comfort levels
- Available investment documents

**Key Visualizations:**
- Pie charts for funding status
- Bar charts for funding types
- Horizontal bars for support needs

### 3. Governance & Legal
- Governance structures (Board, Advisory, etc.)
- Tax registration status
- Data protection compliance
- IP registration
- Legal priorities
- Legal support availability

**Key Visualizations:**
- Compliance status metrics
- Tax registration breakdown
- Legal priorities ranking

### 4. AWS & Technical
- Current hosting providers
- Migration timelines
- Technology stack (Linux/Windows)
- AWS services needed
- Budget analysis (current spend vs. AWS budget)
- Support team sizes

**Key Visualizations:**
- Provider distribution
- Budget comparisons
- Service demand analysis

### 5. Expert Support
- Preferred support formats
- Engagement level preferences
- Priority areas for mentorship

**Key Visualizations:**
- Support format preferences
- Engagement level distribution
- Priority area rankings

### 6. Monitoring & Evaluation
- M&E knowledge in teams
- Reporting frequency
- Lessons learned documentation
- Data collection tools

**Key Visualizations:**
- M&E capability metrics
- Reporting frequency breakdown
- Tool usage analysis

### 7. Goals & Milestones
- Accelerator program expectations
- Success metrics tracking
- Common themes and objectives

### 8. Consolidated Dashboard
- Executive summary with all key metrics
- Cross-category insights
- Startup profiles table
- Downloadable CSV export
- Key recommendations

## 🎨 Visualization Types

The dashboard uses clear, non-technical visualizations:
- **Bar Charts**: For categorical comparisons
- **Pie Charts**: For proportional data
- **Horizontal Bars**: For rankings and priorities
- **Metrics Cards**: For key statistics
- **Interactive Tables**: For detailed data exploration

All charts are interactive with:
- Hover tooltips
- Zoom capabilities
- Color-coded categories
- Clear labels and titles

## 📈 Key Insights Generated

### Funding Landscape
- Percentage of funded vs. unfunded startups
- Most common funding types
- Top fundraising challenges
- Investment readiness gaps

### Compliance Status
- Data protection registration rates
- IP registration status
- Tax compliance levels
- Legal support availability

### Technical Readiness
- Current infrastructure providers
- AWS migration readiness
- Budget allocations
- Service requirements

### Support Needs
- Preferred engagement models
- Priority mentorship areas
- Desired outcomes

## 🔧 Customization

### Adding New Analysis Categories

1. Add analysis method in `data_processor.py`:
```python
def analyze_new_category(self):
    analysis = {}
    # Your analysis logic
    return analysis
```

2. Add to `get_all_analyses()` method:
```python
'new_category': self.analyze_new_category(),
```

3. Create visualization function in `app.py`:
```python
def show_new_category(data, total_startups):
    st.header("New Category Analysis")
    # Your visualization code
```

4. Add navigation option in sidebar

### Modifying Visualizations

All visualization functions use Plotly for interactivity:
- `create_bar_chart()`: Horizontal bar charts
- `create_pie_chart()`: Pie charts with percentages
- Custom charts can be created using `plotly.express` or `plotly.graph_objects`

## 📊 Data Processing

The `NeedsAssessmentAnalyzer` class handles:
- **Data Cleaning**: Removes empty rows, strips whitespace
- **Multi-select Parsing**: Handles comma-separated values
- **Statistical Analysis**: Calculates means, medians, ranges
- **Category Analysis**: Processes each question category
- **Profile Generation**: Creates startup summaries

## 💡 Usage Tips

1. **Navigation**: Use the sidebar to switch between dashboards
2. **Insights**: Expand the "💡 Insight" sections for detailed interpretations
3. **Interactivity**: Hover over charts for detailed information
4. **Export**: Download startup profiles from the Consolidated Dashboard
5. **Filtering**: Future enhancement - add filters for specific startup segments

## 🎯 Analysis Methodology

### Step-by-Step Approach

1. **Data Loading**: CSV file is loaded and cached for performance
2. **Data Cleaning**: Remove nulls, standardize formats
3. **Pattern Identification**: 
   - Count frequencies for categorical data
   - Calculate statistics for numerical data
   - Parse multi-select responses
4. **Visualization**: Create clear, simple charts for each pattern
5. **Insight Generation**: Provide concise summaries of findings

### Key Patterns Identified

- **Funding**: Most startups seek equity investment and need pitch support
- **Legal**: Data protection compliance is a priority
- **Technical**: AWS migration is planned, EC2/RDS/S3 are top services
- **Support**: High-involvement, hands-on engagement is preferred
- **M&E**: Monthly reporting is common, but tools vary widely

## 🚀 Future Enhancements

- [ ] Add filtering by startup characteristics
- [ ] Include text analysis for open-ended responses
- [ ] Create downloadable PDF reports
- [ ] Add comparison views between startup cohorts
- [ ] Implement predictive analytics for success factors
- [ ] Add real-time data refresh capabilities

## 📝 Notes

- All data is anonymized and aggregated for analysis
- Visualizations are designed for non-technical audiences
- The dashboard is responsive and works on different screen sizes
- Data is cached for optimal performance

## 🤝 Support

For questions or issues:
1. Check the console for error messages
2. Ensure CSV file path is correct
3. Verify all dependencies are installed
4. Check Python version compatibility

## 📄 License

This dashboard is created for the Safaricom Spark Accelerator Program analysis.

---

**Built with**: Python, Streamlit, Plotly, Pandas
**Last Updated**: October 2025
