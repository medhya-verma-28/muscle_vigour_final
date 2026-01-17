from django.shortcuts import render
import sys
import os

# Define the path to the cloned repository folder relative to your current file
repo_path = os.path.join(os.getcwd(), 'repository_name')
sys.path.append(repo_path)

# Now you can import modules from that repository
from source_folder_name import specific_module
model = specific_module.ModelClass()
# ... use the model

# Create your views here.
