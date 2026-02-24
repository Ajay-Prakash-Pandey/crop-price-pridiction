# AI Crop Price Prediction (Flask + ML)

This project predicts crop prices for India using a Flask app and a lightweight ML forecasting model.

## Features
- Current crop price suggestion by crop + location
- 12-month future price prediction
- Climate-condition based adjustment
- SQLite database storage of user inputs
- Saved records reused for future predictions

## Run
1. `python -m pip install -r requirements.txt`
2. `python app.py`
3. Open `http://127.0.0.1:5000`

## Project Structure
- `app.py` - Flask app + ML logic + database flow
- `templates/` - HTML templates
- `static/` - CSS files
- `data/india_profile.json` - India profile dataset
- `AI_Crop_Price_Prediction_Project_PPT.pptx` - project presentation
