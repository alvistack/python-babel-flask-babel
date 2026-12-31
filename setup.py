from setuptools import setup

setup(
    name='flask-babel',
    version='5.1.0',
    description='Adds i18n/l10n support for Flask applications.',
    author='Armin Ronacher',
    maintainer_email='Tyler Kennedy <tk@tkte.ch>',
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Environment :: Web Environment',
        'Intended Audience :: Developers',
        'Operating System :: OS Independent',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Programming Language :: Python :: 3.14',
        'Programming Language :: Python :: Implementation :: CPython',
        'Programming Language :: Python :: Implementation :: PyPy',
        'Topic :: Internet :: WWW/HTTP :: Dynamic Content',
        'Topic :: Software Development :: Libraries :: Python Modules',
    ],
    install_requires=[
        'babel>=2.12',
        'flask>=3.0',
        'jinja2>=3.1',
        'tzdata; sys_platform == "win32"',
    ],
    packages=[
        'flask_babel',
    ],
)
