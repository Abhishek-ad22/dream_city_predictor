
# Dream City Predictor 🏙️

Quick-start project generated for you.

## What's inside
- `dream_city_dataset.csv` — dataset used for training
- `model.pkl`, `label_encoder.pkl` — trained model and label encoder
- `app.py` — Flask web app
- `templates/index.html`, `static/style.css` — frontend
- `streamlit_app.py` — optional Streamlit demo
- `train.py` — re-train script
- `requirements.txt` — Python dependencies

## Setup (recommended: virtual env)
```bash
pip install -r requirements.txt
```

## Run Flask
```bash
python app.py
```
Open http://127.0.0.1:5000/

## Run Streamlit
```bash
streamlit run streamlit_app.py
```

## Re-train with your own data
Update `dream_city_dataset.csv` (must contain columns:
`budget, tech, social, nature, workaholic, food, travel, Dream City`) then:
```bash
python train.py
```
This will print accuracy and overwrite `model.pkl` and `label_encoder.pkl`.
