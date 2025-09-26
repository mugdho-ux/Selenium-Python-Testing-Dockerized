import os
from webdriver_manager.core.manager import get_cache_path

# Print the user's home directory for debugging
print("Current user home directory:", os.path.expanduser('~'))

# Use the get_cache_path() method directly from the manager module
print("WebDriverManager cache root directory:", get_cache_path())