cp -R ~/projects/GEE-Advanced/01-Reducers code/gee_advanced/

# Download the presentation as PDF and upload it to the GitHub release
OUTPUT_DIR=~/Downloads/
SLIDE_ID="1l3C4p-mwYyDQaERn6QkixMavkKeSz8MzxK9et89ED2E"
SLIDE_NAME="Mastering_Reducers_in_Google_Earth_Engine.pdf"

wget -O "${OUTPUT_DIR}${SLIDE_NAME}" "https://docs.google.com/presentation/d/${SLIDE_ID}/export/pdf"

# --clobber can 404 on a stale asset id, so delete the asset by name first instead.
gh release delete-asset presentations "$SLIDE_NAME" --repo spatialthoughts/courses --yes 2>/dev/null
gh release upload presentations "${OUTPUT_DIR}${SLIDE_NAME}" --repo spatialthoughts/courses
