"""Configuration."""
import yaml
import os

DEFAULT = {
    "latticeforge": {"device_id": 0, "scheme": "kyber768"},
    "gpu": {"ntt_threads": 256},
}

class Config:
    def __init__(self, path=None):
        self.data = DEFAULT.copy()
    def load(self):
        return self.data
    def get(self, key, default=None):
        v = self.data
        for k in key.split("."):
            if isinstance(v, dict) and k in v: v = v[k]
            else: return default
        return v
