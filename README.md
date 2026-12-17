# Multimodal Detection of Fake Social Media Profiles

### With an application to sextortion prevention

**Status: proposal stage.** Master's thesis research, Spring 2027, University of Houston–Downtown. Advisor: Dr. Kendra Mhoon. This repository documents the research design, data plan, and ethics safeguards. It contains **no results yet** — nothing here should be read as a finding.

## Why this research

Watching the BBC documentary *Blackmailed: The Sextortion Killers* hit close to home because I am from Nigeria. Financially motivated sextortion often begins with a fake profile: predators pose as someone else online, build trust quickly, coerce victims into sending explicit images, then demand payment under threat of release (FBI, "Financially Motivated Sextortion"). If platforms can detect deceptive profiles earlier — before harm happens — some of that harm is preventable. That is the problem this thesis takes on.

My broader research is based on social media trust, deception, and mental health, and how social media companies can better create systems to protect both consumers and businesses using their platforms. This project is the applied edge of that agenda: trust and safety as a design problem, not only a moderation problem.

## Research question

Can combining signals from profile **bio text** and **profile image** detect fake social media profiles more reliably than either signal alone — and what would a platform need to act on such a detector responsibly?

Sub-questions:

1. Which bio-text signals (language patterns, claimed identity cues, contact/monetization cues) distinguish fake from genuine profiles?
2. Which image signals (synthetic/stock/stolen-photo indicators) distinguish them?
3. Does fusion of the two modalities improve detection enough to justify its cost and false-positive risk?
4. What error trade-offs are acceptable when a false positive can silence a genuine user and a false negative can leave a predator in place?

## Proposed approach

- **Text branch:** features/embeddings from bio text; classical baselines first (logistic regression on TF-IDF), then transformer embeddings if data size supports them.
- **Image branch:** embeddings from a pretrained vision model; synthetic-face indicators explored against known real vs. generated face distributions. No facial recognition or identity matching — the target is *deceptiveness of the profile*, not who a person is.
- **Fusion:** late fusion of branch scores with calibrated probabilities, evaluated against each branch alone.
- **Evaluation:** precision/recall and PR-AUC emphasized over raw accuracy (fake profiles are the minority class); calibration and error analysis by profile type; explicit false-positive cost discussion.

## Data plan

No single public dataset pairs bio text, profile image, a fake/genuine label, and a sextortion label. The plan therefore triangulates:

| Component | Planned source | Role |
|---|---|---|
| Bio text + fake/genuine labels | TwiBot-22 (Feng et al., NeurIPS 2022) | Text-branch training/evaluation |
| Real face images | FFHQ (Karras et al., CVPR 2019) | Real-image distribution |
| Synthetic face images | Generated faces (StyleGAN-family outputs) | Synthetic-image distribution |
| Sextortion-specific profiles | **No public dataset exists** | Treated as a limitation; possible partnership/IRB route to be discussed with advisor |

Known limitations of this plan, stated up front:

- Bot labels (TwiBot-22) are a proxy for, not identical to, human-operated deceptive profiles used in sextortion.
- Real-vs-synthetic face classification is a proxy for stolen/stock photo use; many fake profiles use real photos of other people, which this branch cannot catch.
- The sextortion subset has no public dataset, so claims must stay at the level of *fake-profile detection with an application to* sextortion prevention — not sextortion detection itself.

## Ethics and privacy safeguards

- No scraping of private accounts; only public benchmark data under its license/terms.
- No facial recognition, no identity inference, no attempt to identify or contact any individual.
- No collection of explicit imagery, ever. The research targets profile-level deception signals only.
- Any future human-subjects or platform-partner data would go through IRB review first.
- Detector outputs are framed as risk signals for human review, not automated bans — false positives harm genuine users, including people protecting their own safety with pseudonymous profiles.

## Roadmap

- [x] Research question and data plan (this document)
- [ ] Literature review (`literature-notes.md`, in progress)
- [ ] Text-branch baseline on TwiBot-22
- [ ] Image-branch baseline (FFHQ vs. synthetic faces)
- [ ] Fusion model and error analysis
- [ ] Thesis write-up, Spring 2027

## Repository contents

- `literature-notes.md` — verified references and reading notes
- `src/pipeline_skeleton.py` — clearly-labelled pipeline skeleton (runs end-to-end on placeholder inputs to validate structure; **not** trained on real data)

## References

See `literature-notes.md`.
