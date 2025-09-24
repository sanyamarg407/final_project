"""
Flask server for the Emotion Detection app.
Exposes:
- GET /           -> renders the index.html page
- GET /emotionDetector?textToAnalyze=... -> returns formatted emotion analysis
"""


from flask import Flask, request, render_template
from EmotionDetection import emotion_detector

# Creating the Flask app
app = Flask(__name__, template_folder="templates", static_folder="static")

@app.route("/")
def index():
    """Render the main page with the form."""
    return render_template("index.html")

@app.route("/emotionDetector", methods=["GET"])
def detect_emotion():
    """Analyze the provided text and return a formatted summary string.

    Accepts query parameter names used in the lab assets:
    - textToAnalyze (primary)
    - text, text_to_analyze (fallbacks)
    Returns a human-readable string, or an error message for blank input.
    """
    text = request.args.get("textToAnalyze")
    if not text:
        return "Error: No text provided.", 400

    result = emotion_detector(text)

    if result["dominant_emotion"] is None:
        return "Invalid text! Please try again!"

    response = (
        f"For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )
    return response

if __name__ == "__main__":
    # Run the development server on port 5000
    app.run(host="0.0.0.0", port=5000)
    