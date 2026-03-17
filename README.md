# 🌆 Piece be Steel: The Lagos Stillness Pipeline

**Quantifying the inverse correlation between urban noise and deep work in one of the loudest cities on earth.**

![Lagos Stillness Chart](lagos_stillness_chart.png)

## 📖 The Narrative

There is a specific frequency to Lagos. It begins at 5:30 AM with the blare of a Danfo horn on the Mainland, layers into the growl of diesel generators, and crescendos into the kinetic gridlock of the Island commute. We call it "the hustle." Neurologically speaking, it is a DDoS attack on the human brain.

This project is a localized ETL (Extract, Transform, Load) pipeline built to quantify a truth every engineer and writer in Lagos knows: **We do not work during the day. We survive the day. We work at night.**

By pulling live traffic delay data and environmental proxies, and contrasting them against developer productivity, this pipeline calculates the "Stillness Multiplier", proving mathematically that the architecture of our progress is built at 2:00 AM.

Read the full essay on [Substack](https://cuukie.substack.com/)

## 🛠️ The Tech Stack (Vibe Coding Architecture)

- **Language:** Python 3.13
- **Extraction:** `requests` (Google Maps Directions API, Open-Meteo Air Quality API)
- **Transformation & Analytics:** DuckDB (In-memory SQL engine)
- **Visualization:** Pandas, Matplotlib, Seaborn
- **Environment Security:** `python-dotenv`

## ⚙️ The Pipeline Workflow

1. **The Noise Proxy:** Pings the Google Maps API across 24 hours to map the bidirectional flow of the Third Mainland Bridge, Oshodi, and Lekki.
2. **The Generator Proxy:** Pings the Open-Meteo API to measure PM2.5 emissions (tracking diesel grid reliance).
3. **The Stillness Proxy:** Overlays modeled developer activity (GitHub commits).
4. **The Canvas:** Renders a 24-hour dark-themed visualization tracking the exact hour the city flatlines and deep work spikes.

## 🚀 How to Run This Locally

### 1. Clone the Repository

```bash
git clone https://github.com/praisecookie/piece-be-steel-etl.git
cd piece-be-steel-etl
```

### 2. Set Up the Environment

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Secure the Vault (.env)

Create a `.env` file in the root directory and add your Google Maps API key (Open-Meteo requires no key):

```bash
GOOGLE_MAPS_API_KEY=your_google_maps_key_here
```

### 4. Run the Modules

To view the current real-time snapshot in your terminal:

```bash
python analyze.py
```

To generate the 24-hour forecast and render the chart:

```bash
python forecast_24h.py
python visualize.py
```

---

## ✍🏽 Author

Cookie 🎀  
Data Scientist, Engineer, and Writer at [Binary, Syntax, and Bloom...🎀](https://cuukie.substack.com/).
