#
# File: version.py | Note: Following file maintains validation of the Semantic Version 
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

from semver import Version

class SemanticVersion:
    """
    Validates whether the inputted string conforms to Semantic Version.
    """

    @staticmethod
    def validate(version: str) -> bool:
        """
        Validates whether the provided parameter ``version`` conforms to 
        Semantic Version.
        
        :param version: Semantic Version string to validate
        :return: ``True`` if string is valid, else ``False``
        :raises TypeError: if parameter is not type ``str``
        """
        if not isinstance(version, str):
            raise TypeError(f"Invalid type for parameter 'version': expected str, got {type(version).__name__}")

        return Version.is_valid(version=version.lstrip("Vv"))

