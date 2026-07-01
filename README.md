# stress-detector
Mental health stress detection web app built with Streamlit, TF-IDF, and scikit-learn — classifies text as stressed or not stressed using NLP


Mental Health Stress Detector
A natural language processing web application that analyses text and predicts whether it shows signs of psychological stress, trained on the Dreaddit dataset — a collection of real Reddit posts from mental health communities.
How it works:
The app is powered by a Logistic Regression model trained on 2,838 Reddit posts using TF-IDF text representation. The model achieves 73.7% cross-validated accuracy and 72.5% sensitivity. TF-IDF was chosen over basic Bag of Words because it downweights common ambiguous words and upweights distinctive stress-indicating language — improving sensitivity by 5.3 percentage points.
A user pastes or types any piece of text into the input box, clicks Analyse, and the app returns an instant assessment with a probability score — for example, "Signs of stress detected — 91.2% probability."
Key finding: The strongest stress-predicting words were first-person emotional language — "im", "feel", "anxiety", "scared", "anxious" — while non-stressed posts were characterised by gratitude, positive emotion, and informational content like shared links.
Built with: Python, scikit-learn, Pandas, Streamlit
Deployed at: https://stress-detector-kingkayd.streamlit.app/
Dataset: Dreaddit — A Reddit Dataset for Stress Analysis in Social Media (Turcan & McKeown, 2019)
