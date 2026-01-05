#!/usr/bin/env python

from distutils.core import setup

setup(name='Kanola',
	version='0.1',
	description='A KDE client for the Music Player Daemon (MPD)',
	author='Martin Lefebvre',
	author_email='dadexter@gmail.com',
	url='http://dadexter.googlepages.com/kanola',
        classifiers=[
            'Development Status :: 4 - Beta',
            'Environment :: X11 Applications',
            'Intended Audience :: End Users/Desktop',
            'License :: GNU General Public License (GPL)',
            'Operating System :: Linux',
            'Programming Language :: Python',
            'Topic :: Multimedia :: Sound :: Players',
            ],
	py_modules = ['mpdclient2', 'kanola', 'kanolaplaylist'],
	scripts = ['kanola'],
	data_files=[('share/pixmaps',['kanola.png'])]
)
