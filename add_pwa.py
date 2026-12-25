#!/usr/bin/env python3
"""Add the home-screen app tags (icon, full-screen mode, manifest) to a built guest page.
Usage: python3 add_pwa.py index.html   (edits the file in place; safe to run more than once)"""
import sys
TAGS = """<!-- pwa -->
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="T+O Diary">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="theme-color" content="#f5f6f8">
<link rel="apple-touch-icon" href="apple-touch-icon.png?v=2">
<link rel="icon" type="image/png" href="favicon.png?v=2">
<link rel="manifest" href="manifest.webmanifest?v=2">
<!-- /pwa -->
"""
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
if '<!-- pwa -->' in s:
    a = s.index('<!-- pwa -->'); b = s.index('<!-- /pwa -->') + len('<!-- /pwa -->\n'); s = s[:a] + s[b:]
i = s.index('</title>') + len('</title>\n')
s = s[:i] + TAGS + s[i:]
open(p, 'w', encoding='utf-8').write(s)
print('pwa tags added')
