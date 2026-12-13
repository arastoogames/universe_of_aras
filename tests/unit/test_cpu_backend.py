import numpy as np
from mue.compute.runtime import ComputeRuntime


def test_cpu_backend_arithmetic():
    backend = ComputeRuntime.create("cpu").backend
    a = backend.array([1, 2, 3])
    b = backend.multiply(a, a)
    np.testing.assert_array_equal(b, [1, 4, 9])
