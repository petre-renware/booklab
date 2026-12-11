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

BOOK_CODE=$1  # retrieved from first argument

echo Working directory is $(pwd)
echo Book code is: $BOOK_CODE

#...hereuare...
rm -R $BOOK_DIR/$BOOK_CODE/
exit_code=$?

# call / request for callback url
curl -G http://localhost:5002/api/delb/finish/ -d code=$BOOK_CODE -d exit_code=$exit_code


deactivate
echo End of building book @ `date`

exit $exit_code

