# My Pkg – Python Wheel Packaging Demo

This project demonstrates how to package a Python application into a **wheel (.whl)** file and install it locally as a native package.

## Project File Structure

```text
my-py-pkg/
├── README.md
├── requirements.txt
├── setup.py
├── my_pkg/
│   ├── __init__.py
│   └── app.py
└── dist/
    └── (generated .whl file appears here after build)
```

## Stepwise Activities Instruction

### 1. Verify Python Environment
```bash
# Ensure Python 3 is installed
python --version

# Ensure pip is installed
pip --version
```

### 2. Build the Wheel
```bash
# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# For macOS and Linux:
source venv/bin/activate
# For Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Build the wheel   
python setup.py bdist_wheel
```

This generates a `.whl` file inside the `dist/` directory.

### 3. Install the Wheel Locally

```bash
pip install dist/my_pkg-0.1.0-py3-none-any.whl
```

This installs the package on your local machine.

### 4. Test the Installed Package

```bash
python -c "from my_pkg.app import greet; greet()"
```

This should print a greeting message to the console. The expected output is:

```text
Hello from My Pkg!
Python wheel packaging demo works!
```

### 5. Simulate Distribution using PyPI

```bash
twine check dist/*
```

This checks the distribution files for any issues before uploading to PyPI. To upload, run:

```bash
twine upload dist/*
```

This uploads the distribution files to PyPI. You need an API Key at PyPI to upload. You can create an account at [PyPI User Account](https://pypi.org/account/register/) and generate an API token.

### 6. Publish to a Local Nexus Repository

Create a PyPI hosted repository in Nexus (for example, `pypi-hosted`) and make sure the Nexus user has permission to upload components. The URL for a local Nexus instance is usually:

```text
http://localhost:8081/repository/pypi-hosted/
```

Set your Nexus username and password in environment variables. Do not commit credentials to this repository.

```bash
export NEXUS_USERNAME=admin
export NEXUS_PASSWORD='your-nexus-password'
```

Check and upload the distributions to Nexus:

```bash
twine check dist/*

twine upload \
    --repository-url http://localhost:8081/repository/pypi-hosted/ \
    --username "$NEXUS_USERNAME" \
    --password "$NEXUS_PASSWORD" \
    dist/*
```

### 7. Install from Nexus

Install the package from the Nexus PyPI repository:

```bash
pip install \
    --index-url http://localhost:8081/repository/pypi-hosted/simple/ \
    my-pkg==0.1.0
```

For a repository that proxies public PyPI, use Nexus's PyPI group repository URL instead of `pypi-hosted` when installing.

### 8. Cleanup: Uninstall the package locally
```bash
# Uninstall the package locally
pip uninstall my_pkg

# Deactivate the virtual environment
deactivate
```

## License

This project is licensed under the MIT License.
