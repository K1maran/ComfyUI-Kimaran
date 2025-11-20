"""
'Empty Latent Image Presets QWEN'
Empty Latent Image Node with Dimension Presets
Part of ComfyUI-Kimaran package
"""

import torch

# Simple list of all dimension presets
DIMENSION_PRESETS = [
    "Custom",
    "1328x1328 (1:1 1.000 1.76MP)",
    "1472x1104 (4:3 1.333 1.63MP)",
    "1584x1056 (3:2 1.500 1.67MP)",
    "1664x928 (16:9 1.793 1.54MP)",
    # =============================================================
    # Add more dimension presets here
    # Format: "WIDTHxHEIGHT (Ratio AspectRatio Megapixels)"
    # =============================================================
]

class EmptyLatentImagePresetsQWEN:
    def __init__(self):
        pass
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "dimensions": (DIMENSION_PRESETS,),
                "orientation": (["landscape", "portrait"],),
                "custom_width": ("INT", {
                    "default": 1024,
                    "min": 64,
                    "max": 8192,
                    "step": 8
                }),
                "custom_height": ("INT", {
                    "default": 1024,
                    "min": 64,
                    "max": 8192,
                    "step": 8
                }),
                "batch_size": ("INT", {
                    "default": 1,
                    "min": 1,
                    "max": 4096
                })
            }
        }
    
    RETURN_TYPES = ("LATENT", "INT", "INT")
    RETURN_NAMES = ("LATENT", "Width", "Height")
    FUNCTION = "generate"
    CATEGORY = "Kimaran"

    def generate(self, dimensions, orientation, custom_width, custom_height, batch_size=1):
        # Determine which dimensions to use0
        if dimensions != "Custom":
            # Extract only the dimensions (before the first parenthesis)
            dim_parts = dimensions.split(" (")[0].split("x")
            width = int(dim_parts[0])
            height = int(dim_parts[1])
            
            # Apply orientation swap if portrait mode is selected
            if orientation == "portrait":
                width, height = height, width
        else:
            # Custom mode: use dimensions as specified, ignore orientation
            width = custom_width
            height = custom_height
        
        # Generate the empty latent
        latent = torch.zeros([batch_size, 4, height // 8, width // 8])
        return ({"samples": latent}, width, height)


# Node registration (will be imported by __init__.py)
NODE_CLASS_MAPPINGS = {
    "EmptyLatentImagePresetsQWEN": EmptyLatentImagePresetsQWEN
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "EmptyLatentImagePresetsQWEN": "Empty Latent Image Presets QWEN"
}