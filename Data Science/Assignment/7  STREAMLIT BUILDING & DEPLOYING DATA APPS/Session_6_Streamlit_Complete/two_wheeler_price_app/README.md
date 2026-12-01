# Session 6 – Deploying Streamlit App

## Task 1: Fresh environment (Python 3.11 or 3.12)
```bash
python -m venv fresh_env
```
Windows PowerShell: `fresh_env\Scripts\Activate.ps1` (or CMD: `fresh_env\Scripts\activate.bat`). macOS/Linux: `source fresh_env/bin/activate`.
```bash
python -m pip install -r requirements.txt
python train_model.py
streamlit run app.py
```
The bundled model and CSV are ready-made; retraining in the fresh environment is required by the assignment.

## Task 2: Deploy free
Create a public GitHub repository named two_wheeler_price_app. For the initial version copy app_before_update.py over app.py (keep a backup of the final app). Upload project files at repository root on main. At https://share.streamlit.io sign in with GitHub, select the repository, main branch and app.py; choose Python 3.12 if available. Deploy on the free plan without adding a card. Test 3 years, 15000 km, 150 cc, 1 owner. Replace the placeholder below with your actual URL.

Live URL: PENDING (add after deployment).

## Task 3: Break and fix
Temporarily remove the scikit-learn line from requirements.txt (requirements_broken_example.txt is an example). Commit and push. Open Manage app and inspect logs after rebuild. Capture the actual error as deploy_error.png. Restore the original requirements.txt, commit and push, then confirm predictions work. If cached dependencies prevent the error, rebuild the app and check logs; do not fabricate screenshots.

## Task 4: Live update
Restore the final app.py from your backup or this ZIP. It calculates the 10th and 90th percentiles across individual Random Forest tree predictions using NumPy. This is a heuristic range, not a calibrated prediction interval. Commit and push, wait for the live app to update and capture live_update.png.

## Status
Local model prediction checked; fresh environment installation, browser execution, GitHub and cloud deployment have not been performed here. Screenshots and live URL must come from your own deployment.
