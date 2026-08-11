from setuptools import find_packages, setup


setup(
    name="bottle-rest-microservice",
    version="1.0.0",
    description="Bottle REST API microservice for Python 2.7",
    packages=find_packages(),
    install_requires=["bottle==0.13.4"],
    test_suite="tests",
)
