from setuptools import find_packages, setup

with open("requirements.txt", "r") as f:
    requirements = f.read().splitlines()

with open("README.md", "r") as f:
    long_description = f.read()

setup(
    name='terminal',
    version='1.1.0',
    install_requires=requirements,
    packages=find_packages(exclude=['tests', 'tests.*']),
    url='https://github.com/carlovinggio/terminal',
    license='MIT',
    author='carlovinggio',
    author_email='carlovinggio1111@gmail.com',
    description='Terminal capabilities',
    long_description=long_description,
    long_description_content_type='text/markdown',
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    include_package_data=True,
)