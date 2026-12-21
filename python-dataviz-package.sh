# Packaging script to copy the python-dataviz solutions and update python-dataviz-web
# Should be run after changing any *.ipynb files
# Tested on MacOS only
OUTPUT_DIR=~/Downloads/
PACKAGE_DIR=~/Downloads/python_dataviz
SOLUTIONS_DIR=~/Downloads/python_dataviz_solutions
WEB_DIR=~/projects/python-dataviz-web

mkdir -p $SOLUTIONS_DIR

cp -R code/python_dataviz/solutions/* $SOLUTIONS_DIR/
# Remove assignment solution
rm $SOLUTIONS_DIR/assignment.ipynb
# Update python-dataviz-web repository
cp code/python_dataviz/*.ipynb $WEB_DIR/
cp code/python_dataviz/*.py $WEB_DIR/
cp -R code/python_dataviz/streamlit $WEB_DIR/