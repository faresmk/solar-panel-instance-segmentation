# PANEL_SCAN

Two-page Reflex app. `/` explains the project (dataset, pipeline, model
numbers); `/predict` uploads a 400×400 tile, runs the model, and shows panels
outlined + counted, with the annotated PNG and polygon coordinates JSON as
downloads.

Uses the YOLOv8-seg model trained in `../../02_train.ipynb`, exported to
`../../app_model/best.pt`.

## Run

```bash
workon dev-apps   # or: pip install -r requirements.txt in your own env
cd app/solarapp
reflex run
```

Open http://localhost:3000 (project page) and http://localhost:3000/predict.

## Layout

- `solarapp/inference.py` — model load + `predict()` + `draw_panels()`. No
  Reflex code here on purpose, so tiling/SAHI for big images can be added
  later without touching the UI. `MODEL_PATH`, `DEVICE` (auto-detected the
  same way as `02_train.ipynb`: cuda → mps → cpu) and `IMGSZ` (must match
  training, currently `416`) are editable constants at the top.
- `solarapp/state.py` — upload handling + prediction state, shared by pages.
- `solarapp/theme.py` — the "electric robot terminal" color/font constants,
  used by both pages so the look stays one system.
- `solarapp/components.py` — shared nav bar, page shell, stat tile.
- `solarapp/pages/home.py` — page 1: what the project is, how it works, real
  dataset/model numbers.
- `solarapp/pages/predict.py` — page 2: upload, run, inspect, download.
- `solarapp/solarapp.py` — entrypoint: loads the model once at startup,
  registers both routes.

## Notes

- Only exactly 400×400 PNG/JPG images are accepted (any color mode — RGBA,
  palette, grayscale, CMYK — gets normalized to RGB before the size check and
  before inference); anything not 400×400 is rejected with a clear message.
- A 400×400 tile is a single shot for the model (no tiling needed at this
  size); that's the seam `inference.py` is built to grow from for SAHI on
  larger images.
- `IMGSZ` in `inference.py` must stay in sync with whatever imgsz
  `02_train.ipynb` actually trained at — it changes detection confidences and
  can flip borderline panels in or out of the count.
