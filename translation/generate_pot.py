import os
import subprocess

pyfile = os.path.abspath('translation\\pygettext.py')
command_base_en = ['python', 'translation\\pygettext.py', '-k', 't2t', '-d', 'en_US', '-p', 'translation\\locale\\en_US\\LC_MESSAGES']
command_base_zh = ['python', 'translation\\pygettext.py', '-k', 't2t', '-d', 'zh_CN', '-p', 'translation\\locale\\zh_CN\\LC_MESSAGES']
source_files = ['genshin_assistant.py']
for root, dirs, files in os.walk(r'source'):
    for d in dirs:
        if '__pycache__' in root or d == '__pycache__':
            continue
        print(os.path.join(root,d))
        source_files.append(f"{os.path.join(root,d)}\\*.py")
print(' '.join(command_base_en + source_files))
subprocess.run(command_base_en + source_files)
print(' '.join(command_base_zh + source_files))
subprocess.run(command_base_zh + source_files)
