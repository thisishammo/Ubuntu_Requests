import requests
import os
import hashlib
from urllib.parse import urlparse

def get_file_hash(content):
    """Generate a unique hash for the image content to avoid duplicates."""
    return hashlib.md5(content).hexdigest()

def is_safe_content(response):
    """Check headers to verify the content is safe (image only)."""
    content_type = response.headers.get("Content-Type", "")
    return content_type.startswith("image/")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for responsibly collecting images from the web\n")
    
    # Ask user for multiple URLs
    print("Enter image URLs separated by commas.")
    urls = input("URLs: ").split(",")

    urls = [u.strip() for u in urls if u.strip()]

    if not urls:
        print("✗ No valid URLs provided. Exiting.")
        return

    # Ensure directory exists
    os.makedirs("Fetched_Images", exist_ok=True)

    # Track previously downloaded images by content hash
    downloaded_hashes = set()

    for url in urls:
        print(f"\nFetching: {url}")
        try:
            # Fetch with precautions
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            # Safety Check: Confirm it's an image
            if not is_safe_content(response):
                print("✗ Skipped: Content is not an image.")
                continue

            # Duplicate check using file hash
            file_hash = get_file_hash(response.content)
            if file_hash in downloaded_hashes:
                print("✗ Duplicate detected. Skipping download.")
                continue

            downloaded_hashes.add(file_hash)

            # Extract filename or generate safe name
            parsed = urlparse(url)
            filename = os.path.basename(parsed.path)
            if not filename:
                filename = f"image_{file_hash[:8]}.jpg"

            filepath = os.path.join("Fetched_Images", filename)

            # Save image
            with open(filepath, "wb") as f:
                f.write(response.content)

            print(f"✓ Saved: {filename}")
            print(f"✓ Stored at: {filepath}")

        except requests.exceptions.RequestException as e:
            print(f"✗ Network error: {e}")
        except Exception as e:
            print(f"✗ Unexpected error: {e}")

    print("\nProcess completed with care and community in mind.")
    print("Together, we respect sources, data, and Ubuntu values.")

if __name__ == "__main__":
    main()
