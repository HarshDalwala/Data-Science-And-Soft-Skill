# two_wheeler_price_app

Run from this folder:

```bash
python -m pip install -r requirements.txt
python train_model.py
streamlit run app.py
```

Live URL: pending deployment (where required).

The CSV and trained model are already included. Training again is optional.
Test the form with 3 years / 15000 km / 150 cc / 1 owner and 8 years / 60000 km / 125 cc / 2 owners. Test invalid mileage with age 6 and 4000 km. To test missing-model handling, temporarily rename the model file, restart the app, then restore the filename.
The tree percentile range is an additional feature for Session 6, not a calibrated prediction interval.
