# Packaging script to download Geospatial Portfolio Workshop presentations as PDF
# and upload them to the GitHub release
# Tested on MacOS only

OUTPUT_DIR=~/Downloads/

# Update the presentations and upload to releases
SLIDE_IDS=(
    "1BjkdVbgNy9d8wJ3KcRGytiaDkaq8AVAXzMmev1YHUrE"
    "1gPhdcBnQPbQLWJTkW2xqbuL9O-xT5E00iW625dGprP4"
)
SLIDE_NAMES=(
    "Geospatial_Portfolio_Workshop_Introduction_and_Workshop_Overview.pdf"
    "Geospatial_Portfolio_Workshop_Basics_of_Git_GitHub_and_Web_Development.pdf"
)

FILES=()
for i in "${!SLIDE_IDS[@]}"; do
    id="${SLIDE_IDS[$i]}"
    name="${SLIDE_NAMES[$i]}"
    out="${OUTPUT_DIR}${name}"
    wget -O "$out" "https://docs.google.com/presentation/d/${id}/export/pdf"
    FILES+=("$out")
done

# --clobber can 404 on a stale asset id, so delete each asset by name first instead.
for i in "${!SLIDE_NAMES[@]}"; do
    name="${SLIDE_NAMES[$i]}"
    gh release delete-asset presentations "$name" --repo spatialthoughts/courses --yes 2>/dev/null
    gh release upload presentations "${FILES[$i]}" --repo spatialthoughts/courses
done
