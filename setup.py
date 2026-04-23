from setuptools import setup,find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="RAG Medcal Chatbot",
    version="0.1",
    author="Mohammed Fahad Nalbund",
    packages=find_packages(),
    install_requires = requirements,
)