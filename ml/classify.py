"""Species identification. Used by the backend."""


def identify(audio_path: str) -> list[dict]:
    """Return [{species, scientific_name, confidence, start_sec}, ...].

    Low-confidence sounds are returned with species = "Unknown".
    """
    raise NotImplementedError
