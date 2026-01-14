import sys
from github import get_repo_status
from utils import print_status
from utils import verdict

if len(sys.argv) != 2:
    print("Usage: repopulse <github_repo_url>")
    sys.exit(1)

url = sys.argv[1]
status = get_repo_status(url)
print_status(status)

