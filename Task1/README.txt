TASK 1 - LINUX AUTOMATED DEPLOYMENT
Copy deployment.yml into .github/workflows/ in your own Calculator repository.
Keep ci.yml and release.yml unchanged. Check the release workflow name matches.
Only stage deployment.yml. Merge after CI passes, then push a new dotted tag.
Copy watch_deployment.py into the Calculator repository root, next to calculator.py.
From that folder: python3 watch_deployment.py --destination ~/Desktop --interval 30
After deployment, in a second terminal: bash ~/Desktop/run_calculator.sh
Do not stage or push the Watcher or generated files. Use your own public repository.
This is a reconstructed Watcher, not a verified copy of the original tutor script.
