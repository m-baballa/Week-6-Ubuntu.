"""
Author:Muluk Muktar
Date: 4 -Oct- 2025
"""
# ubuntu_image_fetcher.py
# Ubuntu Image Fetcher
# "I am because we are" — A mindful image downloader

import requests
import os
from urllib.parse import urlparse
import hashlib

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Get URL from user
    url = input("https://cloud-images.ubuntu.com/. These images are optimized for various cloud platforms, OpenStack, KVM, and LX: ").strip()
    
    try:
        # --- COMMUNITY: Create shared space for downloads ---
        os.makedirs("Fetched_Images", exist_ok=True)
        
        # --- RESPECT: Connect and request resource safely ---
        headers = {'User-Agent': 'UbuntuImageFetcher/1.0 (Respectful Client)'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raises HTTPError for bad responses

        # --- PRACTICALITY: Validate content type ---
        content_type = response.headers.get('Content-Type', '')
        if 'image' not in content_type.lower():
            print("✗ The provided URL does not point to an image.")
            return
        
        # --- Extract filename or generate one ---
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image.jpg"

        filepath = os.path.join("Fetched_Images", filename)

        # --- SHARING: Prevent duplicates ---
        image_hash = hashlib.md5(response.content).hexdigest()
        existing_hashes = get_existing_hashes("Fetched_Images")
        if image_hash in existing_hashes:
            print(f"Duplicate detected. '{filename}' already exists in community folder.")
            return
        
        # --- SAVE IMAGE ---
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def get_existing_hashes(directory):
    """Return a set of MD5 hashes for existing files (to prevent duplicates)."""
    hashes = set()
    for filename in os.listdir(directory):
        filepath = os.path.join(directory, filename)
        if os.path.isfile(filepath):
            with open(filepath, 'rb') as f:
                file_hash = hashlib.md5(f.read()).hexdigest()
                hashes.add(file_hash)
    return hashes

if __name__ == "__main__":
    main()
