"""Pipeline skeleton for multimodal fake-profile detection.

STATUS: structure validation only. This script runs end-to-end on small
placeholder inputs to check the shape of the planned pipeline
(text branch -> image branch -> late fusion -> calibrated risk score).
It is NOT trained on real data and its outputs are NOT results.

Planned real components (see README.md):
  - Text branch: TF-IDF/logistic baseline, then transformer embeddings,
    trained on TwiBot-22 bio text.
  - Image branch: pretrained vision embeddings, real (FFHQ) vs.
    synthetic face distributions. No facial recognition / identification.
  - Fusion: late fusion with calibrated probabilities; precision/recall
    and PR-AUC emphasized over accuracy.
"""

from dataclasses import dataclass


@dataclass
class Profile:
    bio_text: str
    image_embedding: list[float]  # placeholder for pretrained vision embedding


def text_branch_score(bio_text: str) -> float:
    """Placeholder: fraction of simple deception-cue tokens present.

    Real version: trained classifier over bio-text features/embeddings.
    """
    cues = {"dm", "cashapp", "venmo", "gift", "crypto", "whatsapp"}
    tokens = {t.strip(".,!#@").lower() for t in bio_text.split()}
    if not tokens:
        return 0.0
    return len(tokens & cues) / len(tokens)


def image_branch_score(image_embedding: list[float]) -> float:
    """Placeholder: mean absolute embedding value, squashed to [0, 1].

    Real version: trained classifier over vision embeddings
    (real vs. synthetic/stock/stolen-photo indicators).
    """
    if not image_embedding:
        return 0.0
    mean_abs = sum(abs(x) for x in image_embedding) / len(image_embedding)
    return mean_abs / (1.0 + mean_abs)


def fuse(text_score: float, image_score: float, w_text: float = 0.5) -> float:
    """Late fusion of branch scores. Real version: calibrated model."""
    return w_text * text_score + (1.0 - w_text) * image_score


def risk_score(profile: Profile) -> float:
    return fuse(text_branch_score(profile.bio_text),
                image_branch_score(profile.image_embedding))


if __name__ == "__main__":
    demo_profiles = [
        Profile("photography student, Houston", [0.01, -0.02, 0.0]),
        Profile("dm me cashapp gift crypto whatsapp", [0.9, -0.8, 0.7]),
    ]
    for p in demo_profiles:
        print(f"{p.bio_text!r:45} placeholder risk score: {risk_score(p):.3f}")
    print("\nSkeleton only — not trained, not results. See README.md.")
