# Session 1 — Introduction to Computer Vision & OpenCV Setup

Install in your Anaconda environment: `pip install -r requirements.txt`.
Open `cv_first_look.ipynb` in Jupyter and choose Restart & Run All.
All seven JPG files are synthetic illustrations for testing, NOT photographs of your room or desk. Replace desk.jpg with your own phone photo and room_on_1.jpg through room_on_3.jpg and room_off_1.jpg through room_off_3.jpg with photos of the same room corner with lights on/off. Rerun the notebook to regenerate the PNG, CSV and accuracy. The threshold is fitted on these six images; the resulting accuracy is not an independent validation score.
`cv_utils.py` contains the reusable loader. `make_sample_images.py` optionally regenerates the illustrations (overwrites JPGs). Do not run it after replacing the photos.
