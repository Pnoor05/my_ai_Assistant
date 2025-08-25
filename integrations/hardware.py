import torch
from core.exceptions import HardwareError

class HardwareOptimizer:
    def __init__(self):
        self.device = self._detect_device()
        self._verify_cuda()

    def _detect_device(self):
        if torch.cuda.is_available():
            return "cuda"
        elif torch.backends.mps.is_available():
            return "mps"
        return "cpu"

    def _verify_cuda(self):
        if "cuda" in self.device and torch.cuda.device_count() == 0:
            raise HardwareError("CUDA unavailable despite detection")

    def optimize_model(self, model):
        try:
            return model.to(self.device)
        except RuntimeError as e:
            raise HardwareError(f"Device transfer failed: {str(e)}")