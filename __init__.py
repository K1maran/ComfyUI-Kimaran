
"""
KJNodes - Custom nodes for ComfyUI
"""

from .empty_latent_image_presets_aio  import NODE_CLASS_MAPPINGS as LATENT_AIO_MAPPINGS,                    NODE_DISPLAY_NAME_MAPPINGS as LATENT_AIO_DISPLAY
from .empty_latent_image_presets_qwen import NODE_CLASS_MAPPINGS as LATENT_QWEN_MAPPINGS,                   NODE_DISPLAY_NAME_MAPPINGS as LATENT_QWEN_DISPLAY
from .empty_latent_image_presets_flux import NODE_CLASS_MAPPINGS as LATENT_FLUX_MAPPINGS,                   NODE_DISPLAY_NAME_MAPPINGS as LATENT_FLUX_DISPLAY
from .empty_latent_image_presets_sd15 import NODE_CLASS_MAPPINGS as LATENT_SD15_MAPPINGS,                   NODE_DISPLAY_NAME_MAPPINGS as LATENT_SD15_DISPLAY
from .ksampler_setup                  import NODE_CLASS_MAPPINGS as KSAMPLER_SETUP_MAPPINGS,                NODE_DISPLAY_NAME_MAPPINGS as KSAMPLER_SETUP_DISPLAY

# Combine all node mappings from this package
NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}

# Add Empty Latent Image Presets AIO node
NODE_CLASS_MAPPINGS.update(LATENT_AIO_MAPPINGS)
NODE_DISPLAY_NAME_MAPPINGS.update(LATENT_AIO_DISPLAY)

# Add Empty Latent Image Presets QWEN node
NODE_CLASS_MAPPINGS.update(LATENT_QWEN_MAPPINGS)
NODE_DISPLAY_NAME_MAPPINGS.update(LATENT_QWEN_DISPLAY)

# Add Empty Latent Image Presets FLUX.1 & SDXL node
NODE_CLASS_MAPPINGS.update(LATENT_FLUX_MAPPINGS)
NODE_DISPLAY_NAME_MAPPINGS.update(LATENT_FLUX_DISPLAY)

# Add Empty Latent Image Presets SD1.5 node
NODE_CLASS_MAPPINGS.update(LATENT_SD15_MAPPINGS)
NODE_DISPLAY_NAME_MAPPINGS.update(LATENT_SD15_DISPLAY)

# Add KSampler Setup node
NODE_CLASS_MAPPINGS.update(KSAMPLER_SETUP_MAPPINGS)
NODE_DISPLAY_NAME_MAPPINGS.update(KSAMPLER_SETUP_DISPLAY)

# =============================================================
# When you add more nodes, import and add them here:
# from .your_new_node import NODE_CLASS_MAPPINGS as NEW_MAPPINGS
# NODE_CLASS_MAPPINGS.update(NEW_MAPPINGS)
# =============================================================

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']