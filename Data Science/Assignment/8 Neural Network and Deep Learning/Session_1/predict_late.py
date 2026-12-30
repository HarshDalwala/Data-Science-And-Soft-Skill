import json
import math
import argparse
from pathlib import Path

def predict_late(distance_km, items_count, rain, prep_minutes):
    with open(Path(__file__).with_name("late_neuron.json")) as f:
        model = json.load(f)
    x = [distance_km, items_count, rain, prep_minutes]
    z = sum((v-m)/s*w for v,m,s,w in zip(x, model["mean"], model["scale"], model["weights"])) + model["bias"]
    probability = 1/(1+math.exp(-max(-700,min(700,z))))
    return "Late" if probability >= 0.5 else "On time"

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("distance_km", type=float)
    parser.add_argument("items_count", type=int)
    parser.add_argument("rain", type=int, choices=[0,1])
    parser.add_argument("prep_minutes", type=float)
    args = parser.parse_args()
    print(predict_late(args.distance_km, args.items_count, args.rain, args.prep_minutes))
