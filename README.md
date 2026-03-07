# PD_Gait_DMO_XAI

# 🚶‍♂️ Codes for the paper "Gait-Related Digital Mobility Outcomes in Parkinson’s Disease: New Insights into Convergent Validity?"

This repository contains the resources required to reproduce the analyses and results presented in the paper:

**Mvomo, C. E., Bedime, J., Leibovich, D., Guedes, C., Potvin-Desrochers, A., Dixon, P. C., Awai Easthope, C., & Paquette, C. (2026).**
*Gait-Related Digital Mobility Outcomes in Parkinson’s Disease: New Insights into Convergent Validity?*

📖 **If you use any material from this repository, please cite the work above.**

---

## 🔍 Overview

Digital mobility outcomes (DMOs) derived from wearable sensors hold promise for monitoring mobility impairments in Parkinson’s disease. However, regulatory and clinical adoption requires demonstrating **convergent validity** between candidate digital biomarkers and clinically meaningful outcomes.

This repository provides the computational framework used in the study to:

* 🧠 Identify Parkinson’s disease–related neural mechanisms of gait using task-based PET imaging.
* 📊 Quantify gait complexity using nonlinear dynamics metrics derived from wearable sensors.
* 🤖 Train deep learning models linking digital mobility outcomes with clinical motor severity.
* 🔗 Investigate how disease-related neural mechanisms influence the convergence between digital mobility outcomes and clinical scales.

Together, these resources enable reproduction of the analytical pipeline used to investigate **mechanistic validation of gait-related digital biomarkers**.

---

## 📂 Repository Structure

### 💻 Code

#### 🧠 Ordinal Trend Canonical Variate Analysis (OrT-CVA)

OrT-CVA was applied using the **GCVA-PCA toolbox**.

Requirements:

* GCVA-PCA toolbox
  [https://www.nitrc.org/projects/gcva_pca](https://www.nitrc.org/projects/gcva_pca)
* MATLAB
  [https://www.mathworks.com/help/install/ug/install-products-with-internet-connection.html](https://www.mathworks.com/help/install/ug/install-products-with-internet-connection.html)
* SPM12
  [https://www.fil.ion.ucl.ac.uk/spm/software/spm12/](https://www.fil.ion.ucl.ac.uk/spm/software/spm12/)

The complete OrT-CVA analysis pipeline is available in:

```
OrT_CVA.mat
```

The resulting statistical brain map is publicly available on NeuroVault:

🧠 [https://neurovault.org/collections/MFZKQGET/](https://neurovault.org/collections/MFZKQGET/)

---

#### 📈 Attractor Complexity Index (ACI)

The computation of nonlinear gait complexity metrics relies on established implementations:

* Rosenstein algorithm implementation
  [https://github.com/SjoerdBruijn/LocalDynamicStability](https://github.com/SjoerdBruijn/LocalDynamicStability)

* Global False Nearest Neighbours and Average Mutual Information methods
  [https://github.com/danm0nster/mdembedding](https://github.com/danm0nster/mdembedding)

These methods were used to estimate embedding parameters and compute local dynamic stability metrics from lower-back inertial sensor signals.

---

#### 🤖 Convolutional Neural Networks (CNNs)

Deep convolutional neural networks were used to model the relationship between digital mobility outcomes and clinical motor severity.

Key details:

* Due to the large number of trained models (Leave-One-Subject-Out cross-validation combined with nested 4-fold cross-validation), trained weights are not included.
* Full training and evaluation code is provided.

Files:

```
Code.py
```

Hyperparameter search space and tuning details are described in:

```
TuningProcedure.md
```

Additional training details:

* 🔁 Hyperparameters were optimized through nested cross-validation.
* ⚖️ Class weighting was applied during training when deemed beneficial by the nested cross-validation pipeline.

---

## 🗄️ Data Availability

### 🧪 Laboratory Cohort

The laboratory dataset used in this study is available upon reasonable request.

Contact:

```
caroline.paquette@mcgill.ca
```

### 🏠 Home Cohort

All home monitoring cohort data are publicly available and can be accessed through the references provided in the manuscript.

---

## 🔁 Reproducing the Study

The full analysis pipeline consists of three major stages:

1. 🧠 **Neuroimaging analysis**
   Identification of Parkinson’s disease–related neural networks using OrT-CVA applied to task-based PET imaging.

2. 📡 **Wearable signal processing**
   Extraction of nonlinear gait metrics from lower-back inertial sensor recordings and computation of the Attractor Complexity Index.

3. 🤖 **Machine learning modelling**
   Training and evaluation of deep convolutional neural networks linking gait-derived digital mobility outcomes to clinical motor severity.

Detailed steps for each stage are provided in the repository code and associated documentation.

---

## 📚 Citation

If you use this repository or its components, please cite the associated work:

```bibtex
@inproceedings{mvomo2025monitoring,
  title={Monitoring Parkinson’s Disease In-the-Wild},
  author={Mvomo, C. E. and Bedime, J. and Perfetto, S. and Leibovich, D. and Guedes, C. and Potvin-Desrochers, A. and Dixon, P. C. and Awai Easthope, C. and Paquette, C.},
  booktitle={Proceedings of the 2025 IEEE EMBS International Conference on Biomedical and Health Informatics (BHI’25)},
  pages={1--7},
  year={2025},
  organization={IEEE}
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

This repository is provided for research and academic use. Please ensure that all external toolboxes and datasets are used in accordance with their respective licenses.

---

## 📬 Contact

For questions related to the code, methods, or data access:

**Cyrille E. Mvomo**
McGill University
📧 [cyrille.mvomo@mail.mcgill.ca](mailto:cyrille.mvomo@mail.mcgill.ca)
