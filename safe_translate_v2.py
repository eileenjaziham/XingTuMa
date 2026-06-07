#!/usr/bin/env python
# -*- coding: utf-8 -*-
import os


def safe_replace_po_v2(file_path):
    """Modify .po file carefully:
       - Replace 'pretix' in msgid strings (for products like 'pretixSCAN')
       - Replace 'pretix' in msgstr translations
       - Keep all other content (file paths, comments) untouched
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        lines = content.split('\n')
        modified = False
        new_lines = []
        
        for line in lines:
            original_line = line
            # 只在 msgid 和 msgstr 行替换
            if line.startswith('msgid') or line.startswith('msgstr'):
                if 'pretix' in line:
                    line = line.replace('pretix', '星途码')
            elif line.startswith('#:'):
                # 保持路径注释不变
                pass
            
            if line != original_line:
                modified = True
            
            new_lines.append(line)
        
        fixed_content = '\n'.join(new_lines)
        
        if modified:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(fixed_content)
            print(f"Modified translation in: {file_path}")
        else:
            print(f"No changes needed for: {file_path}")
            
    except Exception as e:
        print(f"Error processing {file_path}: {e}")


if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    django_po = os.path.join(base_dir, "src", "pretix", "locale", "zh_Hans", "LC_MESSAGES", "django.po")
    djangojs_po = os.path.join(base_dir, "src", "pretix", "locale", "zh_Hans", "LC_MESSAGES", "djangojs.po")
    
    safe_replace_po_v2(django_po)
    safe_replace_po_v2(djangojs_po)
    
    print("\nDone!")
