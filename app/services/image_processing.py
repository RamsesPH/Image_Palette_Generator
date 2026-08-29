from PIL import Image
import numpy as np
from sklearn.cluster import KMeans
import webcolors

def process_image(file_path):
    img = Image.open(file_path).convert("RGB")
    pixel_array = np.array(img).reshape(-1, 3)

    kmeans = KMeans(n_clusters=10, random_state=0, n_init="auto")
    kmeans.fit(pixel_array)

    color_palette = kmeans.cluster_centers_.astype(int).tolist()
    hex_codes = [webcolors.rgb_to_hex(tuple(color)) for color in color_palette]

    return color_palette, hex_codes

