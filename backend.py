from unittest import result

from flask import Flask, json, jsonify, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
import requests
from werkzeug.security import generate_password_hash
# login system
from werkzeug.security import check_password_hash
from datetime import datetime
from flask import session
import re
from dotenv import load_dotenv
import os
from urllib.parse import quote_plus
import json

load_dotenv()

API_KEYS = [
    os.getenv("API_KEY_1"),
    os.getenv("API_KEY_2"),
    os.getenv("API_KEY_3"),
    os.getenv("API_KEY_4"),
    os.getenv("API_KEY_5"),
]

def generate_with_fallback(payload):
    url = "https://openrouter.ai/api/v1/chat/completions"

    for api_key in API_KEYS:

        if not api_key:
            continue

        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }

        try:
            response = requests.post(url, headers=headers, json=payload, timeout=30)

            if response.status_code == 200:
                print(f"✅ Using key: {api_key[:12]}...")
                return response.json()

            print(f"❌ Key failed ({response.status_code})")

        except Exception as e:
            print(e)

    return None

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# app.secret_key = os.environ.get('SECRET_KEY', 'your_secret_key')  # Use
app.secret_key="nomaanshaik"


db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
@app.route('/')
def home():
    outputs=0
    if 'username' in session:
        print(session['username'])
        return render_template("index.html", outputs=session['username'])
    return render_template("index.html")

@app.route('/first_page')
def first_page():
    outputs = session.get('username')
    return render_template(
        'first_page.html',
        outputs=outputs
    )

@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        print("STEP 1")

        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        print("STEP 2")

        hashed_password = generate_password_hash(password)

        print("STEP 3")

        new_user = User(
            username=username,
            email=email,
            password=hashed_password
        )

        print("STEP 4")

        db.session.add(new_user)
        db.session.commit()

        print("STEP 5")

        return redirect(url_for("login"))

    return render_template("signup.html")

@app.route('/login', methods=['GET', 'POST'])
def login():
    outputs=0

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            session['username'] = user.username
            flash('Login successful!', 'success')
            return redirect(url_for('first_page'))  # Redirect to the first page after successful login

        else:
            flash('Invalid username or password.', 'error')
            return redirect(url_for('signup'))  # Redirect to signup page if login fails

    # GET request
    return render_template('login.html')


# @app.route('/plan_trip', methods=['GET', 'POST'])
# def plan_trip():
#     location = request.form.get('Location')
#     destination = request.form.get('Destination')
#     destination_type = request.form.get('DestinationType')
#     trip_type = request.form.get('TripType')
#     group_size = request.form.get('GroupSize')
#     duration = request.form.get('Duration')
#     budget = request.form.get('Budget')
    
#     system_prompt = f"""
# You are Wandr AI, an expert travel planner.

# Create a personalized {duration}-day itinerary.

# Traveler:
# - From: {location}
# - Destination: {destination}
# - Destination Type: {destination_type}
# - Trip Type: {trip_type}
# - Group Size: {group_size}
# - Budget: {budget}

# Requirements:
# - Match the destination type, budget, trip type, and group size.
# - Recommend attractions, hidden gems, hotels, restaurants, local transport, shopping, and local food.
# - Include estimated daily costs.
# - Add travel tips, safety advice, cultural etiquette, and packing suggestions.

# Return ONLY valid JSON using this structure:

# {{
#   "summary": "",
#   "budget": {{
#     "hotel": "",
#     "food": "",
#     "transport": "",
#     "activities": "",
#     "total": ""
#   }},
#   "days": [
#     {{
#       "day": 1,
#       "morning": "",
#       "afternoon": "",
#       "evening": ""
#     }}
#   ],
#   "hotels": [],
#   "restaurants": [],
#   "tips": [],
#   "packing": []
# }}

# Return only JSON."""
#     url="https://openrouter.ai/api/v1/chat/completions"

#     headers = {
#                 "Authorization":f"Bearer {key}",
#                 "Content-type":"application/json"
#             }

#     payload = {
#                 "model":"deepseek/deepseek-chat",
#                 "messages":[
#                     {"role":"system","content":system_prompt},
#                     {"role":"user","content":"Generate a personalized travel itinerary based on the traveler profile provided."}
#                 ],
#                 "temperature":0.7,
#                 "max_tokens": 1000
#             }

#     response = requests.post(url, headers=headers, json=payload)
#     if response.status_code == 200:
#                 result  = response.json()
#                 # print(result['choices'][0]['message']['content'])
#                 itinerary = result['choices'][0]['message']['content']

#                 with open("trip_plan.txt","w",encoding="utf-8") as f:
#                     f.write(itinerary)

#                 print(itinerary)
        
#     return render_template('plan_trip.html')

@app.route('/plan_trip', methods=['GET', 'POST'])
def plan_trip():

    if request.method == "POST":

        location = request.form.get('Location')
        destination = request.form.get('Destination')
        destination_type = request.form.get('DestinationType')
        trip_type = request.form.get('TripType')
        group_size = request.form.get('GroupSize')
        duration = request.form.get('Duration')
        budget = request.form.get('Budget')

        
        system_prompt = f"""
                    You are Wandr AI, an expert travel planner.

                    Create a personalized {duration}-day itinerary.

                    Traveler:
                    - From: {location}
                    - Destination: {destination}
                    - Destination Type: {destination_type}
                    - Trip Type: {trip_type}
                    - Group Size: {group_size}
                    - Budget: {budget}

                    Requirements:
                    - Match the destination type, budget, trip type, and group size.
                    - Recommend attractions, hidden gems, hotels, restaurants, local transport, shopping, and local food.
                    - Include estimated daily costs.
                    - Add travel tips, safety advice, cultural etiquette, and packing suggestions.
                    - Correct and valid google link for the image of the destination.

                    Return ONLY valid JSON using this structure:

                    {{
                    "image_url": "",
                    "summary": "",
                    "budget": {{
                        "hotel": "",
                        "food": "",
                        "transport": "",
                        "activities": "",
                        "total": ""
                    }},
                    "days": [
                        {{
                        "day": 1,
                        "morning": "",
                        "afternoon": "",
                        "evening": ""
                        }}
                    ],
                    "hotels": [],
                    "restaurants": [],
                    "tips": [],
                    "packing": []
                    }}
                    Return ONLY valid JSON.

Do NOT wrap the response in ```json.

Do NOT include markdown.

Do NOT include any explanation.
strictly adhere to the JSON structure provided.

Ensure the JSON is complete and valid.
                    """
        # url = "https://openrouter.ai/api/v1/chat/completions"

        # headers = {
        #     "Authorization": f"Bearer {key}",
        #     "Content-Type": "application/json"
        # }

        payload = {
            # "model": "deepseek/deepseek-chat",
            "model": "openai/gpt-oss-20b:free",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": "Generate a personalized travel itinerary."}
            ],
            "temperature": 0.7,
            "max_tokens": 2000
        }

        # response = requests.post(url, headers=headers, json=payload)

        # if response.status_code == 200:

            # result = response.json()
        result = generate_with_fallback(payload)

        if result is None:
                return "All API keys failed."
        # if result.response_code != 200:
        itinerary = result["choices"][0]["message"]["content"]
            # AI response (JSON string)
        itinerary = result["choices"][0]["message"]["content"]
        itinerary = re.sub(r"^```json\s*", "", itinerary.strip())
        itinerary = re.sub(r"^```\s*", "", itinerary)
        itinerary = re.sub(r"\s*```$", "", itinerary)
            
        print("img url",itinerary[itinerary.find('"image_url"') + 12:itinerary.find('"summary"') - 3])

        try:
                # Convert JSON string to Python dictionary
                trip = json.loads(itinerary)

                return render_template(
                    "result.html",
                    trip=trip,
                    destination=destination
                )

        except json.JSONDecodeError:

                return f"""
                <h2>AI did not return valid JSON.</h2>
                <pre>{itinerary}</pre>
                """

    return render_template("plan_trip.html")

@app.route('/result')
def result():
    return render_template("result.html")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
    