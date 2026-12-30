from pathlib import Path
import json
import numpy as np
import keras
from PIL import Image
ROOT=Path(__file__).parent
NAMES=['airplane','automobile','ship','truck']
def load_model():
 p=ROOT/'vehicle_tl_model.keras'
 return keras.models.load_model(p if p.exists() else ROOT/'baseline_vehicle.keras')
def predict_image(pil_image,model=None):
 model=load_model() if model is None else model
 cfg=json.loads((ROOT/'preprocessing.json').read_text()) if (ROOT/'preprocessing.json').exists() else {'size':32,'vgg':False}
 x=np.asarray(pil_image.convert('RGB').resize((cfg['size'],cfg['size']),Image.Resampling.BILINEAR),dtype=np.float32)[None]
 x=keras.applications.vgg16.preprocess_input(x) if cfg['vgg'] else x/255
 p=model.predict(x,verbose=0)[0];return NAMES[int(p.argmax())],dict(zip(NAMES,map(float,p)))
