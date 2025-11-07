# setup.py
from setuptools import setup, find_packages
import os

# Lire le README pour la description longue
def read_file(filename):
    with open(os.path.join(os.path.dirname(__file__), filename), encoding='utf-8') as f:
        return f.read()

setup(
    name='simulateur-trafic-routier',
    version='1.0.0',
    author='NadaJoobeur',  # ← Remplacez par votre nom
    author_email='nadajbr725@gmail.com',  # ← Remplacez par votre email
    description='Un simulateur de trafic routier avec gestion de véhicules, routes et analyses statistiques',
    long_description=read_file('README.md'),
    long_description_content_type='text/markdown',
    url='https://github.com/NadaJoobeur/simulateur-trafic',  # ← Votre repo GitHub
    project_urls={
        'Bug Reports': 'https://github.com/NadaJoobeur/simulateur-trafic/issues',
        'Source': 'https://github.com/NadaJoobeur/simulateur-trafic',
        'Documentation': 'https://github.com/NadaJoobeur/simulateur-trafic/wiki',
    },
    packages=find_packages(exclude=['tests*']),
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'Intended Audience :: Education',
        'Intended Audience :: Science/Research',
        'Topic :: Scientific/Engineering',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Operating System :: OS Independent',
    ],
    keywords='traffic simulation transport routing vehicles statistics',
    python_requires='>=3.8',
    install_requires=[
        # Ajoutez vos dépendances ici si nécessaire
    ],
    extras_require={
        'dev': [
            'pytest>=7.0',
            'pytest-cov>=4.0',
            'coverage>=7.0',
        ],
        'test': [
            'pytest>=7.0',
            'pytest-cov>=4.0',
        ],
    },
    package_data={
        'simulateur_trafic': ['data/*.json'],
    },
    include_package_data=True,
    entry_points={
        'console_scripts': [
            'simulateur-trafic=simulateur_trafic.main:main',
        ],
    },
    zip_safe=False,
)