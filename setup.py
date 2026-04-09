from setuptools import setup, find_packages

setup(
    name="autotranslate",
    version="3.0.0",
    description="A global floating text translator for macOS and Windows",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    author="Your Name",
    python_requires=">=3.9",
    packages=find_packages(),
    install_requires=[
        "deep-translator>=1.11.0",
    ],
    extras_require={
        "mac": [
            "pyobjc-framework-ApplicationServices>=9.0",
            "pyobjc-framework-Quartz>=9.0",
            "pyobjc-framework-Cocoa>=9.0",
        ],
        "windows": [
            "keyboard>=0.13.5",
            "pyperclip>=1.8.2",
        ],
        "dev": [
            "pytest>=7.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "autotranslate=main:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: MacOS",
        "Operating System :: Microsoft :: Windows",
    ],
)
