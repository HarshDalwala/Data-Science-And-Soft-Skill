M10-A1 COMPUTER VISION ASSESSMENT — SECTION D: AI-AUGMENTED LEARNING

This is a standalone package. It includes the original ChatGPT-generated
Python program, the source prompt, supporting synthetic food inputs, and
clearly labelled AI reference outputs. The assessment explicitly requires
the student to test and correct the AI code without AI assistance in Step 2.

SETUP
1. Extract the ZIP and open CV_Assessment_Section_D in VS Code.
2. Install dependencies using Python 3.10–3.13:
   python -m pip install -r requirements.txt

STEP 1 — ORIGINAL AI PROGRAM
   python Section_D/ai_original.py
The program loads the default biryani sample, resizes to 300x300, converts
to grayscale, uses a 5x5 Gaussian blur and Canny edge detection, counts
edge pixels and shows both results side by side in one window.
It saves Section_D/ai_edge_output.jpg.
The assessment prompt is preserved in Section_D/AI_Prompt_Record.txt.
The exact original AI code is kept unchanged from the previous delivery.

To inspect the included AI reference demonstration without GUI windows:
   python run_ai_demo.py
This runs the original program on both synthetic food samples and puts the
edge maps, side-by-side image previews and console logs in their respective
outputs/ subfolders, with a reference CSV. These are AI sample results,
not screenshots, independent student tests or independent corrections.

STEP 2 — COMPLETE INDEPENDENTLY (WITHOUT AI)
Use two suitable food photos. The supplied inputs are synthetic fixtures
for demonstration; you can use your own high-texture and low-texture photos.
Run the original program yourself for both photos:
   python Section_D/ai_original.py "inputs/food_biryani.jpg"
   python Section_D/ai_original.py "inputs/food_soup.jpg"
Each execution overwrites ai_edge_output.jpg. Save the first result or
a screenshot before the second run. Record your actual findings.
Follow Section_D/Independent_Debugging_Worksheet.txt.

Windows Command Prompt, copy the original code to a new file:
   copy Section_D\ai_original.py Section_D\ai_corrected.py
On macOS/Linux:
   cp Section_D/ai_original.py Section_D/ai_corrected.py
Make your own improvement, test it again with both images, and write
your own 3–4 line note about the change and why it was necessary.
Do not change or rename the original source file.
No corrected code or completed student explanation is supplied, because
Step 2 is explicitly required to be completed independently.

SUBMISSION
- AI_Prompt_Record.txt
- ai_original.py
- Your independently created ai_corrected.py
- Your own 3–4 line explanation
- Your actual program-output screenshots as required.
Capture desktop windows with Win+Shift+S or your screenshot tool.
Supplied side-by-side image previews are generated outputs, not GUI screenshots.
