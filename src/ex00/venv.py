import os 

venv_path = os.getenv('VIRTUAL_ENV')

if venv_path:
    print(f'your current env is {venv_path}')
else:
    print('env is not activated')