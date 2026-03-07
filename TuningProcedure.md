# Hyperparameter Search

This document describes the hyperparameter space explored during the random search procedure used to train the convolutional neural network (CNN) models in this project.

The ranges were defined based on prior work and pilot experiments. They are not intended to represent an optimal search space but were considered sufficient to identify performant configurations within the scope of this study.

---

# Architecture

| Parameter   | Type        | Values / Range               |
| ----------- | ----------- | ---------------------------- |
| conv1_out   | categorical | [8, 16, 32, 48, 64]          |
| conv2_out   | categorical | [8, 16, 32, 48, 64]          |
| kernel_size | categorical | [3, 5, 7]                    |
| fc_units    | categorical | [64, 96, 128, 192, 256, 384] |
| dropout     | continuous  | [0.0, 0.5]                   |

---

# Training

| Parameter      | Type        | Values / Range            |
| -------------- | ----------- | ------------------------- |
| batch_size     | categorical | [32, 64, 128, 256]        |
| epochs         | categorical | [60, 100, 150, 200]       |
| lr             | log-uniform | [2e-4, 8e-3]              |
| grad_clip_norm | categorical | [0.0, 0.5, 1.0, 2.0, 5.0] |
| patience       | categorical | [8, 12, 16, 20]           |
| amp            | categorical | [False, True]             |
| num_workers    | categorical | [0, 2, 4]                 |

---

# Optimizer

| Parameter | Type        | Values                              |
| --------- | ----------- | ----------------------------------- |
| optimizer | categorical | ['adamw', 'adam', 'rmsprop', 'sgd'] |

## Conditional parameters

### Adam / AdamW

| Parameter    | Type        | Range         |
| ------------ | ----------- | ------------- |
| weight_decay | log-uniform | [1e-6, 5e-2]  |
| adam_beta1   | continuous  | [0.85, 0.95]  |
| adam_beta2   | continuous  | [0.97, 0.999] |

### RMSprop

| Parameter    | Type       | Range        |
| ------------ | ---------- | ------------ |
| rms_alpha    | continuous | [0.85, 0.99] |
| rms_momentum | continuous | [0.0, 0.95]  |

### SGD

| Parameter    | Type        | Range         |
| ------------ | ----------- | ------------- |
| sgd_momentum | continuous  | [0.80, 0.98]  |
| sgd_nesterov | categorical | [False, True] |

---

# Scheduler

| Parameter | Type        | Values                     |
| --------- | ----------- | -------------------------- |
| scheduler | categorical | ['none', 'cosine', 'step'] |

## Conditional parameters

### Cosine scheduler

| Parameter     | Type        | Range        |
| ------------- | ----------- | ------------ |
| cosine_min_lr | log-uniform | [1e-6, 3e-4] |

### Step scheduler

| Parameter  | Type        | Range                |
| ---------- | ----------- | -------------------- |
| step_every | categorical | [10, 15, 20, 25, 30] |
| step_gamma | continuous  | [0.2, 0.8]           |

---

# Loss

| Parameter | Type        | Values                   |
| --------- | ----------- | ------------------------ |
| loss      | categorical | ['ce', 'ce_ls', 'focal'] |

## Conditional parameters

### Cross-entropy with label smoothing

| Parameter       | Type       | Range        |
| --------------- | ---------- | ------------ |
| label_smoothing | continuous | [0.02, 0.15] |

### Focal loss

| Parameter   | Type       | Range       |
| ----------- | ---------- | ----------- |
| focal_gamma | continuous | [1.0, 4.0]  |
| focal_alpha | continuous | [0.25, 1.0] |

---

# Class Weighting

| Parameter       | Type        | Values                                |
| --------------- | ----------- | ------------------------------------- |
| class_weighting | categorical | ['inv_freq', 'effective_num', 'none'] |

## Conditional parameters

### Effective number weighting

| Parameter          | Type       | Range         |
| ------------------ | ---------- | ------------- |
| effective_num_beta | continuous | [0.90, 0.999] |

---