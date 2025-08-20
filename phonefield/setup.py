from setuptools import setup, find_packages

setup(
    name="django-phonefield",
    version="0.1.0",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "django>=3.2",
        "phonenumbers",
    ],
    python_requires=">=3.8",
    license="MIT",
    description="Django CharField for phone numbers, stored as string and validated with phonenumbers",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/Amir-hash19/django-phonefield",
    classifiers=[
        "Environment :: Web Environment",
        "Framework :: Django",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
)
