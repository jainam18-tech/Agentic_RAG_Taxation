from setuptools import setup,find_packages

lst_requirements=[]

with open("Requirements.txt","r")as f:
    for line in f.read():
        if line and line.startswith("-"):
            continue
        lst_requirements.append(line)
setup(
    name="Agentic_RAG_Taxation",
    version="0.0.1",
    author="Jainam Parikh",
    author_email="jainamparikh189900@gmail.com",
    packages=find_packages(),
    required_installs=lst_requirements,
    python_required=">=3.9"
)