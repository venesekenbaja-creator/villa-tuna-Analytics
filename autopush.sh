while true; do
  if ! git diff --quiet || [ -n "$(git ls-files --others --exclude-standard)" ]; then
    git add -A
    git commit -m "auto save $(date '+%Y-%m-%d %H:%M')"
    git push
    echo "Pushed at $(date)"
  else
    echo "No changes at $(date)"
  fi
  sleep 60
done
