from flask import Flask 
fp = Flask("Final Project")

@fp.route('/')
def emotion_detector():
    return "Final project"

if name == "main":
    fp.run(debug=True)
    