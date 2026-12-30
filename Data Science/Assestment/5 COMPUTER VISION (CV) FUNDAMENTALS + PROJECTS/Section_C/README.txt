M10-A1 COMPUTER VISION ASSESSMENT — SECTION C
Mini capstone: Food Delivery Image Quality Inspector

Standalone Section C project. All inputs, generated outputs, source code and
verification files are contained in this folder. No Section B files are needed.

SETUP
1. Extract the ZIP and open CV_Assessment_Section_C in VS Code.
2. Use Python 3.10–3.13, then install:
   python -m pip install -r requirements.txt
3. Run:
   python food_quality_inspector.py

MENU OPTIONS
1. Load and inspect image: enter an image path (or press Enter for the biryani
   sample). Prints height, width, channels; displays original and grayscale;
   saves <original_name>_gray.jpg.
2. Resize and analyse colour channels: resizes to 256x256 using INTER_AREA,
   splits and displays B/G/R and writes their average intensities to CSV.
3. Apply transformation pipeline: choose a rotation angle in degrees.
   Displays rotation, central 60% of width and height crop, and horizontal flip.
4. Run edge-based quality scan: Gaussian blur (5x5), Canny edges, exact count
   using countNonZero. Greater than 5000 produces "High texture (good detail)";
   otherwise (including exactly 5000) "Low texture (may need re-shoot)".
   The edge-count rule is the specified coursework heuristic, not food quality,
   freshness or safety validation. Image size and lighting influence results.
5. Exit. After every operation the menu is displayed again.

INPUT
inputs/food_biryani.jpg: synthetic high-texture food image.
inputs/food_soup.jpg: synthetic low-texture food image.
Replace or supplement these with suitable real food photographs.
inputs/make_sample_inputs.py recreates the synthetic fixtures (overwrites them).

OUTPUTS
The outputs/food_biryani/ and outputs/food_soup/ folders each contain the
saved grayscale image, resized image, three individual channels, rotated,
central cropped, flipped and edge map images; channel_analysis.csv,
quality_report.csv and console_output.txt. Output filenames are grouped under
the input image stem so processing the other sample does not overwrite them.
outputs/sample_results.csv summarises both quality results.
outputs/output_preview.png is a preview of the actual saved results,
not a screenshot of a program window.

REPRODUCE THE SAMPLE RUNS AND VERIFY
   python run_all_samples.py
   python tests/verify_section_c.py
These run in headless mode, so OpenCV windows are not presented. Sample rotations
use 30 degrees. To use your own images and view the named windows, run the
regular menu program without --no-gui.

ASSESSMENT SCREENSHOTS
Use Windows Win+Shift+S or your normal screenshot tool while the actual menu
and OpenCV result windows are visible. Capture the output for every option.
The supplied previews and console logs are genuine saved sample results but
are not desktop-window screenshots. Real desktop-window verification remains
pending.
