import re
import sys

def bump_version(version_file='version.txt', part='patch'):
    try:
        with open(version_file, 'r') as f:
            version = f.read().strip()
    except FileNotFoundError:
        version = '1.0.0'
    
    major, minor, patch = map(int, version.split('.'))
    
    if part == 'major':
        major += 1
        minor = 0
        patch = 0
    elif part == 'minor':
        minor += 1
        patch = 0
    elif part == 'patch':
        patch += 1
    
    new_version = f'{major}.{minor}.{patch}'
    
    with open(version_file, 'w') as f:
        f.write(new_version)
    
    print(f'Version bumped: {version} -> {new_version}')
    return new_version

if __name__ == '__main__':
    part = sys.argv[1] if len(sys.argv) > 1 else 'patch'
    bump_version(part=part)
