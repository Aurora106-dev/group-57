import os
import re
import requests
from urllib.parse import urljoin, urlparse, urldefrag
from bs4 import BeautifulSoup
from tqdm import tqdm
from collections import deque

# === CONFIG ===
START_URL = 'https://docs.weao.xyz/'  # Change this
OUTPUT_DIR = 'full_cloned_site'

# === Setup session and visited URLs ===
session = requests.Session()
visited_pages = set()
downloaded_assets = set()
queue = deque([START_URL])
os.makedirs(OUTPUT_DIR, exist_ok=True)

def is_same_domain(url1, url2):
    return urlparse(url1).netloc == urlparse(url2).netloc

def clean_url(url):
    return urldefrag(url)[0]

def is_valid_asset(url):
    return url and not url.startswith(('javascript:', 'mailto:', 'tel:', 'data:'))

def make_local_path(url, base_url):
    full_url = urljoin(base_url, url)
    parsed = urlparse(full_url)
    path = parsed.path

    if path.endswith('/'):
        path += 'index.html'
    elif not os.path.splitext(path)[1]:  # If no extension, treat as directory
        path += '/index.html'

    return full_url, path.lstrip('/')

def save_asset(full_url, local_path):
    if full_url in downloaded_assets:
        return
    save_path = os.path.join(OUTPUT_DIR, local_path)
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    try:
        r = session.get(full_url, timeout=15)
        r.raise_for_status()
        with open(save_path, 'wb') as f:
            f.write(r.content)
        downloaded_assets.add(full_url)
    except Exception as e:
        print(f"[!] Asset failed: {full_url} -> {e}")

def rewrite_css_urls(css_text, css_base_url):
    def replace_url(match):
        asset_url = match.group(1).strip(' \'"')
        if not is_valid_asset(asset_url):
            return match.group(0)
        full_url, local_path = make_local_path(asset_url, css_base_url)
        save_asset(full_url, local_path)
        return f"url('{local_path}')"

    return re.sub(r'url\(([^)]+)\)', replace_url, css_text)

def process_html_page(url):
    if url in visited_pages:
        return
    visited_pages.add(url)

    try:
        r = session.get(url)
        r.raise_for_status()
    except Exception as e:
        print(f"[!] Failed to fetch page: {url} -> {e}")
        return

    soup = BeautifulSoup(r.text, 'html.parser')

    # Handle assets (images, scripts, CSS, etc.)
    asset_tags = {
        'img': 'src',
        'script': 'src',
        'link': 'href',
        'audio': 'src',
        'video': 'src',
        'source': 'src',
        'iframe': 'src',
    }

    for tag, attr in asset_tags.items():
        for el in tqdm(soup.find_all(tag), desc=f"Assets: <{tag}>", leave=False):
            asset_url = el.get(attr)
            if not is_valid_asset(asset_url):
                continue
            full_url, local_path = make_local_path(asset_url, url)
            save_asset(full_url, local_path)
            el[attr] = local_path

            # Handle CSS url(...) inside .css files
            if tag == 'link' and el.get('rel') and 'stylesheet' in el.get('rel'):
                css_path = os.path.join(OUTPUT_DIR, local_path)
                try:
                    with open(css_path, 'r', encoding='utf-8') as f:
                        css_text = f.read()
                    rewritten = rewrite_css_urls(css_text, full_url)
                    with open(css_path, 'w', encoding='utf-8') as f:
                        f.write(rewritten)
                except Exception as e:
                    print(f"[!] CSS fix failed: {css_path} -> {e}")

    # Discover and queue new internal links
    for a in soup.find_all('a', href=True):
        href = a['href']
        if not is_valid_asset(href):
            continue
        new_url = urljoin(url, href)
        if is_same_domain(START_URL, new_url):
            clean = clean_url(new_url)
            if clean not in visited_pages:
                queue.append(clean)
            # Rewrite link in HTML
            _, local_path = make_local_path(clean, url)
            a['href'] = local_path

    # Save HTML file
    _, html_path = make_local_path(url, START_URL)
    save_path = os.path.join(OUTPUT_DIR, html_path)
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    with open(save_path, 'w', encoding='utf-8') as f:
        f.write(soup.prettify())
    print(f"✅ Saved: {save_path}")

# === Start Cloning ===
while queue:
    current_url = queue.popleft()
    process_html_page(current_url)

print("\n✅ Website fully cloned into folder:", OUTPUT_DIR)
