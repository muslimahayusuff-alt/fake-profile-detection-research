# Literature notes

Verified references only. Each entry was checked against its source page before being added. Notes are reading notes, not summaries of record — check the originals before citing.

## Datasets

- **Feng, S., Tan, Z., Wan, H., et al. (2022). TwiBot-22: Towards Graph-Based Twitter Bot Detection.** NeurIPS 2022, Datasets and Benchmarks Track. arXiv:2206.04564. https://arxiv.org/abs/2206.04564
  - Large graph-based Twitter bot detection benchmark; diversified entities/relations; weak-supervision annotation. Planned use: bio-text branch. Caveat: bot ≠ human-operated deceptive profile.

- **Karras, T., Laine, S., & Aila, T. (2019). A Style-Based Generator Architecture for Generative Adversarial Networks.** CVPR 2019. arXiv:1812.04948. https://arxiv.org/abs/1812.04948
  - Introduces FFHQ: 70,000 high-quality face images at 1024×1024, wide variation in age, ethnicity, background, accessories. Planned use: real-face distribution for image branch. Note FFHQ's own terms: not intended for facial-recognition development — consistent with this project's no-identification safeguard.

## Problem context

- **Federal Bureau of Investigation. Financially Motivated Sextortion.** https://www.fbi.gov/how-we-can-help-you/common-frauds-and-scams/sextortion/financially-motivated-sextortion
  - Defines the crime pattern: predators pose as someone else online, coerce explicit images, then demand payment under threat of release. Documents fake-profile use, including purchased/hacked accounts and fabricated personas.

- **BBC. *Blackmailed: The Sextortion Killers* (documentary).**
  - Motivation for this thesis. Cited as motivation only, not as evidence.

## To read / verify before adding

- Multimodal fake-account detection prior work (text + image fusion) — candidates to be verified before listing.
- Synthetic-face detection methods and their failure modes under distribution shift.
- Platform trust-and-safety intervention design: friction, warnings, and human review of risk signals.
