# List of simple file signature database (magic bytes)

FILE_SIGNATURES = {
    "JPEG": {
        "start": b"\xFF\xD8\xFF",
        "end": b"\xFF\xD9",
        "extension": ".jpg"
    },
    "PNG": {
        "start": b"\x89PNG",
        "end": b"IEND",
        "extension": ".png"
    },
    "ZIP": {
        "start": b"PK\x03\x04",
        "end": b"PK",
        "extension": ".zip"
    }
}