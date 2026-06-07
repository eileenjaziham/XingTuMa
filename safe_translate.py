#!/usr/bin/env python
# -*- coding: utf-8 -*-
import os
import re


def safe_replace_po(file_path):
    """Only replace 'pretix' in translation strings (msgstr) in a .po file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        lines = content.split('\n')
        modified = False
        
        # We need to track whether we are in a msgstr block
        in_msgstr = False
        new_lines = []
        
        for line in lines:
            if line.startswith('msgstr'):
                in_msgstr = True
            elif line.startswith('#') or line.startswith('msgid'):
                in_msgstr = False
            
            if in_msgstr and 'pretix' in line:
                # Only replace in msgstr
                old_line = line
                line = line.replace('pretix', '星途码')
                if old_line != line:
                    modified = True
            
            new_lines.append(line)
        
        fixed_content = '\n'.join(new_lines)
        
        if modified:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(fixed_content)
            print(f"Modified translation in: {file_path}")
        else:
            print(f"No modifications needed for: {file_path}")
            
    except Exception as e:
        print(f"Error processing {file_path}: {e}")


if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    django_po = os.path.join(base_dir, "src", "pretix", "locale", "zh_Hans", "LC_MESSAGES", "django.po")
    djangojs_po = os.path.join(base_dir, "src", "pretix", "locale", "zh_Hans", "LC_MESSAGES", "djangojs.po")
    
    safe_replace_po(django_po)
    safe_replace_po(djangojs_po)
    
    print("\nDone!")
