from html import unescape
import re
from urllib.parse import urlparse, urljoin
import ipaddress
import socket
import httpx


def is_safe_public_url(url: str) -> bool:
    """Allow only public HTTP/HTTPS destinations."""

    try:
        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https"):
            return False

        if not parsed.hostname:
            return False

        hostname = parsed.hostname.lower()

        if hostname == "localhost" or hostname.endswith(".localhost"):
            return False

        # Reject private or non-public IP addresses.
        try:
            ip = ipaddress.ip_address(hostname)
            return ip.is_global
        except ValueError:
            pass

        # Check all DNS addresses.
        addresses = socket.getaddrinfo(
            hostname, None, type=socket.SOCK_STREAM
        )

        if not addresses:
            return False

        for address in addresses:
            ip = ipaddress.ip_address(address[4][0])
            if not ip.is_global:
                return False

        return True
    
    except (ValueError, OSError, socket.gaierror):
        return False



async def fetch_public_source(url: str) -> dict:
    """
    Fetch a public webpage safely.
    Redirect destinations are checked before following them.
    Fetching a page does not prove that it is authentic.
    """

    if len(url) > 2000 or not is_safe_public_url(url):
        return {
            "status": "UNKNOWN",
            "note": "URL is invalid or not a permitted public address."
        }

    current_url = url
    max_redirects = 5

    try:
        async with httpx.AsyncClient(
            timeout=10.0,
            follow_redirects=False
        ) as client:

            for redirect_count in range(max_redirects + 1):

                # Recheck every URL before requesting it.
                if (
                    len(current_url) > 2000
                    or not is_safe_public_url(current_url)
                ):
                    return {
                        "status": "UNKNOWN",
                        "note": "Redirect destination is not a permitted public address."
                    }

                async with client.stream(
                    "GET",
                    current_url,
                    headers={"User-Agent": "TRUSTLENS-AI/1.0"}
                ) as response:

                    # Handle redirects safely.
                    if response.status_code in (
                        301, 302, 303, 307, 308
                    ):
                        location = response.headers.get("location")

                        if not location:
                            return {
                                "status": "UNKNOWN",
                                "note": "Website returned a redirect without a destination."
                            }

                        if redirect_count >= max_redirects:
                            return {
                                "status": "UNKNOWN",
                                "note": "Maximum redirect limit reached."
                            }

                        current_url = urljoin(
                            str(response.url),
                            location
                        )

                        continue

                    if response.status_code != 200:
                        return {
                            "status": "UNKNOWN",
                            "note": (
                                f"Website returned HTTP "
                                f"{response.status_code}."
                            )
                        }

                    content_type = response.headers.get(
                        "content-type", ""
                    ).lower()

                    if (
                        "text/html" not in content_type
                        and "text/plain" not in content_type
                    ):
                        return {
                            "status": "UNKNOWN",
                            "note": "URL did not return readable HTML or text."
                        }

                    chunks = []
                    total = 0

                    async for chunk in response.aiter_bytes():
                        remaining = 15000 - total

                        if remaining <= 0:
                            break

                        chunk = chunk[:remaining]
                        chunks.append(chunk)
                        total += len(chunk)

                    page_text = b"".join(chunks).decode(
                        "utf-8",
                        errors="replace"
                    )

                    if "text/html" in content_type:
                        page_text = re.sub(
                            r"<(script|style)\b[^>]*>.*?</\1>",
                            " ",
                            page_text,
                            flags=re.IGNORECASE | re.DOTALL
                        )

                        page_text = re.sub(
                            r"<[^>]+>",
                            " ",
                            page_text
                        )

                        page_text = unescape(page_text)

                    page_text = re.sub(
                        r"\s+",
                        " ",
                        page_text
                    ).strip()

                    return {
                        "status": "FETCHED_UNVERIFIED",
                        "url": str(response.url),
                        "status_code": response.status_code,
                        "content_type": content_type,
                        "text": page_text,
                        "note": "Page fetched, but authenticity is not verified."
                    }

    except (httpx.RequestError, ValueError, OSError):
        return {
            "status": "UNKNOWN",
            "note": "Could not safely access the public source."
        }