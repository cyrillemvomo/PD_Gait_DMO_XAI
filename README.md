# 🚶‍♂️ Gait-Related Digital Mobility Outcomes in Parkinson’s Disease: New Insights into Convergent Validity?

This repository contains the resources required to reproduce the analyses and results presented in the paper:

**Mvomo, C. E., Bedime, J., Leibovich, D., Guedes, C., Potvin-Desrochers, A., Dixon, P. C., Awai Easthope, C., & Paquette, C. (2026).**
*Gait-Related Digital Mobility Outcomes in Parkinson’s Disease: New Insights into Convergent Validity?*

📖 **If you use any material from this repository, please cite the work above.**

---

## 🔍 Overview

This repository provides the computational framework used in the study to:

* 🧠 Characterize Parkinson's disease dysfunction during gait.
* 📊 Calculate the Attractor Complexity Index (ACI).
* 🤖 Train deep learning models linking digital mobility outcomes to clinical severity.
* 🔗 Investigate how disease-related neural mechanisms influence clinical convergence using Tracing Gradient Descent (TracIn).

---

## 📂 Repository Structure

The main files of the repository are located in the root directory:

* [OrT_CVA.mat](https://github.com/cyrillemvomo/PD_Gait_DMO_XAI/blob/main/OrT_CVA.mat)
* [Code.py](https://github.com/cyrillemvomo/PD_Gait_DMO_XAI/blob/main/Code.py)
* [TuningProcedure.md](https://github.com/cyrillemvomo/PD_Gait_DMO_XAI/blob/main/TuningProcedure.md)

---

## 💻 Code

### 🧠 Ordinal Trend Canonical Variate Analysis (OrT-CVA)

OrT-CVA was applied using the **GCVA-PCA toolbox**.

Requirements:

* GCVA-PCA toolbox
  [https://www.nitrc.org/projects/gcva_pca](https://www.nitrc.org/projects/gcva_pca)

* MATLAB
  [https://www.mathworks.com/help/install/ug/install-products-with-internet-connection.html](https://www.mathworks.com/help/install/ug/install-products-with-internet-connection.html)

* SPM12
  [https://www.fil.ion.ucl.ac.uk/spm/software/spm12/](https://www.fil.ion.ucl.ac.uk/spm/software/spm12/)

The full OrT-CVA analysis pipeline used in the study is available here:

👉 [OrT_CVA.mat](https://github.com/cyrillemvomo/PD_Gait_DMO_XAI/blob/main/OrT_CVA.mat)

The resulting statistical brain map is publicly available on NeuroVault:

🧠 [https://neurovault.org/collections/MFZKQGET/](https://neurovault.org/collections/MFZKQGET/)

---

### 📈 Attractor Complexity Index (ACI)

The computation of nonlinear gait complexity metrics relies on established implementations:

* Rosenstein algorithm implementation
  [https://github.com/SjoerdBruijn/LocalDynamicStability](https://github.com/SjoerdBruijn/LocalDynamicStability)

* Global False Nearest Neighbours and Average Mutual Information methods
  [https://github.com/danm0nster/mdembedding](https://github.com/danm0nster/mdembedding)

These methods were used to estimate embedding parameters and compute local dynamic stability metrics from lower-back inertial sensor signals.

---

### 🤖 Convolutional Neural Networks (CNNs)

Deep convolutional neural networks were used to model the relationship between digital mobility outcomes and clinical motor severity.

Key details:

* Due to the large number of trained models (Leave-One-Subject-Out cross-validation combined with nested 4-fold cross-validation), trained weights are not included.
* Full training and evaluation code is provided.

Training code:

👉 [Code.py](https://github.com/cyrillemvomo/PD_Gait_DMO_XAI/blob/main/Code.py)

Hyperparameter search space and tuning details:

👉 [TuningProcedure.md](https://github.com/cyrillemvomo/PD_Gait_DMO_XAI/blob/main/TuningProcedure.md)

Additional training details:

* 🔁 Hyperparameters were optimized through nested cross-validation.
* ⚖️ Class weighting was applied during training when deemed beneficial by the nested cross-validation pipeline.

---

### ⤴️ TracIn

Influence analysis in this study was conducted using **Tracing Gradient Descent (TracIn)**.

Implementation used:

[https://github.com/frederick0329/TracIn/tree/master](https://github.com/frederick0329/TracIn/tree/master)

---

## 🗄️ Data Availability

### 🧪 Laboratory Cohort

The laboratory dataset used in this study is available upon reasonable request.

Contact:

[caroline.paquette@mcgill.ca](mailto:caroline.paquette@mcgill.ca)

### 🏠 Home Cohort

All home monitoring cohort data are publicly available and can be accessed through the references provided in the manuscript.

---

## 📚 Citation

If you use this repository or its components, please cite:

```bibtex
@article{mvomo2026gait,
  title={Gait-Related Digital Mobility Outcomes in Parkinson’s Disease: New Insights into Convergent Validity?},
  author={Mvomo, Cyrille E. and Bedime, Jordan and Leibovich, Dahlia and Guedes, Clara and Potvin-Desrochers, Alexandra and Dixon, Philip C. and Awai Easthope, Claudio and Paquette, Caroline},
  journal={arXiv preprint arXiv:XXXX.XXXXX},
  year={2026}
}
```

---

## 🤝 Collaboration

This project is part of an ongoing collaboration between:

* **Dr. Caroline Paquette** — Human Brain Control of Locomotion Laboratory, McGill University
* **Dr. Claudio Awai Easthope** — Data Analytics and Rehabilitation Technology Group, Lake Lucerne Institute
* **Dr. Philip C. Dixon** — MOTION Laboratory, McGill University
* **Dr. Alexandra Potvin-Desrochers** — CISSS de l’Outaouais and Université du Québec en Outaouais

---

## ⚖️ License

This repository is provided for research and academic use.

---

## 📬 Contact

For questions related to the code, methods, or data access:

**Cyrille E. Mvomo**
McGill University & Lake Lucerne Institute
📧 [cyrille.mvomo@mail.mcgill.ca](mailto:cyrille.mvomo@mail.mcgill.ca)
