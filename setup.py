from setuptools import setup, find_packages

setup(
    name="msf_ai",
    version="0.1",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "scikit-learn",
        "pandas",
        "joblib"
    ],
    entry_points={
        "console_scripts": [
             "msf-ai=msf_ai.msf_ai_cli:main"
        ]
    },
    package_data={
        "msf_ai": ["model/exploit_predictor_model_rf.joblib"],
    },
    author="Jai Harrish Ayyathurai",
    description="AI-powered exploit prediction tool using Metasploit and Nmap scans.",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Topic :: Security",
    ],
)

