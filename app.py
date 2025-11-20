from flask import Flask, request, redirect, session, render_template_string
from datetime import datetime
import json
import os
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

DATA_FILE = 'learners_data.json'

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    else:
        return {'learners': {}, 'next_id': 1}

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

data = load_data()

# EXPANDED QUESTION BANK - 54 QUESTIONS!
questions = [
    # NHS GDPR - 18 questions (easy, medium, hard)
    {'id': 1, 'skill': 'nhs_gdpr', 'difficulty': 'easy', 
     'question': 'What does GDPR stand for?', 
     'answers': ['General Data Protection Regulation', 'Global Data Privacy Rules', 'Government Data Protection Rights'], 
     'correct': 0, 'explanation': 'GDPR is the General Data Protection Regulation.'},
    
    {'id': 2, 'skill': 'nhs_gdpr', 'difficulty': 'easy', 
     'question': 'What type of data does GDPR protect?', 
     'answers': ['Personal data', 'Weather data', 'Financial market data'], 
     'correct': 0, 'explanation': 'GDPR protects personal data.'},
    
    {'id': 3, 'skill': 'nhs_gdpr', 'difficulty': 'easy', 
     'question': 'Who is responsible for data protection in the NHS?', 
     'answers': ['Only IT staff', 'Everyone who handles data', 'Only managers'], 
     'correct': 1, 'explanation': 'Everyone who handles data is responsible for protection.'},
    
    {'id': 4, 'skill': 'nhs_gdpr', 'difficulty': 'easy', 
     'question': 'What does ICO stand for?', 
     'answers': ['Information Commissioner Office', 'International Care Organization', 'Internal Compliance Officer'], 
     'correct': 0, 'explanation': 'ICO is the Information Commissioner\'s Office.'},
    
    {'id': 5, 'skill': 'nhs_gdpr', 'difficulty': 'easy', 
     'question': 'Can you share patient data with family without consent?', 
     'answers': ['Yes, always', 'No, need consent or legal basis', 'Only on weekends'], 
     'correct': 1, 'explanation': 'You need consent or legal basis to share patient data.'},
    
    {'id': 6, 'skill': 'nhs_gdpr', 'difficulty': 'easy', 
     'question': 'What is a data breach?', 
     'answers': ['Scheduled system maintenance', 'Unauthorized access to data', 'Regular backups'], 
     'correct': 1, 'explanation': 'A data breach is unauthorized access to or loss of data.'},
    
    {'id': 7, 'skill': 'nhs_gdpr', 'difficulty': 'medium', 
     'question': 'How quickly must NHS respond to a data access request?', 
     'answers': ['1 week', '1 month', '3 months'], 
     'correct': 1, 'explanation': 'Must respond within one month.'},
    
    {'id': 8, 'skill': 'nhs_gdpr', 'difficulty': 'medium', 
     'question': 'What must be reported to ICO within 72 hours?', 
     'answers': ['Staff holidays', 'Data breaches', 'Equipment purchases'], 
     'correct': 1, 'explanation': 'Serious data breaches must be reported within 72 hours.'},
    
    {'id': 9, 'skill': 'nhs_gdpr', 'difficulty': 'medium', 
     'question': 'What is data minimization?', 
     'answers': ['Deleting all data', 'Only collecting necessary data', 'Minimizing staff access'], 
     'correct': 1, 'explanation': 'Only collect and process data that is necessary.'},
    
    {'id': 10, 'skill': 'nhs_gdpr', 'difficulty': 'medium', 
     'question': 'How long can patient records be kept?', 
     'answers': ['Forever', 'As long as necessary for legal requirements', '1 year only'], 
     'correct': 1, 'explanation': 'Keep records only as long as necessary and legally required.'},
    
    {'id': 11, 'skill': 'nhs_gdpr', 'difficulty': 'medium', 
     'question': 'What is the right to erasure also known as?', 
     'answers': ['Right to be forgotten', 'Right to delete', 'Right to remove'], 
     'correct': 0, 'explanation': 'The right to erasure is also called the right to be forgotten.'},
    
    {'id': 12, 'skill': 'nhs_gdpr', 'difficulty': 'medium', 
     'question': 'Can patients request a copy of their medical records?', 
     'answers': ['No, never', 'Yes, it\'s a legal right', 'Only with doctor approval'], 
     'correct': 1, 'explanation': 'Patients have a legal right to access their records.'},
    
    {'id': 13, 'skill': 'nhs_gdpr', 'difficulty': 'hard', 
     'question': 'What is the legal basis for processing patient data for direct care?', 
     'answers': ['Consent', 'Vital interests/Legal obligation', 'Marketing'], 
     'correct': 1, 'explanation': 'Direct care relies on vital interests or legal obligation.'},
    
    {'id': 14, 'skill': 'nhs_gdpr', 'difficulty': 'hard', 
     'question': 'Maximum GDPR fine for serious breaches?', 
     'answers': ['£1 million', '£10 million', '£17.5 million or 4% of turnover'], 
     'correct': 2, 'explanation': '£17.5 million or 4% of annual turnover, whichever is higher.'},
    
    {'id': 15, 'skill': 'nhs_gdpr', 'difficulty': 'hard', 
     'question': 'What is a Data Protection Impact Assessment (DPIA)?', 
     'answers': ['Annual staff review', 'Assessment of data processing risks', 'Computer security scan'], 
     'correct': 1, 'explanation': 'DPIA assesses risks of data processing activities.'},
    
    {'id': 16, 'skill': 'nhs_gdpr', 'difficulty': 'hard', 
     'question': 'What is the difference between a data controller and processor?', 
     'answers': ['No difference', 'Controller decides purpose, processor handles data', 'Only name difference'], 
     'correct': 1, 'explanation': 'Controller determines purposes and means, processor processes on behalf.'},
    
    {'id': 17, 'skill': 'nhs_gdpr', 'difficulty': 'hard', 
     'question': 'Can deceased patient data still be protected?', 
     'answers': ['No, GDPR doesn\'t apply', 'Yes, under common law and ethics', 'Only for 1 year'], 
     'correct': 1, 'explanation': 'While GDPR doesn\'t apply, common law and ethics protect deceased data.'},
    
    {'id': 18, 'skill': 'nhs_gdpr', 'difficulty': 'hard', 
     'question': 'What is pseudonymization?', 
     'answers': ['Deleting data', 'Replacing identifiers with codes', 'Sharing with third parties'], 
     'correct': 1, 'explanation': 'Pseudonymization replaces identifying data with codes.'},
    
    # NHS Workflows - 18 questions
    {'id': 19, 'skill': 'nhs_workflows', 'difficulty': 'easy', 
     'question': 'What is the primary patient record system in NHS?', 
     'answers': ['Paper only', 'Electronic Patient Records (EPR)', 'Excel spreadsheets'], 
     'correct': 1, 'explanation': 'Most NHS trusts use Electronic Patient Record systems.'},
    
    {'id': 20, 'skill': 'nhs_workflows', 'difficulty': 'easy', 
     'question': 'What does A&E stand for?', 
     'answers': ['Admissions & Exit', 'Accident & Emergency', 'Assessment & Evaluation'], 
     'correct': 1, 'explanation': 'A&E stands for Accident & Emergency department.'},
    
    {'id': 21, 'skill': 'nhs_workflows', 'difficulty': 'easy', 
     'question': 'What is triage in A&E?', 
     'answers': ['Billing patients', 'Prioritizing patients by urgency', 'Discharging patients'], 
     'correct': 1, 'explanation': 'Triage assesses and prioritizes patients based on urgency.'},
    
    {'id': 22, 'skill': 'nhs_workflows', 'difficulty': 'easy', 
     'question': 'What does GP stand for?', 
     'answers': ['General Practitioner', 'Government Provider', 'Group Practice'], 
     'correct': 0, 'explanation': 'GP is a General Practitioner - family doctor.'},
    
    {'id': 23, 'skill': 'nhs_workflows', 'difficulty': 'easy', 
     'question': 'What is an outpatient?', 
     'answers': ['Patient who stays overnight', 'Patient treated without overnight stay', 'Emergency patient'], 
     'correct': 1, 'explanation': 'Outpatients receive treatment without being admitted overnight.'},
    
    {'id': 24, 'skill': 'nhs_workflows', 'difficulty': 'easy', 
     'question': 'What is discharge planning?', 
     'answers': ['Firing staff', 'Planning patient release from hospital', 'Shutting departments'], 
     'correct': 1, 'explanation': 'Discharge planning prepares patients to leave hospital safely.'},
    
    {'id': 25, 'skill': 'nhs_workflows', 'difficulty': 'medium', 
     'question': 'What is the 18-week RTT target?', 
     'answers': ['Referral to Treatment time', 'Recovery Time Target', 'Room Temperature Threshold'], 
     'correct': 0, 'explanation': 'RTT is Referral to Treatment - maximum wait should be 18 weeks.'},
    
    {'id': 26, 'skill': 'nhs_workflows', 'difficulty': 'medium', 
     'question': 'What system tracks patient flow through departments?', 
     'answers': ['GPS', 'Patient Tracking List (PTL)', 'Email'], 
     'correct': 1, 'explanation': 'Patient Tracking Lists manage patient flow and waiting times.'},
    
    {'id': 27, 'skill': 'nhs_workflows', 'difficulty': 'medium', 
     'question': 'What is a care pathway?', 
     'answers': ['Hospital corridor', 'Standardized treatment plan', 'Staff rotation'], 
     'correct': 1, 'explanation': 'Care pathways are standardized, evidence-based treatment plans.'},
    
    {'id': 28, 'skill': 'nhs_workflows', 'difficulty': 'medium', 
     'question': 'What does DNR stand for?', 
     'answers': ['Do Not Resuscitate', 'Doctor Nurse Review', 'Daily Nutrition Record'], 
     'correct': 0, 'explanation': 'DNR is Do Not Resuscitate - advance care decision.'},
    
    {'id': 29, 'skill': 'nhs_workflows', 'difficulty': 'medium', 
     'question': 'What is a waiting list validation?', 
     'answers': ['Checking parking permits', 'Reviewing waiting list accuracy', 'Staff scheduling'], 
     'correct': 1, 'explanation': 'Validation ensures waiting lists are accurate and up-to-date.'},
    
    {'id': 30, 'skill': 'nhs_workflows', 'difficulty': 'medium', 
     'question': 'What is bed management?', 
     'answers': ['Cleaning beds', 'Optimizing bed availability and patient flow', 'Buying new beds'], 
     'correct': 1, 'explanation': 'Bed management optimizes bed usage and patient placement.'},
    
    {'id': 31, 'skill': 'nhs_workflows', 'difficulty': 'hard', 
     'question': 'What is clinical coding used for?', 
     'answers': ['Staff passwords', 'Recording diagnoses and procedures for funding', 'Room numbers'], 
     'correct': 1, 'explanation': 'Clinical coding translates clinical information into standardized codes for payment.'},
    
    {'id': 32, 'skill': 'nhs_workflows', 'difficulty': 'hard', 
     'question': 'What does MDT stand for?', 
     'answers': ['Medical Data Transfer', 'Multi-Disciplinary Team', 'Maximum Dose Threshold'], 
     'correct': 1, 'explanation': 'MDT is Multi-Disciplinary Team - different specialists collaborating.'},
    
    {'id': 33, 'skill': 'nhs_workflows', 'difficulty': 'hard', 
     'question': 'What is the Choose and Book system?', 
     'answers': ['Library service', 'Electronic appointment booking system', 'Equipment ordering'], 
     'correct': 1, 'explanation': 'Choose and Book lets patients book hospital appointments electronically.'},
    
    {'id': 34, 'skill': 'nhs_workflows', 'difficulty': 'hard', 
     'question': 'What is a serious incident (SI) in NHS?', 
     'answers': ['Any minor error', 'Event with potential serious harm', 'Staff absence'], 
     'correct': 1, 'explanation': 'SI is an unexpected event causing or potentially causing serious harm.'},
    
    {'id': 35, 'skill': 'nhs_workflows', 'difficulty': 'hard', 
     'question': 'What does PALS stand for?', 
     'answers': ['Patient Advice and Liaison Service', 'Professional Admin and Legal Services', 'Pharmacy and Laboratory Systems'], 
     'correct': 0, 'explanation': 'PALS provides support and information to patients and families.'},
    
    {'id': 36, 'skill': 'nhs_workflows', 'difficulty': 'hard', 
     'question': 'What is the 4-hour A&E target?', 
     'answers': ['Shift length', '95% of patients seen within 4 hours', 'Meal break time'], 
     'correct': 1, 'explanation': '95% of A&E patients should be admitted, transferred or discharged within 4 hours.'},
    
    # Data Analysis - 18 questions
    {'id': 37, 'skill': 'data_analysis', 'difficulty': 'easy', 
     'question': 'What does a dashboard typically display?', 
     'answers': ['Key performance metrics', 'Staff photos', 'Building blueprints'], 
     'correct': 0, 'explanation': 'Dashboards display key performance indicators and metrics.'},
    
    {'id': 38, 'skill': 'data_analysis', 'difficulty': 'easy', 
     'question': 'What is the average of 10, 15, 20, 25, 30?', 
     'answers': ['15', '20', '25'], 
     'correct': 1, 'explanation': '(10+15+20+25+30)/5 = 100/5 = 20.'},
    
    {'id': 39, 'skill': 'data_analysis', 'difficulty': 'easy', 
     'question': 'What is a KPI?', 
     'answers': ['Key Performance Indicator', 'Keyboard Processing Interface', 'Kitchen Preparation Inspection'], 
     'correct': 0, 'explanation': 'KPI is Key Performance Indicator - measurable value showing progress.'},
    
    {'id': 40, 'skill': 'data_analysis', 'difficulty': 'easy', 
     'question': 'What does the term "outlier" mean in data?', 
     'answers': ['Normal value', 'Value significantly different from others', 'Average value'], 
     'correct': 1, 'explanation': 'Outlier is a data point that differs significantly from other observations.'},
    
    {'id': 41, 'skill': 'data_analysis', 'difficulty': 'easy', 
     'question': 'What is data visualization?', 
     'answers': ['Imagining data', 'Representing data graphically', 'Hiding data'], 
     'correct': 1, 'explanation': 'Data visualization presents data in charts, graphs, and visual formats.'},
    
    {'id': 42, 'skill': 'data_analysis', 'difficulty': 'easy', 
     'question': 'What is a spreadsheet commonly used for?', 
     'answers': ['Making beds', 'Organizing and analyzing data', 'Cooking'], 
     'correct': 1, 'explanation': 'Spreadsheets organize, calculate, and analyze data in tables.'},
    
    {'id': 43, 'skill': 'data_analysis', 'difficulty': 'medium', 
     'question': 'What percentage is 45 out of 150?', 
     'answers': ['20%', '30%', '45%'], 
     'correct': 1, 'explanation': '45/150 = 0.30 = 30%.'},
    
    {'id': 44, 'skill': 'data_analysis', 'difficulty': 'medium', 
     'question': 'Which chart type best shows trends over time?', 
     'answers': ['Pie chart', 'Line chart', 'Word cloud'], 
     'correct': 1, 'explanation': 'Line charts effectively show how values change over time.'},
    
    {'id': 45, 'skill': 'data_analysis', 'difficulty': 'medium', 
     'question': 'What is the median of: 5, 10, 15, 20, 25?', 
     'answers': ['10', '15', '20'], 
     'correct': 1, 'explanation': 'Median is the middle value - 15 is in the middle.'},
    
    {'id': 46, 'skill': 'data_analysis', 'difficulty': 'medium', 
     'question': 'What does trending data mean?', 
     'answers': ['Popular data', 'Data showing patterns over time', 'Fashionable data'], 
     'correct': 1, 'explanation': 'Trending shows patterns or directions in data over time.'},
    
    {'id': 47, 'skill': 'data_analysis', 'difficulty': 'medium', 
     'question': 'What is a pivot table used for?', 
     'answers': ['Turning tables physically', 'Summarizing and analyzing data', 'Table decorations'], 
     'correct': 1, 'explanation': 'Pivot tables summarize, sort, and analyze large datasets.'},
    
    {'id': 48, 'skill': 'data_analysis', 'difficulty': 'medium', 
     'question': 'What does SQL stand for?', 
     'answers': ['Structured Query Language', 'Simple Question List', 'System Quality Level'], 
     'correct': 0, 'explanation': 'SQL is Structured Query Language for managing databases.'},
    
    {'id': 49, 'skill': 'data_analysis', 'difficulty': 'hard', 
     'question': 'If bed occupancy is 95%, what does this indicate?', 
     'answers': ['Hospital nearly full - capacity issues', 'Hospital empty', 'Data error'], 
     'correct': 0, 'explanation': '95% occupancy means nearly full, risking flow problems.'},
    
    {'id': 50, 'skill': 'data_analysis', 'difficulty': 'hard', 
     'question': 'What is data validation?', 
     'answers': ['Backing up data', 'Checking data accuracy and completeness', 'Deleting old data'], 
     'correct': 1, 'explanation': 'Validation ensures data meets quality standards and is fit for use.'},
    
    {'id': 51, 'skill': 'data_analysis', 'difficulty': 'hard', 
     'question': 'What is a correlation coefficient?', 
     'answers': ['Random number', 'Measure of relationship between variables', 'Type of chart'], 
     'correct': 1, 'explanation': 'Correlation coefficient measures strength and direction of relationship.'},
    
    {'id': 52, 'skill': 'data_analysis', 'difficulty': 'hard', 
     'question': 'What is the difference between mean and median?', 
     'answers': ['No difference', 'Mean is average, median is middle value', 'Same thing'], 
     'correct': 1, 'explanation': 'Mean is arithmetic average, median is middle value when sorted.'},
    
    {'id': 53, 'skill': 'data_analysis', 'difficulty': 'hard', 
     'question': 'What is predictive analytics?', 
     'answers': ['Guessing randomly', 'Using data to forecast future trends', 'Reading predictions'], 
     'correct': 1, 'explanation': 'Predictive analytics uses historical data to forecast future outcomes.'},
    
    {'id': 54, 'skill': 'data_analysis', 'difficulty': 'hard', 
     'question': 'What is data cleansing?', 
     'answers': ['Deleting all data', 'Removing errors and inconsistencies', 'Washing computers'], 
     'correct': 1, 'explanation': 'Data cleansing removes or corrects inaccurate, incomplete, or irrelevant data.'}
]

SKILL_NAMES = {
    'nhs_gdpr': 'NHS GDPR & Data Protection',
    'nhs_workflows': 'NHS Workflows & Processes',
    'data_analysis': 'Healthcare Data Analysis'
}

quiz_state = {}

# LOGIN/REGISTER PAGES
LOGIN_PAGE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Login - HealthTech Academy</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Segoe UI', sans-serif; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; display: flex; align-items: center; justify-content: center; padding: 20px; }
        .container { max-width: 450px; width: 100%; }
        .card { background: white; padding: 40px; border-radius: 15px; box-shadow: 0 10px 30px rgba(0,0,0,0.2); }
        h1 { color: #667eea; text-align: center; margin-bottom: 10px; }
        .subtitle { text-align: center; color: #666; margin-bottom: 30px; }
        .form-group { margin-bottom: 20px; }
        label { display: block; margin-bottom: 5px; color: #333; font-weight: bold; }
        input { width: 100%; padding: 12px; border: 2px solid #e9ecef; border-radius: 8px; font-size: 16px; }
        input:focus { outline: none; border-color: #667eea; }
        .button { width: 100%; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 15px; border: none; border-radius: 8px; font-size: 16px; font-weight: bold; cursor: pointer; margin-top: 10px; }
        .button:hover { transform: translateY(-2px); box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4); }
        .link { text-align: center; margin-top: 20px; color: #666; }
        .link a { color: #667eea; text-decoration: none; font-weight: bold; }
        .error { background: #f8d7da; color: #721c24; padding: 10px; border-radius: 5px; margin-bottom: 20px; }
        .success { background: #d4edda; color: #155724; padding: 10px; border-radius: 5px; margin-bottom: 20px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="card">
            <h1>🏥 HealthTech Academy</h1>
            <p class="subtitle">AI-Powered Adaptive Learning</p>
            
            {% if error %}
            <div class="error">{{ error }}</div>
            {% endif %}
            
            {% if success %}
            <div class="success">{{ success }}</div>
            {% endif %}
            
            <form method="POST" action="/login">
                <div class="form-group">
                    <label>Email</label>
                    <input type="email" name="email" required placeholder="your@email.com">
                </div>
                <div class="form-group">
                    <label>Password</label>
                    <input type="password" name="password" required placeholder="Enter your password">
                </div>
                <button type="submit" class="button">Login</button>
            </form>
            
            <div class="link">
                Don't have an account? <a href="/register">Sign up here</a>
            </div>
        </div>
    </div>
</body>
</html>
'''

REGISTER_PAGE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Sign Up - HealthTech Academy</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Segoe UI', sans-serif; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; display: flex; align-items: center; justify-content: center; padding: 20px; }
        .container { max-width: 450px; width: 100%; }
        .card { background: white; padding: 40px; border-radius: 15px; box-shadow: 0 10px 30px rgba(0,0,0,0.2); }
        h1 { color: #667eea; text-align: center; margin-bottom: 10px; }
        .subtitle { text-align: center; color: #666; margin-bottom: 30px; }
        .form-group { margin-bottom: 20px; }
        label { display: block; margin-bottom: 5px; color: #333; font-weight: bold; }
        input { width: 100%; padding: 12px; border: 2px solid #e9ecef; border-radius: 8px; font-size: 16px; }
        input:focus { outline: none; border-color: #667eea; }
        .button { width: 100%; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 15px; border: none; border-radius: 8px; font-size: 16px; font-weight: bold; cursor: pointer; margin-top: 10px; }
        .button:hover { transform: translateY(-2px); box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4); }
        .link { text-align: center; margin-top: 20px; color: #666; }
        .link a { color: #667eea; text-decoration: none; font-weight: bold; }
        .error { background: #f8d7da; color: #721c24; padding: 10px; border-radius: 5px; margin-bottom: 20px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="card">
            <h1>🏥 HealthTech Academy</h1>
            <p class="subtitle">Create Your Account</p>
            
            {% if error %}
            <div class="error">{{ error }}</div>
            {% endif %}
            
            <form method="POST" action="/register">
                <div class="form-group">
                    <label>Full Name</label>
                    <input type="text" name="name" required placeholder="Enter your full name">
                </div>
                <div class="form-group">
                    <label>Email</label>
                    <input type="email" name="email" required placeholder="your@email.com">
                </div>
                <div class="form-group">
                    <label>Password</label>
                    <input type="password" name="password" required placeholder="Create a password" minlength="6">
                </div>
                <button type="submit" class="button">Create Account</button>
            </form>
            
            <div class="link">
                Already have an account? <a href="/login">Login here</a>
            </div>
        </div>
    </div>
</body>
</html>
'''

@app.route('/')
def home():
    if 'learner_id' not in session:
        return redirect('/login')
    
    learner_id = session['learner_id']
    learner = data['learners'].get(learner_id)
    
    if not learner:
        session.clear()
        return redirect('/login')
    
    skills = learner['skills']
    history = learner['history']
    
    total = len(history)
    correct = sum(1 for h in history if h['correct'])
    avg_score = (correct / total * 100) if total > 0 else 0
    overall = sum(skills.values()) / len(skills) * 100
    
    html = f'''
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: 'Segoe UI', sans-serif; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; padding: 20px; }}
        .container {{ max-width: 1000px; margin: 0 auto; }}
        .header {{ background: white; padding: 30px; border-radius: 15px; box-shadow: 0 10px 30px rgba(0,0,0,0.2); margin-bottom: 30px; }}
        .header-top {{ display: flex; justify-content: space-between; align-items: center; }}
        h1 {{ color: #667eea; font-size: 2.5em; }}
        .user-info {{ text-align: right; }}
        .badge {{ background: #4CAF50; color: white; padding: 8px 16px; border-radius: 20px; font-size: 0.9em; margin: 5px; display: inline-block; }}
        .logout {{ background: #dc3545; color: white; padding: 8px 16px; border-radius: 20px; text-decoration: none; font-size: 0.9em; display: inline-block; }}
        .learner-card {{ background: white; padding: 25px; border-radius: 15px; box-shadow: 0 5px 20px rgba(0,0,0,0.1); }}
        .skills-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 15px; margin: 20px 0; }}
        .skill-item {{ background: #f8f9fa; padding: 15px; border-radius: 10px; border-left: 4px solid #667eea; }}
        .skill-bar {{ width: 100%; height: 20px; background: #e9ecef; border-radius: 10px; overflow: hidden; margin: 8px 0; }}
        .skill-fill {{ height: 100%; background: linear-gradient(90deg, #667eea 0%, #764ba2 100%); }}
        .button {{ display: inline-block; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 10px 25px; border-radius: 25px; text-decoration: none; font-weight: bold; margin-top: 10px; font-size: 0.9em; }}
        .stats {{ display: flex; gap: 15px; margin-top: 20px; }}
        .stat-box {{ flex: 1; background: #f8f9fa; padding: 15px; border-radius: 8px; text-align: center; }}
        .stat-value {{ font-size: 1.5em; font-weight: bold; color: #667eea; }}
    </style>
    
    <div class="container">
        <div class="header">
            <div class="header-top">
                <div>
                    <h1>🏥 HealthTech Academy</h1>
                    <p>AI-Powered Adaptive Learning Platform</p>
                </div>
                <div class="user-info">
                    <p style="color: #666; margin-bottom: 10px;">Welcome, <strong>{learner['name']}</strong>!</p>
                    <span class="badge">💾 54 Questions Available!</span>
                    <a href="/logout" class="logout">Logout</a>
                </div>
            </div>
        </div>
        
        <div class="learner-card">
            <h2>Your Skills Dashboard</h2>
            
            <div class="skills-grid">
    '''
    
    for skill_key, skill_value in skills.items():
        percent = int(skill_value * 100)
        html += f'''
            <div class="skill-item">
                <div style="font-weight: bold; margin-bottom: 5px;">{SKILL_NAMES[skill_key]}</div>
                <div class="skill-bar">
                    <div class="skill-fill" style="width: {percent}%"></div>
                </div>
                <div style="font-size: 0.85em; color: #666; margin: 5px 0;">{percent}% proficient</div>
                <a href="/quiz/{skill_key}" class="button">Practice Now</a>
            </div>
        '''
    
    html += f'''
            </div>
            <div class="stats">
                <div class="stat-box">
                    <div class="stat-value">{total}</div>
                    <div style="font-size: 0.85em; color: #666;">Total Assessments</div>
                </div>
                <div class="stat-box">
                    <div class="stat-value">{int(avg_score)}%</div>
                    <div style="font-size: 0.85em; color: #666;">Success Rate</div>
                </div>
                <div class="stat-box">
                    <div class="stat-value">{int(overall)}%</div>
                    <div style="font-size: 0.85em; color: #666;">Overall Level</div>
                </div>
            </div>
        </div>
    </div>
    '''
    
    return html

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email'].lower().strip()
        password = request.form['password']
        
        # Find learner by email
        for learner_id, learner in data['learners'].items():
            if learner['email'].lower() == email and learner.get('password') == password:
                session['learner_id'] = learner_id
                return redirect('/')
        
        return render_template_string(LOGIN_PAGE, error='Invalid email or password')
    
    return render_template_string(LOGIN_PAGE, success=request.args.get('success'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name'].strip()
        email = request.form['email'].lower().strip()
        password = request.form['password']
        
        # Check if email already exists
        for learner in data['learners'].values():
            if learner['email'].lower() == email:
                return render_template_string(REGISTER_PAGE, error='Email already registered')
        
        # Create new learner
        learner_id = str(data['next_id'])
        data['learners'][learner_id] = {
            'name': name,
            'email': email,
            'password': password,
            'skills': {
                'nhs_gdpr': 0.5,
                'nhs_workflows': 0.5,
                'data_analysis': 0.5
            },
            'history': [],
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        data['next_id'] += 1
        save_data(data)
        
        return redirect('/login?success=Account created! Please login.')
    
    return render_template_string(REGISTER_PAGE)

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

def select_question(skill_area, skill_level):
    if skill_level < 0.4:
        difficulty = 'easy'
    elif skill_level < 0.7:
        difficulty = 'medium'
    else:
        difficulty = 'hard'
    
    suitable = [q for q in questions if q['skill'] == skill_area and q['difficulty'] == difficulty]
    
    if suitable:
        import random
        return random.choice(suitable)
    return questions[0]

@app.route('/quiz/<skill_area>')
def quiz(skill_area):
    if 'learner_id' not in session:
        return redirect('/login')
    
    learner_id = session['learner_id']
    learner = data['learners'][learner_id]
    skill_level = learner['skills'][skill_area]
    
    question = select_question(skill_area, skill_level)
    quiz_state[f'{learner_id}_{skill_area}'] = {'question_id': question['id'], 'start_time': datetime.now()}
    
    colors = {'easy': '#4CAF50', 'medium': '#FF9800', 'hard': '#F44336'}
    
    html = f'''
    <style>
        body {{ font-family: Arial; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; padding: 20px; }}
        .card {{ max-width: 800px; margin: 0 auto; background: white; padding: 40px; border-radius: 15px; }}
        .badge {{ display: inline-block; padding: 8px 20px; border-radius: 20px; color: white; font-weight: bold; background: {colors[question['difficulty']]}; }}
        .question {{ font-size: 1.3em; margin: 30px 0; }}
        .option {{ padding: 20px; margin: 15px 0; background: #f8f9fa; border-radius: 10px; cursor: pointer; }}
        .option:hover {{ background: #e9ecef; }}
        .button {{ background: #667eea; color: white; padding: 15px 40px; border: none; border-radius: 25px; font-size: 1.1em; cursor: pointer; margin-top: 20px; }}
    </style>
    
    <div class="card">
        <h1>📝 Quiz: {SKILL_NAMES[skill_area]}</h1>
        <p><strong>Current Level:</strong> {int(skill_level * 100)}%</p>
        <p><strong>Difficulty:</strong> <span class="badge">{question['difficulty'].upper()}</span></p>
        
        <div class="question">{question['question']}</div>
        
        <form method="POST" action="/submit/{skill_area}">
    '''
    
    for idx, answer in enumerate(question['answers']):
        html += f'<label class="option"><input type="radio" name="answer" value="{idx}" required> {answer}</label>'
    
    html += f'''
        <button type="submit" class="button">Submit Answer</button>
        </form>
        <br><a href="/" style="color: #667eea;">← Back to Dashboard</a>
    </div>
    '''
    
    return html

@app.route('/submit/<skill_area>', methods=['POST'])
def submit(skill_area):
    if 'learner_id' not in session:
        return redirect('/login')
    
    learner_id = session['learner_id']
    learner = data['learners'][learner_id]
    
    state_key = f'{learner_id}_{skill_area}'
    question_id = quiz_state[state_key]['question_id']
    time_spent = (datetime.now() - quiz_state[state_key]['start_time']).seconds
    
    question = next(q for q in questions if q['id'] == question_id)
    answer = int(request.form['answer'])
    correct = (answer == question['correct'])
    
    # UPDATE SKILL
    old_level = learner['skills'][skill_area]
    if correct:
        learner['skills'][skill_area] = min(1.0, old_level + 0.15)
    else:
        learner['skills'][skill_area] = max(0.0, old_level - 0.1)
    
    # SAVE HISTORY
    learner['history'].append({
        'skill': skill_area,
        'question_id': question_id,
        'correct': correct,
        'time_spent': time_spent,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    })
    
    save_data(data)
    
    new_level = learner['skills'][skill_area]
    change = new_level - old_level
    
    result = '✅ Correct!' if correct else '❌ Incorrect'
    color = '#4CAF50' if correct else '#F44336'
    
    html = f'''
    <style>
        body {{ font-family: Arial; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; padding: 20px; }}
        .card {{ max-width: 800px; margin: 0 auto; background: white; padding: 40px; border-radius: 15px; }}
        .result {{ background: {color}; color: white; padding: 30px; border-radius: 10px; margin: 20px 0; text-align: center; }}
        .skill-bar {{ width: 100%; height: 40px; background: #e9ecef; border-radius: 20px; overflow: hidden; margin: 20px 0; }}
        .skill-fill {{ height: 100%; background: linear-gradient(90deg, #667eea 0%, #764ba2 100%); width: {int(new_level * 100)}%; }}
        .button {{ background: #667eea; color: white; padding: 15px 40px; border: none; border-radius: 25px; text-decoration: none; display: inline-block; margin: 10px; }}
    </style>
    
    <div class="card">
        <h1>📊 Result</h1>
        <p style="background: #4CAF50; color: white; padding: 10px; border-radius: 5px; display: inline-block;">💾 Progress Saved!</p>
        
        <div class="result">
            <h2>{result}</h2>
            <p>Time: {time_spent}s</p>
        </div>
        
        <div style="background: #f8f9fa; padding: 20px; border-radius: 10px;">
            <strong>Question:</strong> {question['question']}<br><br>
            <strong>Your Answer:</strong> {question['answers'][answer]}<br>
            <strong>Correct:</strong> {question['answers'][question['correct']]}<br><br>
            <strong>Explanation:</strong> {question['explanation']}
        </div>
        
        <h3>🎯 {SKILL_NAMES[skill_area]}</h3>
        <div class="skill-bar">
            <div class="skill-fill"></div>
        </div>
        <p style="text-align: center; font-size: 1.2em;"><strong>{int(new_level * 100)}%</strong> ({change:+.0%})</p>
        
        <div style="text-align: center; margin-top: 30px;">
            <a href="/quiz/{skill_area}" class="button">Next Question</a>
            <a href="/" class="button" style="background: #6c757d;">Dashboard</a>
        </div>
    </div>
    '''
    
    return html

if __name__ == '__main__':
    app.run(debug=True, port=5000)