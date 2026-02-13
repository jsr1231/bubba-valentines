"""
Peach & Goma GIF Downloader
This script helps you download Peach and Goma GIFs for the Valentine's app
"""

import os
import requests
from pathlib import Path

# Create images directory
images_dir = Path("images")
images_dir.mkdir(exist_ok=True)

# List of Peach & Goma GIF URLs (you need to replace these with actual working URLs)
# Find these by searching on Pinterest, Tenor, or Giphy
gif_urls = {
    "peach-goma-normal.gif": "YOUR_URL_HERE",
    "peach-goma-sad.gif": "YOUR_URL_HERE",
    "peach-goma-crying.gif": "YOUR_URL_HERE",
    "peach-goma-shocked.gif": "YOUR_URL_HERE",
    "peach-goma-pleading.gif": "YOUR_URL_HERE",
    "peach-goma-heartbroken.gif": "YOUR_URL_HERE",
    "peach-goma-begging.gif": "YOUR_URL_HERE",
    "peach-goma-lonely.gif": "YOUR_URL_HERE",
    "peach-goma-happy.gif": "YOUR_URL_HERE",
}

def download_gif(url, filename):
    """Download a GIF from URL and save it locally"""
    if url == "YOUR_URL_HERE":
        print(f"⚠️  Skipping {filename} - No URL provided")
        return False
    
    try:
        print(f"📥 Downloading {filename}...")
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        filepath = images_dir / filename
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        print(f"✅ Saved {filename}")
        return True
    except Exception as e:
        print(f"❌ Failed to download {filename}: {e}")
        return False

def main():
    print("🐱 Peach & Goma GIF Downloader")
    print("=" * 50)
    print("\n📝 Instructions:")
    print("1. Find Peach & Goma GIFs on Pinterest/Tenor/Giphy")
    print("2. Right-click on a GIF → 'Copy image address'")
    print("3. Replace 'YOUR_URL_HERE' in this script with the URL")
    print("4. Run this script again\n")
    
    # Check if URLs are configured
    configured_urls = [url for url in gif_urls.values() if url != "YOUR_URL_HERE"]
    
    if not configured_urls:
        print("⚠️  No URLs configured yet!")
        print("\nTo configure URLs, edit this file and replace 'YOUR_URL_HERE' with actual GIF URLs")
        print("\nExample:")
        print('    "peach-goma-sad.gif": "https://example.com/peach-sad.gif",')
        return
    
    print(f"Found {len(configured_urls)} configured URLs\n")
    
    # Download all GIFs
    success_count = 0
    for filename, url in gif_urls.items():
        if download_gif(url, filename):
            success_count += 1
    
    print("\n" + "=" * 50)
    print(f"✅ Successfully downloaded {success_count}/{len(gif_urls)} GIFs")
    print(f"📁 GIFs saved to: {images_dir.absolute()}")
    print("\n🎉 Now open valentine-peach-goma-local.html in your browser!")

if __name__ == "__main__":
    main()
