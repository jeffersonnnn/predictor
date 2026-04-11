from setuptools import setup

setup(
    name='predictor',
    version='1.0',
    packages=['predictor'],
    install_requires=[
        'numpy==1.22.3',
        'pandas==1.4.2',
        'scikit-learn==1.0.2',
        'matplotlib==3.5.1'
    ]
)