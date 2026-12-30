COMPUTER VISION ASSESSMENT M10-A1 — SECTION B: PRACTICAL CODING

This folder is a standalone package containing all four Section B Python programs,
their sample input files, processed outputs, CSV results, and verification logs.
All output images in outputs/ were created by running the image-processing code
on the included samples. Output previews are not screenshots of OpenCV windows.

SETUP
1. Extract the ZIP. Open CV_Assessment_Section_B in VS Code.
2. Use Python 3.10–3.13. In the terminal, run:
   python -m pip install -r requirements.txt
3. Use GUI-enabled opencv-python (not opencv-python-headless) for live windows.

TASK 1: Food Image Loader and Inspector
   python food_image_loader.py
   Input: inputs/food_biryani.jpg
   Outputs: outputs/grayscale_food.jpg, B1_console.txt
   Prints height, width and channels, displays original and grayscale images,
   and handles an unreadable file gracefully.

TASK 2: Menu Photo Resizer and Colour Channel Analyser
   python menu_photo_analyser.py
   Input: inputs/food_biryani.jpg
   Outputs: menu_resized.jpg, blue_channel.png, green_channel.png, red_channel.png
   Prints the B/G/R mean intensities and dominant mean channel.

TASK 3: Packaging Label Transformer and Edge Scanner
   python packaging_label_transformer.py
   Input: inputs/food_packaging.jpg
   Outputs: label_rotated.jpg, label_cropped.jpg, label_flipped.jpg, label_edges.jpg
   Rotates clockwise, crops the lower-right quadrant, flips horizontally,
   applies Gaussian blur and Canny, and displays intermediate images.

TASK 4: Live Delivery Agent Face Verifier
   python delivery_agent_verifier.py
   Input: default webcam (camera index 0)
   Press s to save outputs/agent_snapshot.jpg, and q to quit.
   Haar cascade uses minNeighbors=6 and minSize=(80,80).
   A green bounding box and assessment label "Agent Detected" are displayed.
   Face detection does not establish the person's identity.

   OFFLINE SAMPLE MODE (extra demonstration; not a substitute for webcam):
   python delivery_agent_verifier.py --demo-image
   Input: inputs/sample_face.jpg
   Output: outputs/face_demo_detected.jpg — annotated with "Face Detected (Demo)".
   The offline demonstration uses the bundled Matplotlib example portrait
   grace_hopper.jpg; it is not a photo of a delivery agent or a webcam snapshot.

RUN ALL SAMPLE TASKS WITHOUT WINDOWS
   python run_all_samples.py
   python tests/verify_section_b.py
   The second command verifies image operations, actual static face detection,
   and simulated camera/keyboard control flow. It does not test a physical webcam.

PERSONAL INPUTS AND ASSESSMENT SCREENSHOTS
   Food and packaging inputs are synthetic sample illustrations generated for
   testing. Use your own food and packaging photos for submission.
   You can pass an alternative image path to Tasks 1–3, for example:
   python food_image_loader.py "C:/Photos/my_food.jpg"
   The output is saved in outputs/ regardless of the current working directory.
   For a suitable packaging photo, ensure the nutrition label is in the
   lower-right quadrant after the 90-degree clockwise rotation and is mirrored
   if a horizontal flip is intended to restore text direction.
   Take actual screenshots of the OpenCV windows and console output using
   Win+Shift+S. Save B1_output.png, B2_output.png, B3_output.png, B4_output.png.
   Task 4 requires a real webcam and a consented subject; save agent_snapshot.jpg.
   Actual GUI-window screenshots and a personal webcam snapshot are not included.
