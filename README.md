# Raag Identification and Understanding

A web app that identifies Indian classical music raags from an uploaded audio file or a recording made in the browser.

A CNN model classifies the audio into one of five raags:
- Alahiya Bilaval
- Bhup
- Malkauns
- Miyan Malhar
- Yaman Kalyan

The app also shows the audio's mel spectrogram with the pitch contour overlaid.

## Demo

### Homepage
![Homepage](demo/demo_page_1.png)

### Results
![Results](demo/demo_page_2.png)

## How to Run

You need [Docker](https://www.docker.com/products/docker-desktop/) installed and running.

```
git clone https://github.com/Gopimaguluri267/Raag_Identification.git
cd Raag_Identification
docker build -t raag-identification .
docker run -d -p 8000:8000 --name raag-app raag-identification
```

Open http://localhost:8000 in your browser.

The first build takes a few minutes. Running without Docker isn't supported, because the pinned TensorFlow version needs Python 3.8.

## Usage

- **Upload:** choose a WAV, MP3 or M4A file and click **Upload file**.
- **Record:** allow microphone access, then press record, then stop, then **Upload**, then **Predict**.

A prediction takes about 15–20 seconds.

## Notes

- Any audio gets one of the five raags above, even if it isn't one of them.
- The app uses Flask's development server. It's meant for running locally, not for public hosting.

## Project Structure

- `main.py`: Flask app and routes
- `model.py`: CNN model and prediction
- `features.py`: mel spectrogram and pitch contour plot
- `convertWAV.py`: converts browser recordings to WAV
- `config.py`: app settings
- `templates/`, `static/`: web pages, styles, scripts and the model weights
