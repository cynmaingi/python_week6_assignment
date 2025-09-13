import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    return filename if filename else "downloaded_image.jpg"

def is_duplicate(filepath, content):
    if not os.path.exists(filepath):
        return False
    with open(filepath, 'rb') as f:
        existing_hash = hashlib.md5(f.read()).hexdigest()
    new_hash = hashlib.md5(content).hexdigest()
    return existing_hash == new_hash

def fetch_image(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Check headers for content type
        content_type = response.headers.get('Content-Type', '')
        if not content_type.startswith('image/'):
            print(f"✗ Skipped: URL does not point to an image ({content_type})")
            return

        filename = get_filename_from_url(url)
        filepath = os.path.join("Fetched_Images", filename)

        # Check for duplicates
        if is_duplicate(filepath, response.content):
            print(f"⚠ Duplicate skipped: {filename}")
            return

        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    os.makedirs("Fetched_Images", exist_ok=True)

    urls = input("Enter image URLs separated by commas:\n").split(',')

    for url in map(str.strip, urls):
        if url:
            fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
# Import required libraries