from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="docset",
    version="1.0.0",
    author="DocSet Open Source Team",
    author_email="opensource@docset.in",
    description="A privacy-first, offline-capable document processing engine for Government Exams (SSC, UPSC).",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/dev-electro/ssc-upsc-photo-signature-resizer",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Utilities",
        "Topic :: Multimedia :: Graphics",
    ],
    python_requires=">=3.7",
    install_requires=[
        "Pillow>=10.0.0",
    ],
    entry_points={
        "console_scripts": [
            "docset=docset.cli:main",
        ],
    },
)
