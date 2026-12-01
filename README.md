# 3R-package-demo

A Python application developed for the
Repeatability, Reproducibility, and Replicability (3R) course.

Author: Shao Chien Chang

Current release: 0.1.0

## Features

- Hello World message generation
- Product yield rate calculation
- Integer input validation
- Invalid input and division-by-zero protection
- Automated unit and integration tests
- Continuous integration with GitHub Actions
- Docker-based reproducible execution

## Requirements

- Python 3.12 (tested with Python 3.12.10)
- Git
- pip
- Docker (for container-based execution)

## Installation

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip install -e ".[test]"
```

## Usage

### Hello World

```bash
three_r_package --message="Hello 3R"
```

Expected output:

```text
Hello world!: Hello 3R
```

### Yield Rate Calculator

The yield rate is calculated as:

Yield rate (%) = Passed / Total * 100

```bash
three_r_package --passed 965 --total 1000
```

Expected output:

```text
Yield rate: 96.50%
```

Both product counts must be integers.
The total must be positive, and the passed count
must be between zero and the total.

## Docker Usage

Docker Hub repository:

https://hub.docker.com/r/s1234560108/three_r_package/tags

### Pull the Image

```bash
docker pull s1234560108/three_r_package:0.1.0
```

### Run the Yield Calculator

```bash
docker run --rm s1234560108/three_r_package:0.1.0 --passed 965 --total 1000
```

Expected output:

```text
Yield rate: 96.50%
```

### Check the Version

```bash
docker run --rm s1234560108/three_r_package:0.1.0 --version
```

### Build Locally

```bash
docker build -t three_r_package .
docker run --rm three_r_package --passed 965 --total 1000
```

The published image currently supports linux/arm64.
Other CPU architectures may require emulation
or a separate compatible build.

## Testing

```bash
python -m pytest
make test-pytest
```

Session 3 test results:

- Unit tests: 15 passed
- All tests: 25 passed
- Test coverage: 89%
- Pylint: 10.00/10

Coverage summary:

```text
TOTAL    45    5    89%
```

## Test-Driven Development

The integer input validation feature was developed
using the Red-Green-Refactor cycle.

1. Red: Write tests that reject non-integer product counts.
2. Green: Implement integer input validation.
3. Refactor: Improve unit and integration test organization.

## Continuous Integration

GitHub Actions automatically runs:

- test-pytest
- test-formatting-linting

A controlled test failure was introduced and corrected
to demonstrate the Green-Red-Green CI workflow.

## Code Quality

```bash
make format
make test-all
```

Individual checks:

```bash
make test-isort
make test-black
make test-flake8
make test-pylint
make test-pytest
```

## Project Structure

- `src/`: Python package and command-line interface
- `tests/unit/`: Unit tests
- `tests/integration/`: Integration tests
- `setup.cfg`: Package configuration
- `pyproject.toml`: Build configuration
- `requirements.txt`: Runtime dependencies
- `Makefile`: Development commands
- `.github/workflows/`: Continuous integration
- `Dockerfile`: Container configuration

## Release Information

- Python package version: 0.1.0
- Git release tag: v0.1.0
- Docker image: s1234560108/three_r_package:0.1.0

## Template

Generated using the application template from the
course repository:

https://github.com/drweihungpan-lab/devops-python-package-template

Minor configuration and formatting changes were made
for Python 3.12 compatibility.

Cloud release and Docker linting in CI are disabled
until the required infrastructure is configured.

Template source commit:

13120a294e5b724956d57eecd7df2bdbe32f9c8a
