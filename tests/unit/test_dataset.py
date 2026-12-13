import pytest
from mue.data.models.dataset import DatasetDescriptor


def test_dataset_descriptor_accepts_nd_shape():
    dataset = DatasetDescriptor("points", (100, 200), "float64")
    assert dataset.shape == (100, 200)


def test_dataset_descriptor_rejects_empty_shape():
    with pytest.raises(ValueError):
        DatasetDescriptor("invalid", (), "float64")
