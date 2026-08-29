from setuptools import setup, find_packages

setup(
    name="my_pkg",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[],
    author="Fykio",
    description="A simple demo app for Python wheel packaging",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    python_requires=">=3.7",
)
