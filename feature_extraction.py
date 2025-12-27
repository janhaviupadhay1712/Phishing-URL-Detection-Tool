import re
from urllib.parse import urlparse

def extract_features(url):
    features = []

    # 1. URL length
    features.append(len(url))

    # 2. Has IP address
    ip_pattern = re.compile(
        r'((25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}'
    )
    features.append(1 if ip_pattern.search(url) else 0)

    # 3. Has @ symbol
    features.append(1 if '@' in url else 0)

    # 4. Number of dots
    features.append(url.count('.'))

    # 5. Is HTTPS
    features.append(1 if url.startswith('https') else 0)

    # 6. URL has suspicious words
    suspicious_words = ['login', 'verify', 'bank', 'secure', 'account']
    features.append(1 if any(word in url.lower() for word in suspicious_words) else 0)

    return features
