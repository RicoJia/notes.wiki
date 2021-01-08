#! python3
'''
wiki.py - Generate Home.md from the wiki directory.
'''

import os
import re
from string import punctuation


def get_md_h2(origin, md_entry):
    md = open(md_entry.path, 'r', encoding='utf-8')
    h2 = re.compile(r'^## (.+)', re.M)
    for header in h2.findall(md.read()):
        link = header.lower().replace(' ', '-')
        link = ''.join(c for c in link if c not in set(punctuation)-set('-_'))
        origin.write(' | [[%s|%s#%s]]' % (header, md_entry.name[:-3], link))


def search_wiki(file_obj, cur_folder, pre='-'):
    for entry in os.scandir(cur_folder):
        if entry.is_dir():
            file_obj.write('%s %s\n' % (pre, entry.name))
            search_wiki(file_obj, entry.path, ' '*2 + pre)
        if entry.is_file():
            file_obj.write('%s [[%s]]' % (pre, entry.name[:-3]))
            get_md_h2(file_obj, entry)
            file_obj.write('\n')

with open('Home.md', 'w', encoding='utf-8') as home:
    home.write("Bienvenidos a mis notas \n\n")
    for item in sorted(os.scandir(), key=lambda e:e.name):
        if not item.name.startswith('.') and item.is_dir():
            home.write('## %s\n\n' % item.name)
            search_wiki(home, item)
            home.write('\n')
