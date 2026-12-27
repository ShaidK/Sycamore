#
# File: test_version.py | Note: Following file maintains testing of the Semantic Version class 
#

#
# MIT License
# 
# Copyright (c) 2026 ShaidK
# 
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
# 
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
# 
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
#

from sycamore.version import SemanticVersion
import pytest

class TestSemanticVersion:
    """
    Tests associated with the class: 'SemanticVersion'
    """

    @pytest.mark.failure
    @pytest.mark.parametrize(
        "version", [
            1,
            1.0,
            True,
            None,
            {},
            ()
        ]
    )
    def test__GIVEN__Invalid_Semantic_Version_Type__WHEN__Validating_Semantic_Version__THEN__Raise_TypeError(self, version: object) -> None:
        with pytest.raises(expected_exception=TypeError, match=f"Invalid type for parameter 'version': expected str, got {type(version).__name__}"):
            SemanticVersion.validate(version=version)

