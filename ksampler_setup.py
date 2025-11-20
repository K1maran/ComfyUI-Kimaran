"""
ComfyUI-Kimaran: KSampler Setup Node
Custom node that groups all KSampler configuration parameters
"""

import comfy.samplers

class KSamplerSetup:
    """
    Configuration node for KSampler that groups all parameters
    in a single visual node similar to the original KSampler.
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "seed": ("INT", {
                    "default": 0, 
                    "min": 0, 
                    "max": 0xffffffffffffffff,
                    "tooltip": "Random seed for generation"
                }),
                "steps": ("INT", {
                    "default": 20, 
                    "min": 1, 
                    "max": 10000,
                    "tooltip": "Number of sampling steps"
                }),
                "cfg": ("FLOAT", {
                    "default": 7.0, 
                    "min": 0.0, 
                    "max": 100.0, 
                    "step": 0.1,
                    "round": 0.01,
                    "tooltip": "Classifier Free Guidance scale"
                }),
                "sampler_name": (comfy.samplers.KSampler.SAMPLERS, {
                    "tooltip": "Sampling algorithm"
                }),
                "scheduler": (comfy.samplers.KSampler.SCHEDULERS, {
                    "tooltip": "Step scheduler"
                }),
                "denoise": ("FLOAT", {
                    "default": 1.0, 
                    "min": 0.0, 
                    "max": 1.0, 
                    "step": 0.01,
                    "tooltip": "Denoise amount (1.0 = full denoise)"
                }),
            }
        }
    
    RETURN_TYPES = ("INT", "INT", "FLOAT", comfy.samplers.KSampler.SAMPLERS, comfy.samplers.KSampler.SCHEDULERS, "FLOAT")
    RETURN_NAMES = ("seed", "steps", "cfg", "sampler_name", "scheduler", "denoise")
    FUNCTION = "setup"
    CATEGORY = "Kimaran"
    
    DESCRIPTION = """
    Centralized configuration node for KSampler.
    Groups all common parameters in a single node to facilitate 
    connection to multiple KSamplers.
    """

    def setup(self, seed, steps, cfg, sampler_name, scheduler, denoise):
        """
        Returns all sampler configuration parameters.
        """
        return (seed, steps, cfg, sampler_name, scheduler, denoise)


# Node registration
NODE_CLASS_MAPPINGS = {
    "KSamplerSetup": KSamplerSetup
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "KSamplerSetup": "KSampler Setup 🎛️"
}

# Package information
__version__ = "1.0.0"
__author__ = "Kimaran"
__package__ = "ComfyUI-Kimaran"