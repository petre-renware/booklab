#!/usr/bin/bash
##
## script used to delete a book: its directory and from catalog
#@ Author: Petre Iordanescu (petre.iordanescu@gmail.com)
##

echo Start delete book @ `date`
$(pdm venv activate)
BOOK_DIR=`pwd`/`dirname $0`
cd $BOOK_DIR
# BOOK_CODE=$(basename `pwd`)  #version used when located in book directory

if [ -z "$1" ]
  then
    echo "Specificati codul cartii..."
    exit 1
fi

BOOK_CODE=$1  # retrieved from first parameter

echo Working directory is $(pwd)
echo Book code is: $BOOK_CODE

exit #...tst ..        

# - variant with filename as <datetime>
# OUT_FILENAME=$(date +%Y%m%dh%H%M)
# - variant with filename as <book_code>
OUT_FILENAME=$BOOK_CODE
#...hereuare...             
mkdir builds -p  # create directory if not exists
mkdocs build &>./builds/$OUT_FILENAME.out.txt
exit_code=$?

# execute & notify info at console
echo mkdocs finished with code $exit_code
echo $exit_code >./builds/$OUT_FILENAME.excode.txt

# create a tar archive with generated book (in docs/)
if [ $exit_code -eq 0 ]; then
  tar -cvf ./builds/$OUT_FILENAME.site.tar ./docs/
fi

# call / request for callback url
curl -G http://localhost:5002/api/bbld/finbld/ -d code=$BOOK_CODE -d exit_code=$exit_code


deactivate
echo End of building book @ `date`

exit $exit_code

