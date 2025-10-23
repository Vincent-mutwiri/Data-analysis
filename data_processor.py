import pandas as pd
import numpy as np
from collections import Counter
import re

class NeedsAssessmentAnalyzer:
    def __init__(self, csv_path):
        """Initialize the analyzer with CSV data"""
        self.df = pd.read_csv(csv_path)
        self.startup_col = 'Name of the Startup'
        self.clean_data()
        
    def clean_data(self):
        """Clean and prepare data for analysis"""
        # Remove empty rows
        self.df = self.df.dropna(how='all')
        # Strip whitespace from string columns
        for col in self.df.select_dtypes(include=['object']).columns:
            self.df[col] = self.df[col].astype(str).str.strip()
        # Replace 'nan' strings with actual NaN
        self.df = self.df.replace('nan', np.nan)
        
    def get_startup_count(self):
        """Get total number of startups"""
        return len(self.df)
    
    def parse_multi_select(self, series):
        """Parse multi-select columns (comma-separated values)"""
        all_values = []
        for val in series.dropna():
            if isinstance(val, str) and val.lower() != 'nan':
                # Split by comma and clean
                items = [item.strip() for item in val.split(',')]
                all_values.extend(items)
        return Counter(all_values)
    
    # FUNDING ANALYSIS
    def analyze_funding(self):
        """Analyze funding-related columns"""
        analysis = {}
        
        # Funding received
        funding_col = 'Have you received any funding to date?'
        if funding_col in self.df.columns:
            analysis['funding_received'] = self.df[funding_col].value_counts().to_dict()
        
        # Funding types
        funding_types_col = 'What is/are the type/s of the funding?(Select all that apply)'
        if funding_types_col in self.df.columns:
            analysis['funding_types'] = dict(self.parse_multi_select(self.df[funding_types_col]))
        
        # Fundraising status
        fundraising_col = 'Are you currently actively fundraising or planning to in the next 6–12 months?'
        if fundraising_col in self.df.columns:
            analysis['fundraising_status'] = self.df[fundraising_col].value_counts().to_dict()
        
        # Fundraising readiness
        readiness_col = 'What stage of fundraising readiness are you currently at?'
        if readiness_col in self.df.columns:
            analysis['fundraising_readiness'] = self.df[readiness_col].value_counts().to_dict()
        
        # Investment support needed
        support_col = 'Which investment readiness support do you need most from the accelerator?'
        if support_col in self.df.columns:
            analysis['support_needed'] = dict(self.parse_multi_select(self.df[support_col]))
        
        # Funding types seeking
        seeking_col = 'What type of funding are you seeking?'
        if seeking_col in self.df.columns:
            analysis['funding_seeking'] = dict(self.parse_multi_select(self.df[seeking_col]))
        
        # Pitch comfort level
        pitch_col = 'How comfortable are you with pitching your startup to potential investors?'
        if pitch_col in self.df.columns:
            analysis['pitch_comfort'] = self.df[pitch_col].value_counts().to_dict()
        
        # Documents available
        docs_col = 'What documents do you currently have?'
        if docs_col in self.df.columns:
            analysis['documents_available'] = dict(self.parse_multi_select(self.df[docs_col]))
        
        return analysis
    
    # GOVERNANCE & LEGAL ANALYSIS
    def analyze_governance_legal(self):
        """Analyze governance and legal columns"""
        analysis = {}
        
        # Governance structure
        gov_col = 'What type of governance structure do you have in place? '
        if gov_col in self.df.columns:
            analysis['governance_structure'] = self.df[gov_col].value_counts().to_dict()
        
        # Tax registration
        tax_col = 'Select the taxes that your company is registered for in Kenya:'
        if tax_col in self.df.columns:
            analysis['tax_registration'] = dict(self.parse_multi_select(self.df[tax_col]))
        
        # Data protection registration
        data_prot_col = 'Has your business been registered with the Office of the Data Protection Commissioner?'
        if data_prot_col in self.df.columns:
            analysis['data_protection'] = self.df[data_prot_col].value_counts().to_dict()
        
        # IP registration
        ip_col = 'Have you registered your intellectual property (copyright, trademark etc.)?'
        if ip_col in self.df.columns:
            analysis['ip_registration'] = self.df[ip_col].value_counts().to_dict()
        
        # Legal priorities
        legal_priorities_col = 'What are your current legal or compliance priorities?'
        if legal_priorities_col in self.df.columns:
            analysis['legal_priorities'] = dict(self.parse_multi_select(self.df[legal_priorities_col]))
        
        # Company structure formalization
        structure_col = 'Have you already formalized your company structure?'
        if structure_col in self.df.columns:
            analysis['company_structure'] = self.df[structure_col].value_counts().to_dict()
        
        # Legal support
        legal_support_col = 'Do you currently have legal support in place?'
        if legal_support_col in self.df.columns:
            analysis['legal_support'] = self.df[legal_support_col].value_counts().to_dict()
        
        # Legal support format
        legal_format_col = 'What type of legal/tax support format would be most helpful to you? (Select all that apply)'
        if legal_format_col in self.df.columns:
            analysis['legal_support_format'] = dict(self.parse_multi_select(self.df[legal_format_col]))
        
        return analysis
    
    # AWS & TECHNICAL ANALYSIS
    def analyze_aws_technical(self):
        """Analyze AWS and technical infrastructure columns"""
        analysis = {}
        
        # Current hosting provider
        provider_col = 'Current hosting provider or on-premise:'
        if provider_col in self.df.columns:
            analysis['hosting_provider'] = self.df[provider_col].value_counts().to_dict()
        
        # Migration timeline
        migration_col = 'When do you plan to migrate to AWS:'
        if migration_col in self.df.columns:
            analysis['migration_timeline'] = self.df[migration_col].value_counts().to_dict()
        
        # Tech stack
        tech_stack_col = 'Current Tech Stack i.e Windows or Linux'
        if tech_stack_col in self.df.columns:
            analysis['tech_stack'] = self.df[tech_stack_col].value_counts().to_dict()
        
        # AWS services
        services_col = 'AWS services you are likely to use EC2, RDS, S3\netc:'
        if services_col in self.df.columns:
            analysis['aws_services'] = dict(self.parse_multi_select(self.df[services_col]))
        
        # Monthly spend
        spend_col = 'Current monthly spend with hosting provider in US$:'
        if spend_col in self.df.columns:
            # Convert to numeric and analyze
            spend_data = pd.to_numeric(self.df[spend_col], errors='coerce').dropna()
            if len(spend_data) > 0:
                analysis['monthly_spend'] = {
                    'mean': float(spend_data.mean()),
                    'median': float(spend_data.median()),
                    'min': float(spend_data.min()),
                    'max': float(spend_data.max())
                }
        
        # AWS budget
        budget_col = 'Monthly budget on AWS:'
        if budget_col in self.df.columns:
            budget_data = pd.to_numeric(self.df[budget_col], errors='coerce').dropna()
            if len(budget_data) > 0:
                analysis['aws_budget'] = {
                    'mean': float(budget_data.mean()),
                    'median': float(budget_data.median()),
                    'min': float(budget_data.min()),
                    'max': float(budget_data.max())
                }
        
        # Team size
        team_col = 'Maintenance and Support team size:'
        if team_col in self.df.columns:
            team_data = pd.to_numeric(self.df[team_col], errors='coerce').dropna()
            if len(team_data) > 0:
                analysis['team_size'] = {
                    'mean': float(team_data.mean()),
                    'median': float(team_data.median()),
                    'min': float(team_data.min()),
                    'max': float(team_data.max())
                }
        
        return analysis
    
    # EXPERT SUPPORT ANALYSIS
    def analyze_expert_support(self):
        """Analyze expert matching and support preferences"""
        analysis = {}
        
        # Support format preferences
        format_col = 'What type of support format do you find most effective for solving your business challenges? (Select all that apply)'
        if format_col in self.df.columns:
            analysis['support_format'] = dict(self.parse_multi_select(self.df[format_col]))
        
        # Engagement level
        engagement_col = 'What level of engagement do you prefer with experts?'
        if engagement_col in self.df.columns:
            analysis['engagement_level'] = self.df[engagement_col].value_counts().to_dict()
        
        # Priority areas
        priority_col = 'Which areas do you prioritize for expert or mentor matching? (Select up to three)'
        if priority_col in self.df.columns:
            analysis['priority_areas'] = dict(self.parse_multi_select(self.df[priority_col]))
        
        return analysis
    
    # MONITORING & EVALUATION ANALYSIS
    def analyze_monitoring_evaluation(self):
        """Analyze M&E practices and data collection"""
        analysis = {}
        
        # M&E knowledge
        me_knowledge_col = 'Any member of your team with M&E knowledge/skills?'
        if me_knowledge_col in self.df.columns:
            analysis['me_knowledge'] = self.df[me_knowledge_col].value_counts().to_dict()
        
        # Reporting frequency
        reporting_col = 'How often do you prepare reports to measure the progress of implementation?'
        if reporting_col in self.df.columns:
            analysis['reporting_frequency'] = dict(self.parse_multi_select(self.df[reporting_col]))
        
        # Lessons learned documentation
        lessons_col = 'Do you/have you documented lessons learned?'
        if lessons_col in self.df.columns:
            analysis['lessons_learned'] = self.df[lessons_col].value_counts().to_dict()
        
        # Data collection tools
        tools_col = 'What data collection tools do you currently use?'
        if tools_col in self.df.columns:
            analysis['data_tools'] = dict(self.parse_multi_select(self.df[tools_col]))
        
        return analysis
    
    # GOALS & MILESTONES ANALYSIS
    def analyze_goals_milestones(self):
        """Analyze accelerator goals and success metrics"""
        analysis = {}
        
        # Excitement about accelerator
        excitement_col = 'As you begin the Spark Accelerator Program, what are you excited about?'
        if excitement_col in self.df.columns:
            # Text analysis - extract common themes
            text_data = self.df[excitement_col].dropna()
            analysis['excitement_themes'] = len(text_data)
        
        # Success metrics
        metrics_col = 'What metrics or indicators do you use to measure success?'
        if metrics_col in self.df.columns:
            text_data = self.df[metrics_col].dropna()
            analysis['success_metrics_count'] = len(text_data)
        
        return analysis
    
    def get_all_analyses(self):
        """Get comprehensive analysis of all categories"""
        return {
            'funding': self.analyze_funding(),
            'governance_legal': self.analyze_governance_legal(),
            'aws_technical': self.analyze_aws_technical(),
            'expert_support': self.analyze_expert_support(),
            'monitoring_evaluation': self.analyze_monitoring_evaluation(),
            'goals_milestones': self.analyze_goals_milestones(),
            'total_startups': self.get_startup_count()
        }
    
    def get_startup_profiles(self):
        """Get individual startup profiles"""
        profiles = []
        for idx, row in self.df.iterrows():
            profile = {
                'name': row.get(self.startup_col, f'Startup {idx+1}'),
                'funding_received': row.get('Have you received any funding to date?', 'N/A'),
                'fundraising_status': row.get('Are you currently actively fundraising or planning to in the next 6–12 months?', 'N/A'),
                'governance': row.get('What type of governance structure do you have in place? ', 'N/A'),
                'hosting_provider': row.get('Current hosting provider or on-premise:', 'N/A'),
            }
            profiles.append(profile)
        return profiles
