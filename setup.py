from setuptools import find_packages, setup # type: ignore

setup(
    name="ml_project",
    version="0.1.0",
    description="A machine learning project", 
    author="Arjun",
    author_email="a.b.rajput1112@gmail.com",
    packages=find_packages(),
    install_requires=[
        "numpy",
        "pandas",
        "scikit-learn",
     
    ],
    
    )