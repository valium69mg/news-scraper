from enum import Enum


class ContentType(Enum):
    HTML = "text/html"
    XML = "application/xml"
    RSS = "application/rss+xml"
    JSON = "application/json"
    UNKNOWN = "unknown"