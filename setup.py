from setuptools import setup, find_packages

setup(
    name="mcqgenerator",
    version="0.0.1",
    author="sneha",
    author_email="sneha@example.com",
    packages=find_packages(),
    install_requires=[
        "langchain",
        "langchain-groq",
        "langchain-community",
        "streamlit",
        "python-dotenv",
        "pypdf"
    ],
)