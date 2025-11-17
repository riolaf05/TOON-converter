"""
Setup script per la libreria TOON Query.
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="toon-query",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Una libreria Python per eseguire query su SQL e MongoDB e restituire risultati in formato TOON",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/toon-query",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Database",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.7",
    install_requires=[
        "sqlalchemy>=2.0.0",
        "pymongo>=4.0.0",
    ],
)

