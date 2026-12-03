# The Router's Alibi — one line, gate 1-140 chars (135).
# Judge criteria (competition.yaml, in order): K1 router's excuse for the drop
# at the worst moment; K2 real turn/misdirection; K3 router as a person with a
# flimsy excuse; K4 fresh; K5 lands for a general reader.
# Chosen over the microwave-jealousy and fridge-union candidates: the custody
# battle over channel 6 swerves hardest (K2) and is the freshest angle (K4).
import os

TEXT = "I dropped you mid-job-interview because your neighbour's baby monitor and I have been in a custody battle over channel 6 since Tuesday."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
