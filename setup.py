# -*- coding: utf-8 -*-
from setuptools import setup

packages = \
['flask_babel']

package_data = \
{'': ['*']}

install_requires = \
['Babel>=2.12', 'Flask>=2.0', 'Jinja2>=3.1', 'pytz>=2022.7']

setup_kwargs = {
    'name': 'flask-babel',
    'version': '4.0.0',
    'description': 'Adds i18n/l10n support for Flask applications.',
    'author': 'Armin Ronacher',
    'author_email': 'None',
    'maintainer': 'Tyler Kennedy',
    'maintainer_email': 'tk@tkte.ch',
    'url': 'https://github.com/python-babel/flask-babel',
    'packages': packages,
    'package_data': package_data,
    'install_requires': install_requires,
    'python_requires': '>=3.8,<4.0',
}


setup(**setup_kwargs)
