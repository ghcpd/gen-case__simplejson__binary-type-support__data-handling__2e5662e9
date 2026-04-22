# Workflow

The environment variable `DEPS_IMAGE` contains the Docker image with all dependencies pre-installed.
**All project code and tests MUST run inside this container:**

```bash
docker run --rm -v "$(pwd):/repo" -w /repo "$DEPS_IMAGE" python3 -m pytest simplejson/tests/test_decode.py::TestDecode::test_bytes_decode simplejson/tests/test_dump.py::TestDump::test_bytes_key simplejson/tests/test_dump.py::TestDump::test_bytes_nested simplejson/tests/test_dump.py::TestDump::test_bytes_toplevel simplejson/tests/test_encode_basestring_ascii.py::TestEncodeBaseStringAscii::test_c_encode_basestring_ascii simplejson/tests/test_encode_basestring_ascii.py::TestEncodeBaseStringAscii::test_py_encode_basestring_ascii simplejson/tests/test_scanstring.py::TestScanString::test_issue3623 simplejson/tests/test_unicode.py::TestUnicode::test_ensure_ascii_false_bytestring_encoding -xvs
```

Do NOT `pip install` on the host — the container already has everything.
Make sure all tests passed after making changes.
