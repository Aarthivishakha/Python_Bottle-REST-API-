from setuptools import find_packages, setup


setup(
    name="bottle-rest-microservice",
    version="1.0.0",
    description="Bottle REST API microservice for Python 2.6",
    packages=find_packages(),
    install_requires=["bottle==0.12.25"],
    test_suite="tests",
)
