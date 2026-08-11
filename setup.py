from setuptools import find_packages, setup


setup(
    name="bottle-rest-microservice",
    version="1.0.0",
    description="Bottle REST API microservice for Python 3.4",
    python_requires=">=3.4,<3.5",
    packages=find_packages(),
    install_requires=["bottle==0.12.25"],
    test_suite="tests",
)
