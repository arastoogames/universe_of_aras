from mue.hardware import detect_hardware


def test_hardware_detection_is_available():
    report = detect_hardware()
    assert report.python_version
    assert report.operating_system
