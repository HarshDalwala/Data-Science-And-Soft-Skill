# Session 7 — Gym Customer Churn Prediction

## Run locally
Open this folder in VS Code. Use Python 3.11 or 3.12.

```bash
python -m pip install -r requirements.txt
python run_tests.py
python -m streamlit run app.py
```
The CSV and model are included. To regenerate them in your installed environment, run `python train_gym_model.py`, then `python run_tests.py`.

The app has two tabs: Check a member and Gym overview. Enter age, visits per week, months active and monthly fee in the sidebar. The overview displays churn by fee and visits by churn status. The model is trained on synthetic data, not real gym members.

## Deploy
1. Create a public GitHub repository named `gym_churn_app`.
2. Upload the files in this folder to the repository root, including requirements.txt and the model.
3. Sign in at https://share.streamlit.io with GitHub and choose Create app.
4. Select the repository, main branch and app.py; deploy using a compatible Python version.
5. Test both tabs and the two prediction scenarios in run_tests.py (age 30, fee 1200).
6. Replace the pending URL below with your actual deployed URL and commit the README.

Live URL: pending deployment.

Browser testing and cloud deployment have not been performed.
