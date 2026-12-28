#!/usr/bin/env python
# -*- coding: utf-8 -*- #
from __future__ import unicode_literals

AUTHOR = u'Jon V <h2>Building systems for Super Intelligence</h2>'
SITENAME = u'Jon.IO'
SITEURL = u''
TIMEZONE = u'America/Los_Angeles'

# RELATIVE_URLS makes Pelican override the {{ SITEURL }} template
# variable per-page with a relative dot-path, so it can't be used to
# build absolute URLs (e.g. og:image/twitter:image) — use this instead.
SITE_ABSOLUTE_URL = u'https://jon.io'

PATH = 'content/'

DEFAULT_LANG = 'en'
DEFAULT_DATE = "fs"

THEME = 'mytheme'
CSS = 'theme/css'
IMAGES = 'theme/images'
JS = 'theme/js'

STATIC_PATHS = ['images', 'raw']

EXTRA_PATH_METADATA = {
    'raw/metaverse2021.html': {
        'path': 'metaverse2021.html'
    },
    'raw/metaverse2022.html': {
        'path': 'metaverse2022.html'
    },
    'raw/metaverse2022-hackathon.html': {
        'path': 'metaverse2022-hackathon.html'
    },
    'raw/metaverse2023.html': {
        'path': 'vaim.html'
    },
    'raw/metaverse2025.html': {
        'path': 'vaim2025.html'
    },
    'raw/vaim2026.html': {
        'path': 'vaim2026.html'
    },
    'raw/404.html': {
        'path': '404.html'
    },
    'raw/youtube.html': {
        'path': 'youtube.html'
    },
    'raw/vctears.html': {
        'path': 'vctears.html'
    },
    'raw/links.html': {
        'path': 'links.html'
    },
    'raw/funding-rules/index.html': {
        'path': 'funding-rules/index.html'
    },
    'raw/tinyrick/compare/index.html': {
        'path': 'tinyrick/compare/index.html'
    },
    'raw/tinyrick/kids/index.html': {
        'path': 'tinyrick/kids/index.html'
    },
    'raw/tinyrick/harnesses/index.html': {
        'path': 'tinyrick/harnesses/index.html'
    },
    'raw/tinyrick/omarchy/index.html': {
        'path': 'tinyrick/omarchy/index.html'
    },
    'raw/tinyrick/index.html': {
        'path': 'tinyrick/index.html'
    },
    'raw/cutflow/index.html': {
        'path': 'cutflow/index.html'
    },
    'raw/cutflow/mediabunny.min.js': {
        'path': 'cutflow/mediabunny.min.js'
    }
}

ARTICLE_EXCLUDES = ['raw']

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = 'feeds/all.atom.xml'
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

RELATED_POSTS_MAX = 4

DEFAULT_PAGINATION = 10

DIRECT_TEMPLATES = ['advisory', 'index', 'archives', 'premium', 'store']

PAGINATED_TEMPLATES = {
    'index': None,
    'tag': None,
    'category': None,
    'author': None,
    'archives': None
}

# Uncomment following line if you want document-relative URLs when developing
RELATIVE_URLS = True

ARTICLE_URL = '{slug}'
PAGE_URL = 'pages/{slug}'
CATEGORY_URL = 'category/{slug}'

PLUGINS = ['sitemap', 'related_posts']

SITEMAP = {"format": "xml"}
