"""Python 3 compatibility shims
"""
import sys

# Standard encoding for text/binary conversions in the compat layer.
# Matches the default encoding used by simplejson for JSON documents.
COMPAT_ENCODING = 'utf-8'

if sys.version_info[0] < 3:
    PY3 = False
    def b(s):
        return s
    try:
        from cStringIO import StringIO
    except ImportError:
        from StringIO import StringIO
    BytesIO = StringIO
    text_type = unicode
    binary_type = str
    binary_types = (str,)
    string_types = (basestring,)
    integer_types = (int, long)
    unichr = unichr
    reload_module = reload
else:
    PY3 = True
    from importlib import reload as reload_module
    def b(s):
        """Convert a byte-literal string to bytes.

        Each character in s must be in U+0000-U+00FF; latin-1 maps them
        one-to-one to byte values, replicating the Python 2 behaviour where
        byte string literals such as b'\\xe2\\x82\\xac' are plain str objects.
        """
        return s.encode('latin-1')
    from io import StringIO, BytesIO
    text_type = str
    binary_type = bytes
    binary_types = (bytes, bytearray, memoryview)
    string_types = (str,)
    integer_types = (int,)
    unichr = chr

long_type = integer_types[-1]


def ensure_text(s, encoding=None):
    """Convert a bytes-like object to a text string.

    Accepts str (returned unchanged), bytes, bytearray, and memoryview.
    Uses COMPAT_ENCODING (UTF-8) when no encoding is specified.
    """
    if encoding is None:
        encoding = COMPAT_ENCODING
    if isinstance(s, text_type):
        return s
    if isinstance(s, memoryview):
        s = bytes(s)
    if isinstance(s, (bytes, bytearray)):
        return memoryview(s).tobytes().decode(encoding)
    raise TypeError(
        'expected text or bytes-like object, not %s' % type(s).__name__
    )
