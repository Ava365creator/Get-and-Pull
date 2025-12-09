# Get-and-Pull

## Simple GET server and Pull Request workflow

This small example adds a minimal Flask GET server and a client script that calls it, plus instructions to create a branch and open a pull request.

**Run locally**:

- Install dependencies:

```bash
pip install -r requirements.txt
```
- Start the server:

```bash
python get_server.py
```
- Call the endpoint:

```bash
python call_get.py
# or
curl http://127.0.0.1:5000/
```

**Create a branch and open a pull request** (replace `feature/simple-get` with your branch name):

```bash
git checkout -b feature/simple-get
git add get_server.py call_get.py requirements.txt README.md
git commit -m "Add simple GET server and client"
git push -u origin feature/simple-get
# Create PR with GitHub CLI (if installed):
gh pr create --fill
# Or open a PR via the GitHub web UI for the pushed branch.
```

**Notes**:

- If you don't have the GitHub CLI installed, install from `https://cli.github.com/` or open a PR in the repository's web interface.
- The `get_server.py` uses Flask and the `call_get.py` uses `requests`.
# Get-and-Pull