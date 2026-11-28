"""Audio preprocessing: load, denoise, split into segments, make spectrograms."""


def load_audio(path, sr=32000):
    """Load an audio file as mono at the given sample rate."""
    raise NotImplementedError


def denoise(signal, sr):
    """Reduce background noise."""
    raise NotImplementedError


def split_segments(signal, sr, seconds=3):
    """Cut a long recording into fixed-length segments."""
    raise NotImplementedError


def make_spectrogram(segment, sr):
    """Return a mel spectrogram for one segment."""
    raise NotImplementedError
