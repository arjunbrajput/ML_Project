from setuptools import find_packages, setup # type: ignore

def get_requirements(file_path: str) -> list[str]:
    """This function will return the list of requirements"""
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()
        requirements = [req.replace("\n", "") for req in requirements]
        if "-e ." in requirements:
            requirements.remove("-e .")
    return requirements




setup(
    name="ml_project",
    version="0.1.0",
    description="A machine learning project", 
    author="Arjun",
    author_email="a.b.rajput1112@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements("requirements.txt") # type: ignore
    
    )