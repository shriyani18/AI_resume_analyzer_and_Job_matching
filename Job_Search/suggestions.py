"""Module containing job-related data and configurations"""

# Job title suggestions
JOB_SUGGESTIONS = [
    {"text": "Software Engineer", "icon": "💻"},
    {"text": "Full Stack Developer", "icon": "🔧"},
    {"text": "Data Scientist", "icon": "📊"},
    {"text": "Product Manager", "icon": "📱"},
    {"text": "DevOps Engineer", "icon": "⚙️"},
    {"text": "UI/UX Designer", "icon": "🎨"},
    {"text": "Python Developer", "icon": "🐍"},
    {"text": "Java Developer", "icon": "☕"},
    {"text": "React Developer", "icon": "⚛️"},
    {"text": "Machine Learning Engineer", "icon": "🤖"},
    {"text": "Backend Developer", "icon": "🖧"},
    {"text": "Frontend Developer", "icon": "🎨"},
    {"text": "Node.js Developer", "icon": "🌿"},
    {"text": "Angular Developer", "icon": "📐"},
    {"text": "PHP Developer", "icon": "🐘"},
    {"text": "Ruby Developer", "icon": "💎"},
    {"text": "Go Developer", "icon": "🚀"},
    {"text": "C++ Developer", "icon": "🖥️"},
    {"text": "C# Developer", "icon": "🎮"},
    {"text": "Django Developer", "icon": "🛠️"},
    {"text": "Data Analyst", "icon": "📈"},
    {"text": "Big Data Engineer", "icon": "📡"},
    {"text": "Database Administrator", "icon": "🗄️"},
    {"text": "Business Intelligence Analyst", "icon": "📊"},
    {"text": "Cloud Engineer", "icon": "☁️"},
    {"text": "AWS Engineer", "icon": "☁️🔧"},
    {"text": "Azure Engineer", "icon": "☁️🖥️"},
    {"text": "Google Cloud Engineer", "icon": "☁️📡"},
    {"text": "Network Engineer", "icon": "🔌"},
    {"text": "AI Researcher", "icon": "🧠"},
    {"text": "NLP Engineer", "icon": "🗣️"},
    {"text": "Computer Vision Engineer", "icon": "👁️"},
    {"text": "Deep Learning Engineer", "icon": "🧠📚"},
    {"text": "Cybersecurity Analyst", "icon": "🔒"},
    {"text": "Ethical Hacker", "icon": "🕵️‍♂️"},
    {"text": "Security Engineer", "icon": "🛡️"},
    {"text": "Penetration Tester", "icon": "🔍"},
    {"text": "Cryptography Engineer", "icon": "🔑"},
    {"text": "Game Developer", "icon": "🎮"},
    {"text": "Embedded Systems Engineer", "icon": "🖧⚙️"},
    {"text": "Mobile App Developer", "icon": "📱"},
    {"text": "iOS Developer", "icon": "🍏"},
    {"text": "Android Developer", "icon": "🤖"},
    {"text": "Blockchain Developer", "icon": "🔗"},
    {"text": "IoT Developer", "icon": "🌐"},
    {"text": "AR/VR Developer", "icon": "🕶️"},
    {"text": "Project Manager", "icon": "📋"},
    {"text": "Technical Writer", "icon": "✍️"},
    {"text": "QA Engineer", "icon": "✅"},
    {"text": "Scrum Master", "icon": "🔄"},
    {"text": "Support Engineer", "icon": "📞"},
    {"text": "IT Consultant", "icon": "🧑‍💼"},
    {"text": "Technical Support Specialist", "icon": "🎧"}
]

# Location suggestions
LOCATION_SUGGESTIONS = [
    # Work modes
    {"text": "Remote", "icon": "🏠", "type": "work_mode"},
    {"text": "Work from Home", "icon": "🏠", "type": "work_mode"},
    {"text": "Hybrid", "icon": "🏢", "type": "work_mode"},
    
    # States
    {"text": "Karnataka", "icon": "🗺️", "type": "state"},
    {"text": "Maharashtra", "icon": "🗺️", "type": "state"},
    {"text": "Tamil Nadu", "icon": "🗺️", "type": "state"},
    {"text": "Telangana", "icon": "🗺️", "type": "state"},
    {"text": "Delhi", "icon": "🗺️", "type": "state"},
    {"text": "Uttar Pradesh", "icon": "🗺️", "type": "state"},
    {"text": "Gujarat", "icon": "🗺️", "type": "state"},
    {"text": "Rajasthan", "icon": "🗺️", "type": "state"},
    {"text": "Kerala", "icon": "🗺️", "type": "state"},
    {"text": "West Bengal", "icon": "🗺️", "type": "state"},
    {"text": "Punjab", "icon": "🗺️", "type": "state"},
    {"text": "Haryana", "icon": "🗺️", "type": "state"},
    {"text": "Andhra Pradesh", "icon": "🗺️", "type": "state"},
    {"text": "Madhya Pradesh", "icon": "🗺️", "type": "state"},
    {"text": "Bihar", "icon": "🗺️", "type": "state"},
    
    # Example major cities
    {"text": "Bangalore", "icon": "📍", "type": "city", "state": "Karnataka"},
    {"text": "Mumbai", "icon": "📍", "type": "city", "state": "Maharashtra"},
    {"text": "Delhi", "icon": "📍", "type": "city", "state": "Delhi"},
    {"text": "Hyderabad", "icon": "📍", "type": "city", "state": "Telangana"},
    {"text": "Pune", "icon": "📍", "type": "city", "state": "Maharashtra"},
    {"text": "Chennai", "icon": "📍", "type": "city", "state": "Tamil Nadu"},
    {"text": "Noida", "icon": "📍", "type": "city", "state": "Uttar Pradesh"},
    {"text": "Gurgaon", "icon": "📍", "type": "city", "state": "Haryana"}
]

# Job types, experience, and salary ranges
JOB_TYPES = [
    {"id": "all", "text": "All Types"},
    {"id": "full-time", "text": "Full Time"},
    {"id": "part-time", "text": "Part Time"},
    {"id": "contract", "text": "Contract"},
    {"id": "internship", "text": "Internship"},
    {"id": "remote", "text": "Remote"}
]

EXPERIENCE_RANGES = [
    {"id": "all", "text": "All Levels"},
    {"id": "fresher", "text": "Fresher"},
    {"id": "1-3", "text": "1-3 years"},
    {"id": "3-5", "text": "3-5 years"},
    {"id": "5-7", "text": "5-7 years"},
    {"id": "7+", "text": "7+ years"}
]

SALARY_RANGES = [
    {"id": "all", "text": "All Ranges"},
    {"id": "0-3", "text": "0-3 LPA"},
    {"id": "3-6", "text": "3-6 LPA"},
    {"id": "6-10", "text": "6-10 LPA"},
    {"id": "10-15", "text": "10-15 LPA"},
    {"id": "15+", "text": "15+ LPA"}
]

# Helper functions
def get_cities_by_state(state_name):
    """Return list of cities for a given state"""
    return [loc for loc in LOCATION_SUGGESTIONS if loc.get("type") == "city" and loc.get("state") == state_name]

def get_all_states():
    """Return list of all states"""
    return [loc for loc in LOCATION_SUGGESTIONS if loc.get("type") == "state"]
