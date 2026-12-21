tags = {'python', 'sql', 'git', 'linux', 'docker', 'api'}
tags.add('fastapi')
if 'django' in tags:
    tags.remove('django')
print(tags)