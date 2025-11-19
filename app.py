from flask import Flask, request
from datetime import datetime
import json
import os

app = Flask(__name__)

DATA_FILE = 'learners_data.json'

# Load data from file or create default
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    else:
        return {
            'learners': {},
            'next_id': 1
        }

# Save data to file
def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

# Initialize data
data = load_data()

# Question bank
questions = [
    {'id': 1, 'skill': 'nhs_gdpr', 'difficulty': 'easy', 
     'question': 'What does GDPR stand for?', 
     'answers': ['General Data Protection Regulation', 'Global Data Privacy Rules', 'Government Data Protection Rights'], 
     'correct': 0,
     'explanation': 'GDPR stands for General Data Protection Regulation.'},
    
    {'id': 2, 'skill': 'nhs_gdpr', 'difficulty': 'easy', 
     'question': 'What type of data does GDPR protect?', 
     'answers': ['Personal data', 'Weather data', 'Financial data'], 
     'correct': 0,
     'explanation': 'GDPR protects personal data.'},
    
    {'id': 3, 'skill': 'nhs_gdpr', 'difficulty': 'medium', 
     'question': 'How quickly must the NHS respond to a data access request?', 
     'answers': ['1 week', '1 month', '3 months'], 
     'correct': 1,
     'explanation': 'Organizations must respond within one month.'},
    
    {'id': 4, 'skill': 'nhs_gdpr', 'difficulty': 'medium', 
     'question': 'What must be reported to ICO within 72 hours?', 
     'answers': ['Staff holidays', 'Data breaches', 'Equipment purchases'], 
     'correct': 1,
     'explanation': 'Data breaches must be reported within 72 hours.'},
    
    {'id': 5, 'skill': 'nhs_gdpr', 'difficulty': 'hard', 
     'question': 'What is the legal basis for processing patient data for direct care?', 
     'answers': ['Consent', 'Vital interests', 'Marketing'], 
     'correct': 1,
     'explanation': 'Direct care relies on vital interests.'},
    
    {'id': 6, 'skill': 'nhs_gdpr', 'difficulty': 'hard', 
     'question': 'Maximum GDPR fine for serious breaches?', 
     'answers': ['£1 million', '£10 million', '£17.5 million or 4%'], 
     'correct': 2,
     'explanation': '£17.5 million or 4% of turnover.'},
    
    {'id': 7, 'skill': 'nhs_workflows', 'difficulty': 'easy', 
     'question': 'Primary patient record system in NHS?', 
     'answers': ['Paper only', 'Electronic Patient Records', 'Excel'], 
     'correct': 1,
     'explanation': 'Most NHS trusts use EPR systems.'},
    
    {'id': 8, 'skill': 'nhs_workflows', 'difficulty': 'easy', 
     'question': 'What does A&E stand for?', 
     'answers': ['Admissions & Exit', 'Accident & Emergency', 'Assessment'], 
     'correct': 1,
     'explanation': 'A&E is Accident & Emergency.'},
    
    {'id': 9, 'skill': 'nhs_workflows', 'difficulty': 'medium', 
     'question': 'What is the 18-week RTT target?', 
     'answers': ['Referral to Treatment', 'Recovery Time', 'Room Temperature'], 
     'correct': 0,
     'explanation': 'RTT is Referral to Treatment time.'},
    
    {'id': 10, 'skill': 'nhs_workflows', 'difficulty': 'medium', 
     'question': 'System that tracks patient flow?', 
     'answers': ['GPS', 'Patient Tracking List', 'Email'], 
     'correct': 1,
     'explanation': 'PTL manages patient flow.'},
    
    {'id': 11, 'skill': 'nhs_workflows', 'difficulty': 'hard', 
     'question': 'What is clinical coding used for?', 
     'answers': ['Passwords', 'Recording diagnoses for funding', 'Room numbers'], 
     'correct': 1,
     'explanation': 'Clinical coding is for payment and statistics.'},
    
    {'id': 12, 'skill': 'nhs_workflows', 'difficulty': 'hard', 
     'question': 'What does MDT stand for?', 
     'answers': ['Medical Data Transfer', 'Multi-Disciplinary Team', 'Maximum Dose'], 
     'correct': 1,
     'explanation': 'MDT is Multi-Disciplinary Team.'},
    
    {'id': 13, 'skill': 'data_analysis', 'difficulty': 'easy', 
     'question': 'What does a dashboard display?', 
     'answers': ['Key metrics', 'Staff photos', 'Blueprints'], 
     'correct': 0,
     'explanation': 'Dashboards display KPIs.'},
    
    {'id': 14, 'skill': 'data_analysis', 'difficulty': 'easy', 
     'question': 'Average of 10,15,20,25,30?', 
     'answers': ['15', '20', '25'], 
     'correct': 1,
     'explanation': '(10+15+20+25+30)/5 = 20.'},
    
    {'id': 15, 'skill': 'data_analysis', 'difficulty': 'medium', 
     'question': '45 out of 150 is what percentage?', 
     'answers': ['20%', '30%', '45%'], 
     'correct': 1,
     'explanation': '45/150 = 0.30 = 30%.'},
    
    {'id': 16, 'skill': 'data_analysis', 'difficulty': 'medium', 
     'question': 'Best chart for trends over time?', 
     'answers': ['Pie chart', 'Line chart', 'Word cloud'], 
     'correct': 1,
     'explanation': 'Line charts show trends.'},
    
    {'id': 17, 'skill': 'data_analysis', 'difficulty': 'hard', 
     'question': '95% bed occupancy indicates?', 
     'answers': ['Nearly full - capacity issues', 'Empty', 'Error'], 
     'correct': 0,
     'explanation': '95% means nearly full.'},
    
    {'id': 18, 'skill': 'data_analysis', 'difficulty': 'hard', 
     'question': 'What is data validation?', 
     'answers': ['Backing up', 'Checking accuracy', 'Deleting'], 
     'correct': 1,
     'explanation': 'Validation ensures quality.'}
]

SKILL_NAMES = {
    'nhs_gdpr': 'NHS GDPR & Data Protection',
    'nhs_workflows': 'NHS Workflows & Processes',
    'data_analysis': 'Healthcare Data Analysis'
}

quiz_state = {}

@app.route('/')
def home():
    html = '''
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; padding: 20px; }
        .container { max-width: 1000px; margin: 0 auto; }
        .header { background: white; padding: 30px; border-radius: 15px; box-shadow: 0 10px 30px rgba(0,0,0,0.2); margin-bottom: 30px; text-align: center; }
        .header h1 { color: #667eea; font-size: 2.5em; margin-bottom: 10px; }
        .badge { background: #4CAF50; color: white; padding: 8px 16px; border-radius: 20px; font-size: 0.9em; }
        .learner-card { background: white; padding: 25px; border-radius: 15px; box-shadow: 0 5px 20px rgba(0,0,0,0.1); margin-bottom: 20px; }
        .learner-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 15px; border-bottom: 2px solid #f0f0f0; }
        .learner-name { font-size: 1.5em; color: #333; font-weight: bold; }
        .skills-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 15px; margin: 20px 0; }
        .skill-item { background: #f8f9fa; padding: 15px; border-radius: 10px; border-left: 4px solid #667eea; }
        .skill-bar { width: 100%; height: 20px; background: #e9ecef; border-radius: 10px; overflow: hidden; margin: 8px 0; }
        .skill-fill { height: 100%; background: linear-gradient(90deg, #667eea 0%, #764ba2 100%); }
        .button { display: inline-block; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 10px 25px; border-radius: 25px; text-decoration: none; font-weight: bold; margin-top: 10px; font-size: 0.9em; }
        .stats { display: flex; gap: 15px; margin-top: 15px; }
        .stat-box { flex: 1; background: #f8f9fa; padding: 10px; border-radius: 8px; text-align: center; }
        .stat-value { font-size: 1.5em; font-weight: bold; color: #667eea; }
        .setup-box { background: #fff3cd; padding: 20px; border-radius: 10px; text-align: center; }
    </style>
    
    <div class="container">
        <div class="header">
            <h1>🏥 HealthTech Skills Academy</h1>
            <p>AI-Powered Adaptive Learning Platform</p>
            <p style="margin-top: 15px;"><span class="badge">💾 FILE-BASED STORAGE - All Progress Saved!</span></p>
        </div>
    '''
    
    if not data['learners']:
        html += '''
        <div class="setup-box">
            <h2>👋 Welcome!</h2>
            <p style="margin: 15px 0;">Create demo learners to get started!</p>
            <a href="/setup" class="button">Create Demo Learners</a>
        </div>
        '''
    else:
        for learner_id, learner in data['learners'].items():
            skills = learner['skills']
            history = learner['history']
            
            total = len(history)
            correct = sum(1 for h in history if h['correct'])
            avg_score = (correct / total * 100) if total > 0 else 0
            overall = sum(skills.values()) / len(skills) * 100
            
            html += f'''
            <div class="learner-card">
                <div class="learner-header">
                    <div>
                        <div class="learner-name">👨‍🎓 {learner['name']}</div>
                        <div style="color: #666; font-size: 0.9em;">{learner['email']}</div>
                    </div>
                    <div class="stat-value">{int(overall)}%</div>
                </div>
                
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
                        <div style="font-size: 0.85em; color: #666;">{percent}% proficient</div>
                        <a href="/quiz/{learner_id}/{skill_key}" class="button">Practice</a>
                    </div>
                '''
            
            html += f'''
                </div>
                <div class="stats">
                    <div class="stat-box">
                        <div class="stat-value">{total}</div>
                        <div style="font-size: 0.85em; color: #666;">Assessments</div>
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
            '''
    
    html += '</div>'
    return html

@app.route('/setup')
def setup():
    if not data['learners']:
        # Create demo learners
        for name, email in [('Demo Student', 'demo@healthtech.com'), ('Test User', 'test@healthtech.com')]:
            learner_id = str(data['next_id'])
            data['learners'][learner_id] = {
                'name': name,
                'email': email,
                'skills': {
                    'nhs_gdpr': 0.5,
                    'nhs_workflows': 0.5,
                    'data_analysis': 0.5
                },
                'history': []
            }
            data['next_id'] += 1
        
        save_data(data)
        
        return '''
        <style>
            body { font-family: Arial; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; display: flex; align-items: center; justify-content: center; }
            .card { background: white; padding: 50px; border-radius: 15px; text-align: center; }
            .button { display: inline-block; background: #667eea; color: white; padding: 15px 40px; border-radius: 25px; text-decoration: none; font-weight: bold; margin-top: 20px; }
        </style>
        <div class="card">
            <h1 style="color: #4CAF50;">✅ Demo Learners Created!</h1>
            <p>Data saved to learners_data.json</p>
            <a href="/" class="button">Go to Dashboard</a>
        </div>
        '''
    else:
        return '<h1>Learners already exist! <a href="/">Go to Dashboard</a></h1>'

def select_question(skill_area, skill_level):
    if skill_level < 0.4:
        difficulty = 'easy'
    elif skill_level < 0.7:
        difficulty = 'medium'
    else:
        difficulty = 'hard'
    
    suitable = [q for q in questions if q['skill'] == skill_area and q['difficulty'] == difficulty]
    return suitable[0] if suitable else questions[0]

@app.route('/quiz/<learner_id>/<skill_area>')
def quiz(learner_id, skill_area):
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
        <h1>📝 Adaptive Quiz</h1>
        <p><strong>Student:</strong> {learner['name']}</p>
        <p><strong>Skill:</strong> {SKILL_NAMES[skill_area]}</p>
        <p><strong>Level:</strong> {int(skill_level * 100)}%</p>
        <p><strong>Difficulty:</strong> <span class="badge">{question['difficulty'].upper()}</span></p>
        
        <div class="question">{question['question']}</div>
        
        <form method="POST" action="/submit/{learner_id}/{skill_area}">
    '''
    
    for idx, answer in enumerate(question['answers']):
        html += f'<label class="option"><input type="radio" name="answer" value="{idx}" required> {answer}</label>'
    
    html += '''
        <button type="submit" class="button">Submit</button>
        </form>
        <br><a href="/" style="color: #667eea;">← Back</a>
    </div>
    '''
    
    return html

@app.route('/submit/<learner_id>/<skill_area>', methods=['POST'])
def submit(learner_id, skill_area):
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
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M')
    })
    
    # SAVE TO FILE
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
        <p style="background: #4CAF50; color: white; padding: 10px; border-radius: 5px; display: inline-block;">💾 Saved to File!</p>
        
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
            <a href="/quiz/{learner_id}/{skill_area}" class="button">Next Question</a>
            <a href="/" class="button" style="background: #6c757d;">Dashboard</a>
        </div>
    </div>
    '''
    
    return html

if __name__ == '__main__':
    app.run(debug=True, port=5000)