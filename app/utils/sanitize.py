import bleach

ALLOWED_TAGS = [
    'b', 'i', 'u', 'em', 'strong', 'p', 'br', 'ul', 'ol', 'li', 'a', 'code', 'pre'
]
ALLOWED_ATTRS = {
    'a': ['href', 'rel', 'target'],
}
ALLOWED_PROTOCOLS = ['http', 'https', 'mailto']

def sanitize_html(html: str) -> str:
    if not html:
        return ''
    return bleach.clean(
        html,
        tags=ALLOWED_TAGS,
        attributes=ALLOWED_ATTRS,
        protocols=ALLOWED_PROTOCOLS,
        strip=True
    )
