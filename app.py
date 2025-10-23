import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from data_processor import NeedsAssessmentAnalyzer
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Needs Assessment Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .insight-box {
        background-color: #e8f4f8;
        padding: 1rem;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize analyzer
@st.cache_data
def load_data():
    csv_path = "Copy of [C2]Needs Assessment Form (Responses).xlsx - Form Responses 1.csv"
    analyzer = NeedsAssessmentAnalyzer(csv_path)
    return analyzer

def create_bar_chart(data_dict, title, color='#1f77b4'):
    """Create a horizontal bar chart"""
    if not data_dict:
        return None
    df = pd.DataFrame(list(data_dict.items()), columns=['Category', 'Count'])
    df = df.sort_values('Count', ascending=True)
    fig = px.bar(df, x='Count', y='Category', orientation='h',
                 title=title, color_discrete_sequence=[color])
    fig.update_layout(height=max(300, len(df) * 40), showlegend=False)
    return fig

def create_pie_chart(data_dict, title):
    """Create a pie chart"""
    if not data_dict:
        return None
    df = pd.DataFrame(list(data_dict.items()), columns=['Category', 'Count'])
    fig = px.pie(df, values='Count', names='Category', title=title)
    fig.update_traces(textposition='inside', textinfo='percent+label')
    return fig

# Main app
def main():
    st.markdown('<h1 class="main-header">📊 Needs Assessment Analysis Dashboard</h1>', unsafe_allow_html=True)
    
    # Load data
    try:
        analyzer = load_data()
        analyses = analyzer.get_all_analyses()
        
        # Sidebar navigation
        st.sidebar.title("📑 Navigation")
        page = st.sidebar.radio(
            "Select Dashboard",
            ["🏠 Overview", 
             "💰 Funding Analysis", 
             "⚖️ Governance & Legal",
             "☁️ AWS & Technical",
             "🤝 Expert Support",
             "📈 Monitoring & Evaluation",
             "🎯 Goals & Milestones",
             "🔄 Consolidated Dashboard"]
        )
        
        # Display selected page
        if page == "🏠 Overview":
            show_overview(analyzer, analyses)
        elif page == "💰 Funding Analysis":
            show_funding_analysis(analyses['funding'], analyzer.get_startup_count())
        elif page == "⚖️ Governance & Legal":
            show_governance_legal(analyses['governance_legal'], analyzer.get_startup_count())
        elif page == "☁️ AWS & Technical":
            show_aws_technical(analyses['aws_technical'], analyzer.get_startup_count())
        elif page == "🤝 Expert Support":
            show_expert_support(analyses['expert_support'], analyzer.get_startup_count())
        elif page == "📈 Monitoring & Evaluation":
            show_monitoring_evaluation(analyses['monitoring_evaluation'], analyzer.get_startup_count())
        elif page == "🎯 Goals & Milestones":
            show_goals_milestones(analyses['goals_milestones'], analyzer.get_startup_count())
        elif page == "🔄 Consolidated Dashboard":
            show_consolidated_dashboard(analyses, analyzer)
            
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        st.info("Please ensure the CSV file is in the same directory as this script.")

def show_overview(analyzer, analyses):
    """Display overview page"""
    st.header("📊 Dashboard Overview")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Startups", analyses['total_startups'])
    with col2:
        funding_count = sum(analyses['funding'].get('funding_received', {}).values())
        st.metric("Responses on Funding", funding_count)
    with col3:
        gov_count = sum(analyses['governance_legal'].get('governance_structure', {}).values())
        st.metric("Governance Responses", gov_count)
    with col4:
        aws_count = len(analyses['aws_technical'].get('hosting_provider', {}))
        st.metric("AWS/Tech Responses", aws_count)
    
    st.markdown("---")
    
    # Quick insights
    st.subheader("🔍 Quick Insights")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="insight-box">', unsafe_allow_html=True)
        st.markdown("**💰 Funding Landscape**")
        funding_data = analyses['funding'].get('funding_received', {})
        if funding_data:
            funded = funding_data.get('Yes', 0)
            total = sum(funding_data.values())
            pct = (funded / total * 100) if total > 0 else 0
            st.write(f"• {pct:.1f}% of startups have received funding")
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="insight-box">', unsafe_allow_html=True)
        st.markdown("**⚖️ Legal Compliance**")
        data_prot = analyses['governance_legal'].get('data_protection', {})
        if data_prot:
            registered = data_prot.get('Yes', 0)
            total = sum(data_prot.values())
            pct = (registered / total * 100) if total > 0 else 0
            st.write(f"• {pct:.1f}% registered with Data Protection Commissioner")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="insight-box">', unsafe_allow_html=True)
        st.markdown("**☁️ Cloud Infrastructure**")
        providers = analyses['aws_technical'].get('hosting_provider', {})
        if providers:
            top_provider = max(providers.items(), key=lambda x: x[1])
            st.write(f"• Most common provider: {top_provider[0]}")
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="insight-box">', unsafe_allow_html=True)
        st.markdown("**🤝 Support Preferences**")
        engagement = analyses['expert_support'].get('engagement_level', {})
        if engagement:
            top_engagement = max(engagement.items(), key=lambda x: x[1])
            st.write(f"• Preferred engagement: {top_engagement[0]}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.info("👈 Use the sidebar to navigate to specific analysis dashboards")

def show_funding_analysis(funding_data, total_startups):
    """Display funding analysis dashboard"""
    st.header("💰 Funding & Investment Analysis")
    
    st.markdown("### Key Insights")
    
    # Funding received
    if 'funding_received' in funding_data:
        col1, col2 = st.columns(2)
        with col1:
            fig = create_pie_chart(funding_data['funding_received'], 
                                  "Have Startups Received Funding?")
            if fig:
                st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("#### 📊 Funding Status Summary")
            for status, count in funding_data['funding_received'].items():
                pct = (count / total_startups * 100) if total_startups > 0 else 0
                st.write(f"**{status}**: {count} startups ({pct:.1f}%)")
    
    st.markdown("---")
    
    # Funding types
    if 'funding_types' in funding_data:
        st.markdown("### Types of Funding Received")
        fig = create_bar_chart(funding_data['funding_types'], 
                              "Funding Types Distribution", '#2ecc71')
        if fig:
            st.plotly_chart(fig, use_container_width=True)
        
        with st.expander("💡 Insight: Funding Types"):
            st.write("""
            - **Equity investment** is the most common funding type among startups
            - Many startups combine multiple funding sources
            - Convertible instruments (SAFE/Notes) are popular for early-stage funding
            """)
    
    st.markdown("---")
    
    # Fundraising status
    col1, col2 = st.columns(2)
    
    with col1:
        if 'fundraising_status' in funding_data:
            fig = create_pie_chart(funding_data['fundraising_status'], 
                                  "Current Fundraising Status")
            if fig:
                st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        if 'fundraising_readiness' in funding_data:
            fig = create_bar_chart(funding_data['fundraising_readiness'], 
                                  "Fundraising Readiness Stage", '#e74c3c')
            if fig:
                st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Support needed
    if 'support_needed' in funding_data:
        st.markdown("### Investment Readiness Support Needed")
        fig = create_bar_chart(funding_data['support_needed'], 
                              "Most Needed Support Areas", '#9b59b6')
        if fig:
            st.plotly_chart(fig, use_container_width=True)
        
        with st.expander("💡 Key Takeaway"):
            top_need = max(funding_data['support_needed'].items(), key=lambda x: x[1])
            st.success(f"**Top Priority**: {top_need[0]} ({top_need[1]} startups)")
    
    # Documents available
    if 'documents_available' in funding_data:
        st.markdown("### Investment Documents Prepared")
        fig = create_bar_chart(funding_data['documents_available'], 
                              "Available Investment Documents", '#3498db')
        if fig:
            st.plotly_chart(fig, use_container_width=True)

def show_governance_legal(legal_data, total_startups):
    """Display governance and legal analysis"""
    st.header("⚖️ Governance & Legal Compliance")
    
    # Governance structure
    col1, col2 = st.columns(2)
    
    with col1:
        if 'governance_structure' in legal_data:
            fig = create_pie_chart(legal_data['governance_structure'], 
                                  "Governance Structure Types")
            if fig:
                st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        if 'company_structure' in legal_data:
            fig = create_pie_chart(legal_data['company_structure'], 
                                  "Company Structure Formalization")
            if fig:
                st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Compliance status
    st.markdown("### 📋 Compliance Status")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if 'data_protection' in legal_data:
            yes_count = legal_data['data_protection'].get('Yes', 0)
            total = sum(legal_data['data_protection'].values())
            pct = (yes_count / total * 100) if total > 0 else 0
            st.metric("Data Protection Registered", f"{pct:.0f}%")
    
    with col2:
        if 'ip_registration' in legal_data:
            yes_count = legal_data['ip_registration'].get('Yes', 0)
            total = sum(legal_data['ip_registration'].values())
            pct = (yes_count / total * 100) if total > 0 else 0
            st.metric("IP Registered", f"{pct:.0f}%")
    
    with col3:
        if 'legal_support' in legal_data:
            has_support = sum([v for k, v in legal_data['legal_support'].items() 
                             if 'Yes' in str(k) or 'external' in str(k).lower()])
            total = sum(legal_data['legal_support'].values())
            pct = (has_support / total * 100) if total > 0 else 0
            st.metric("Have Legal Support", f"{pct:.0f}%")
    
    st.markdown("---")
    
    # Tax registration
    if 'tax_registration' in legal_data:
        st.markdown("### 💼 Tax Registration")
        fig = create_bar_chart(legal_data['tax_registration'], 
                              "Tax Types Registered", '#e67e22')
        if fig:
            st.plotly_chart(fig, use_container_width=True)
    
    # Legal priorities
    if 'legal_priorities' in legal_data:
        st.markdown("### 🎯 Current Legal Priorities")
        fig = create_bar_chart(legal_data['legal_priorities'], 
                              "Top Legal & Compliance Priorities", '#16a085')
        if fig:
            st.plotly_chart(fig, use_container_width=True)
        
        with st.expander("💡 Insight: Legal Priorities"):
            st.write("""
            - Data protection and privacy compliance are top priorities
            - Many startups focus on contracting and partnership agreements
            - IP protection is increasingly important for tech startups
            """)
    
    # Legal support format
    if 'legal_support_format' in legal_data:
        st.markdown("### 📚 Preferred Legal Support Format")
        fig = create_bar_chart(legal_data['legal_support_format'], 
                              "Most Helpful Support Formats", '#c0392b')
        if fig:
            st.plotly_chart(fig, use_container_width=True)

def show_aws_technical(aws_data, total_startups):
    """Display AWS and technical infrastructure analysis"""
    st.header("☁️ AWS & Technical Infrastructure")
    
    # Current hosting providers
    if 'hosting_provider' in aws_data:
        st.markdown("### Current Hosting Providers")
        fig = create_bar_chart(aws_data['hosting_provider'], 
                              "Hosting Provider Distribution", '#3498db')
        if fig:
            st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Migration timeline
        if 'migration_timeline' in aws_data:
            fig = create_pie_chart(aws_data['migration_timeline'], 
                                  "AWS Migration Timeline")
            if fig:
                st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Tech stack
        if 'tech_stack' in aws_data:
            fig = create_pie_chart(aws_data['tech_stack'], 
                                  "Technology Stack")
            if fig:
                st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Budget analysis
    st.markdown("### 💵 Budget & Spending Analysis")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if 'monthly_spend' in aws_data:
            st.markdown("#### Current Monthly Spend")
            st.metric("Average", f"${aws_data['monthly_spend']['mean']:.2f}")
            st.metric("Median", f"${aws_data['monthly_spend']['median']:.2f}")
            st.metric("Range", f"${aws_data['monthly_spend']['min']:.0f} - ${aws_data['monthly_spend']['max']:.0f}")
    
    with col2:
        if 'aws_budget' in aws_data:
            st.markdown("#### Planned AWS Budget")
            st.metric("Average", f"${aws_data['aws_budget']['mean']:.2f}")
            st.metric("Median", f"${aws_data['aws_budget']['median']:.2f}")
            st.metric("Range", f"${aws_data['aws_budget']['min']:.0f} - ${aws_data['aws_budget']['max']:.0f}")
    
    with col3:
        if 'team_size' in aws_data:
            st.markdown("#### Support Team Size")
            st.metric("Average", f"{aws_data['team_size']['mean']:.1f}")
            st.metric("Median", f"{aws_data['team_size']['median']:.0f}")
            st.metric("Range", f"{aws_data['team_size']['min']:.0f} - {aws_data['team_size']['max']:.0f}")
    
    st.markdown("---")
    
    # AWS services
    if 'aws_services' in aws_data:
        st.markdown("### 🛠️ AWS Services of Interest")
        fig = create_bar_chart(aws_data['aws_services'], 
                              "Most Requested AWS Services", '#f39c12')
        if fig:
            st.plotly_chart(fig, use_container_width=True)
        
        with st.expander("💡 Insight: AWS Services"):
            st.write("""
            - **EC2** is the most commonly requested service for compute needs
            - **RDS** is popular for managed database solutions
            - **S3** is essential for storage and backup requirements
            """)

def show_expert_support(support_data, total_startups):
    """Display expert support and mentorship analysis"""
    st.header("🤝 Expert Support & Mentorship Preferences")
    
    # Support format preferences
    if 'support_format' in support_data:
        st.markdown("### Preferred Support Formats")
        fig = create_bar_chart(support_data['support_format'], 
                              "Most Effective Support Formats", '#9b59b6')
        if fig:
            st.plotly_chart(fig, use_container_width=True)
        
        with st.expander("💡 Key Finding"):
            top_format = max(support_data['support_format'].items(), key=lambda x: x[1])
            st.success(f"**Most Popular Format**: {top_format[0]} ({top_format[1]} startups)")
    
    st.markdown("---")
    
    # Engagement level
    if 'engagement_level' in support_data:
        st.markdown("### Preferred Engagement Level")
        fig = create_pie_chart(support_data['engagement_level'], 
                              "Expert Engagement Preferences")
        if fig:
            st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Priority areas
    if 'priority_areas' in support_data:
        st.markdown("### 🎯 Priority Areas for Expert Matching")
        fig = create_bar_chart(support_data['priority_areas'], 
                              "Top Priority Areas for Mentorship", '#e74c3c')
        if fig:
            st.plotly_chart(fig, use_container_width=True)
        
        with st.expander("💡 Insight: Priority Areas"):
            st.write("""
            - Startups prioritize practical, hands-on support
            - Go-to-market and sales strategies are highly sought after
            - Financial modeling and fundraising readiness are critical needs
            """)

def show_monitoring_evaluation(me_data, total_startups):
    """Display M&E practices analysis"""
    st.header("📈 Monitoring & Evaluation Practices")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # M&E knowledge
        if 'me_knowledge' in me_data:
            fig = create_pie_chart(me_data['me_knowledge'], 
                                  "M&E Knowledge in Team")
            if fig:
                st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Lessons learned
        if 'lessons_learned' in me_data:
            fig = create_pie_chart(me_data['lessons_learned'], 
                                  "Lessons Learned Documentation")
            if fig:
                st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Reporting frequency
    if 'reporting_frequency' in me_data:
        st.markdown("### 📊 Reporting Frequency")
        fig = create_bar_chart(me_data['reporting_frequency'], 
                              "How Often Reports Are Prepared", '#27ae60')
        if fig:
            st.plotly_chart(fig, use_container_width=True)
    
    # Data collection tools
    if 'data_tools' in me_data:
        st.markdown("### 🛠️ Data Collection Tools")
        fig = create_bar_chart(me_data['data_tools'], 
                              "Tools Used for Data Collection", '#2980b9')
        if fig:
            st.plotly_chart(fig, use_container_width=True)
        
        with st.expander("💡 Insight: M&E Maturity"):
            st.write("""
            - Most startups have some form of M&E practice
            - Monthly reporting is the most common frequency
            - Mix of manual and automated data collection tools
            """)

def show_goals_milestones(goals_data, total_startups):
    """Display goals and milestones analysis"""
    st.header("🎯 Goals & Milestones")
    
    st.markdown("### Accelerator Program Expectations")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if 'excitement_themes' in goals_data:
            st.metric("Startups Excited About Program", goals_data['excitement_themes'])
            st.info("Startups are enthusiastic about partnerships, mentorship, and growth opportunities")
    
    with col2:
        if 'success_metrics_count' in goals_data:
            st.metric("Startups Tracking Success Metrics", goals_data['success_metrics_count'])
            st.info("Most startups have defined metrics for measuring success")
    
    st.markdown("---")
    
    st.markdown("### 🌟 Common Themes")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("#### Partnership Goals")
        st.write("""
        - Safaricom/M-PESA integration
        - Strategic corporate partnerships
        - Distribution channel access
        """)
    
    with col2:
        st.markdown("#### Growth Objectives")
        st.write("""
        - Market expansion
        - User acquisition
        - Revenue growth
        """)
    
    with col3:
        st.markdown("#### Technical Milestones")
        st.write("""
        - Product optimization
        - AWS migration
        - Infrastructure scaling
        """)

def show_consolidated_dashboard(analyses, analyzer):
    """Display consolidated dashboard with all insights"""
    st.header("🔄 Consolidated Dashboard - Complete Overview")
    
    st.markdown("### 📊 Executive Summary")
    
    # Top-level metrics
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric("Total Startups", analyses['total_startups'])
    
    with col2:
        funded = analyses['funding'].get('funding_received', {}).get('Yes', 0)
        total = analyses['total_startups']
        pct = (funded / total * 100) if total > 0 else 0
        st.metric("Funded Startups", f"{pct:.0f}%")
    
    with col3:
        active_fundraising = analyses['funding'].get('fundraising_status', {}).get('Yes – actively raising now', 0)
        pct = (active_fundraising / total * 100) if total > 0 else 0
        st.metric("Active Fundraising", f"{pct:.0f}%")
    
    with col4:
        data_prot = analyses['governance_legal'].get('data_protection', {}).get('Yes', 0)
        total_responses = sum(analyses['governance_legal'].get('data_protection', {}).values())
        pct = (data_prot / total_responses * 100) if total_responses > 0 else 0
        st.metric("Data Protection", f"{pct:.0f}%")
    
    with col5:
        has_me = analyses['monitoring_evaluation'].get('me_knowledge', {}).get('Yes', 0)
        total_responses = sum(analyses['monitoring_evaluation'].get('me_knowledge', {}).values())
        pct = (has_me / total_responses * 100) if total_responses > 0 else 0
        st.metric("M&E Capability", f"{pct:.0f}%")
    
    st.markdown("---")
    
    # Cross-category insights
    st.markdown("### 🔍 Cross-Category Insights")
    
    tab1, tab2, tab3 = st.tabs(["💰 Funding Landscape", "⚖️ Compliance Status", "☁️ Technical Readiness"])
    
    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            if 'funding_types' in analyses['funding']:
                fig = create_bar_chart(analyses['funding']['funding_types'], 
                                      "Funding Types Across All Startups", '#2ecc71')
                if fig:
                    st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            if 'support_needed' in analyses['funding']:
                top_5 = dict(sorted(analyses['funding']['support_needed'].items(), 
                                  key=lambda x: x[1], reverse=True)[:5])
                fig = create_bar_chart(top_5, 
                                      "Top 5 Support Needs", '#9b59b6')
                if fig:
                    st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        col1, col2 = st.columns(2)
        with col1:
            if 'tax_registration' in analyses['governance_legal']:
                fig = create_bar_chart(analyses['governance_legal']['tax_registration'], 
                                      "Tax Registration Status", '#e67e22')
                if fig:
                    st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            if 'legal_priorities' in analyses['governance_legal']:
                top_5 = dict(sorted(analyses['governance_legal']['legal_priorities'].items(), 
                                  key=lambda x: x[1], reverse=True)[:5])
                fig = create_bar_chart(top_5, 
                                      "Top 5 Legal Priorities", '#16a085')
                if fig:
                    st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        col1, col2 = st.columns(2)
        with col1:
            if 'hosting_provider' in analyses['aws_technical']:
                fig = create_pie_chart(analyses['aws_technical']['hosting_provider'], 
                                      "Current Hosting Providers")
                if fig:
                    st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            if 'aws_services' in analyses['aws_technical']:
                top_5 = dict(sorted(analyses['aws_technical']['aws_services'].items(), 
                                  key=lambda x: x[1], reverse=True)[:5])
                fig = create_bar_chart(top_5, 
                                      "Top 5 AWS Services Needed", '#f39c12')
                if fig:
                    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Key recommendations
    st.markdown("### 💡 Key Recommendations")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🎯 Priority Actions")
        st.markdown("""
        1. **Investor Readiness**: Focus on pitch narrative and financial modeling support
        2. **Legal Compliance**: Accelerate data protection and IP registration
        3. **Technical Infrastructure**: Provide AWS migration guidance and credits
        4. **Expert Matching**: Prioritize hands-on, project-style engagement
        """)
    
    with col2:
        st.markdown("#### 📈 Growth Opportunities")
        st.markdown("""
        1. **Partnership Development**: Facilitate Safaricom/M-PESA integrations
        2. **Market Expansion**: Support go-to-market strategy development
        3. **Fundraising Support**: Create investor introduction programs
        4. **Capacity Building**: Strengthen M&E and reporting capabilities
        """)
    
    st.markdown("---")
    
    # Startup profiles table
    st.markdown("### 📋 Startup Profiles Summary")
    profiles = analyzer.get_startup_profiles()
    df_profiles = pd.DataFrame(profiles)
    st.dataframe(df_profiles, use_container_width=True, height=400)
    
    # Download button
    csv = df_profiles.to_csv(index=False)
    st.download_button(
        label="📥 Download Startup Profiles CSV",
        data=csv,
        file_name="startup_profiles_summary.csv",
        mime="text/csv"
    )

if __name__ == "__main__":
    main()
