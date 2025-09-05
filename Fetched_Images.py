import requests
import os
import hashlib
from urllib.parse import urlparse

# Directory for saving images
SAVE_DIR = "Fetched_Images"

# Limit: 50MB max
MAX_FILE_SIZE = 100 * 1024 * 1024  

def get_extension_from_content_type(content_type):
    """Map common MIME types to file extensions."""
    mapping = {
        "image/jpeg": ".jpg",
        "image/png": ".png",
        "image/gif": ".gif",
        "image/webp": ".webp",
        "image/bmp": ".bmp",
        "image/tiff": ".tiff"
    }
    return mapping.get(content_type.lower(), ".jpg")  # default fallback

def compute_hash(content):
    """Compute SHA256 hash of file content to detect duplicates."""
    return hashlib.sha256(content).hexdigest()

def fetch_image(url, existing_hashes, stats, index=None, total=None):
    """Download a single image safely and update stats."""
    try:
        if index is not None and total is not None:
            print(f"→ Downloading {index} of {total}...")

        os.makedirs(SAVE_DIR, exist_ok=True)

        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()

        # Security: check headers
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped: URL is not an image ({content_type})\n")
            stats['errors'] += 1
            return

        content_length = response.headers.get("Content-Length")
        if content_length and int(content_length) > MAX_FILE_SIZE:
            print(f"✗ Skipped: File too large ({int(content_length)/1024/1024:.2f} MB)\n")
            stats['errors'] += 1
            return

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename or "." not in filename:
            filename = "downloaded_image" + get_extension_from_content_type(content_type)
        base, ext = os.path.splitext(filename)
        if not ext:
            ext = get_extension_from_content_type(content_type)
            filename = base + ext

        # Read content safely
        content = response.content

        # Check duplicate by hash
        file_hash = compute_hash(content)
        if file_hash in existing_hashes:
            print(f"✗ Duplicate detected, skipping: {filename}\n")
            stats['duplicates'] += 1
            return
        existing_hashes.add(file_hash)

        # Ensure unique filename
        filepath = os.path.join(SAVE_DIR, filename)
        counter = 1
        while os.path.exists(filepath):
            filename = f"{base}_{counter}{ext}"
            filepath = os.path.join(SAVE_DIR, filename)
            counter += 1

        # Save file
        with open(filepath, "wb") as f:
            f.write(content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}\n")
        stats['downloaded'] += 1

    except Exception as e:
        print(f"✗ Error: {e}\n")
        stats['errors'] += 1

def main():
    print("Welcome to the Ubuntu Image Fetcher (Challenge Edition)")
    print("Securely fetching and organizing images from the web\n")

    urls_input = input("Enter one or more image URLs (comma-separated or from file path ending with .txt): ").strip()

    urls = []
    if urls_input.endswith(".txt") and os.path.exists(urls_input):
        with open(urls_input, "r") as f:
            urls = [line.strip() for line in f if line.strip()]
        print(f"Found {len(urls)} URLs in {urls_input}\n")
    else:
        urls = [u.strip() for u in urls_input.split(",") if u.strip()]

    existing_hashes = set()
    stats = {'downloaded': 0, 'duplicates': 0, 'errors': 0}

    for i, url in enumerate(urls, start=1):
        fetch_image(url, existing_hashes, stats, index=i, total=len(urls))

    # Final summary
    print("🌍 Connection strengthened. Community enriched. ✨\n")
    print("Summary Report:")
    print(f"✓ Images downloaded: {stats['downloaded']}")
    print(f"✗ Duplicates skipped: {stats['duplicates']}")
    print(f"✗ Errors: {stats['errors']}")

if __name__ == "__main__":
    main()
