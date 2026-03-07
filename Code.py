__author__ = 'Cyrille Mvomo, https://github.com/cyrillemvomo'
__version__ = "1"
__license__ = "MIT"

# -----------------------------
# Importations
# -----------------------------
import torch
import torch.nn as nn
from torch.utils.data import Dataset
from typing import Dict, Any



# -----------------------------
# Dataset 
# -----------------------------
class CustomDataset(Dataset):
    def __init__(self, data_x: torch.Tensor, data_y: torch.Tensor):
        self.data_x = data_x
        self.data_y = data_y

    def __len__(self) -> int:
        return int(self.data_x.shape[0])

    def __getitem__(self, idx: int):
        return self.data_x[idx], self.data_y[idx]


# -----------------------------
# Model
# -----------------------------
class CNN_MotorSeverityEstimator(nn.Module):
    """CNN predicting motor severity based on MDS-UPDRS III (converted as 0, 1, 2, 3)"""

    def __init__(self, params: Dict[str, Any], num_classes: int = 4):
        super().__init__()

        k = int(params["kernel_size"])
        conv1_out = int(params["conv1_out"])
        conv2_out = int(params["conv2_out"])
        fc_units = int(params["fc_units"])
        dropout = float(params["dropout"])

        self.conv_block = nn.Sequential(
            nn.Conv1d(1, conv1_out, k, padding=k // 2),
            nn.ReLU(),
            nn.Conv1d(conv1_out, conv2_out, k, padding=k // 2),
            nn.ReLU(),
            nn.MaxPool1d(2),
            nn.Conv1d(conv2_out, 64, k, padding=k // 2),
            nn.ReLU(),
            nn.Conv1d(64, 64, k, padding=k // 2),
            nn.ReLU(),
            nn.MaxPool1d(2),
        )

        self.flattened_size = 64 * 125

        self.fc_block = nn.Sequential(
            nn.Linear(self.flattened_size, fc_units),
            nn.Dropout(dropout),
            nn.ReLU(),
            nn.Linear(fc_units, fc_units),
            nn.Dropout(dropout),
            nn.ReLU(),
            nn.Linear(fc_units, num_classes),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if x.ndim == 2:
            x = x.unsqueeze(-1)

        x = x.permute(0, 2, 1)
        feat = self.conv_block(x)

        feat = feat.reshape(feat.size(0), -1)
        logits = self.fc_block(feat)
        return logits
