### Weather API Pipeline ###

# Create Your Folder
>> open git bash
- mkdir weather-api-pipeline
>> create .gitignore and .env file
- touch .gitignore
- touch .env
>> Add your secret files in .gitignore
# Secret file
.env
venv/
__pycache__/
*.db

# Install libraries
- pip install requests
# Create requirements that will list all your dependencies
- pip freeze > requirements.txt


# Always check the interpreter you are using
- Python: Select Interpreter
./venv/bin/python
.\venv\Scripts\python.exe

# Install library for python-dotenv
- pip install python-dotenv
- pip freeze > requirements.txt

# To install the dependencies
- pip install -r requirements.txt

