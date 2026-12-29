![License](https://img.shields.io/github/license/ShaidK/Sycamore?style=flat-square&labelColor=2980B9&color=46535E)
![Python Version from PEP 621 TOML](https://img.shields.io/python/required-version-toml?tomlFilePath=https%3A%2F%2Fraw.githubusercontent.com%2FShaidK%2FSycamore%2Frefs%2Fheads%2Fbuild%2Fpyproject.toml)

**PROJECT STRUCTURE**

Following is the structure of the Sycamore Project:

```text
.
├── CHANGELOG
├── LICENSE
├── README.md
│
├── pyproject.toml
├── poetry.lock
│
├── .gitattributes
├── .gitignore
│
├── src
│   └── sycamore
│       ├── version.py
│       └── __init__.py
│
└── tests
    ├── test_version.py
    └── __init__.py
```

**TESTING**

The Project uses a Test-Driven Development approach in order to drive
the development of the Project.

In order to execute the Testing you can execute the following Command:

> _Note: Python Test Markers have been configured within this Project_
> - _`success`: Executes Successful Tests_
> - _`failure`: Executes Failure Tests_ 

```bash
poetry run pytest -v -m <success|failure>
```

Additional Test Coverage has been integrated as well which can be executed
using the following Command:

```bash
poetry run pytest --cov=sycamore
```

**LICENSE**

```text
MIT License

Copyright (c) 2026 ShaidK

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

