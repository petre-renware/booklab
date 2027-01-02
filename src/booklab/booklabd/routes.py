"""
Module that serve `booklabd` interface api-functions as HTTP routes

Important variables:

- `booklab.booklabd.api_app`: web application object (aka Flask.app)

Author: Petre Iordanescu (petre.iordanescu@gmail.com)
"""

import os
import w3lib.url
from datetime import datetime
from pathlib import Path

from flask import render_template
from flask import redirect
from flask import url_for
from flask import make_response
from flask import Response
from flask import request
from flask import abort
from flask import jsonify
from flask import send_file
from flask import url_for
from werkzeug.urls import quote as url_quote

from booklab.__version__ import __version__
from booklab import EXT_PATH
from booklab import FULL_EXT_URL
from booklab import STATIC_SITE_ROOT

from booklab.booklabd import PROJECT_ROOT
from booklab.booklabd import api_app
from booklab.booklabd import db_books
from booklab.booklabd import db_system
from booklab.booklabd import pjroot_location
from booklab.booklabd import book_form as bkf
from booklab.booklabd import book_orgb_form as bkorgbf

from booklab.my_books.books_manager import MyBooks


# construct redirect url-path prefix (up to static site)
redirect_prefix = url_quote(
    FULL_EXT_URL +
    api_app.static_url_path
)
# construct prefix file-path for docs (static site) directory
docs_prefix = os.path.join(STATIC_SITE_ROOT)


def render_and_write_output(
    source: str,
    target: str,
    **kwargs
):
    """Render from a source file and write output to a target file.
    Typical usage is to prepare a HTML for another pure static web server.

    Arguments:

    `source`, `target` both arguments must be relative to Flask conventions regarding "templates directory", even is starts with `/` character, the real root will be Flask template directory as declared at application instantiate.

    Returns:

    `local URL path` to redirect to view rendered page
    """
    with api_app.app_context():
        rendered_str = render_template(
            source,
            **kwargs
        )
    file_to_write = os.path.join(
        docs_prefix,
        target
    )
    with open(file_to_write, "w") as file:
        file.write(rendered_str)
    redirect_path = url_quote(redirect_prefix + "/" + target)
    return redirect_path


@api_app.route("/api/delb/")
@api_app.route("/api/delb/<string:operation>/")
def api_delb(
    operation: str = ...,
    book_code: str = ...
):
    """Serve _Book delete (delb)_ functionality.

    **Query parameters:** `code` for database `boook_code`

    Arguments:

    `operation` used for async execution:
      "start" when start execution
      "finish" callback when execution finished
    """
    if (book_code is ...) or (book_code is None):
        book_code = request.args.get("code", type = str)
        if not book_code:
            abort(404, description = "No Book specified.")
            return
    if (operation is ...) or (operation == ""):
        operation = "start"
    ret_str = f"Page for <b>delb</b><br>"
    ret_str += f"Request for book with <b>{book_code=}</b> and <b>{operation=}</b><br>"
    my_book = MyBooks(
        db = db_books,
        book_code = book_code
    )
    #
    if operation == "start":
        _ex_code = my_book.deleteBook("start")
        redirect_path = url_quote(redirect_prefix + "/bcat/")
        return redirect(redirect_path)
    #
    if operation == "finish":
        _ex_code = my_book.deleteBook("finish")
        if not ex_code:  # NOT is because UNIX convenention of return from execution (0 if ok)
            redirect_path = url_quote(redirect_prefix + "/bcat/")
            return redirect(redirect_path)
        return "Carte nesteasa.Exista inca fizic... (aceasya esteo eroare asa ca va trebui sa o stergeti manual ...)"
    return ret_str


@api_app.route("/api/newb/", methods=["GET", "POST"])
def api_newb():
    """Serve _New book (newb)_ functionality.
    """
    ret_str = f"Page for <b>newb</b><br>"
    form = bkf.BookInfo()
    if request.method == "POST" and form.validate():
        # collect data entered by form
        bk_code = form.code.data
        bk_info = {
            "short_desc": form.short_desc.data,
            "description": form.description.data,
            "copyright": form.copyright.data,
            "site_author": form.site_author.data,
            "notes": form.notes.data,
            "closed": form.closed.data
        }
        my_book = MyBooks(
            db = db_books,
            book_code = bk_code
        )
        _ret_op = my_book.createPhysicalBook(
            bk_code, bk_info
        )
        # rebuild books catalog and redirect to it
        _ = api_bcat()  # ignore return because is not relevant
        redirect_path = url_quote(redirect_prefix + "/bcat/bcat.html")
        return redirect(redirect_path)
    # render newb_template and return it
    rendered_str = render_template(
        "newb/newb_template.html",
        form = form
    )
    file_to_write = os.path.join(
        docs_prefix,
        "newb/newb.html"
    )
    with open(file_to_write, "w") as file:
        file.write(rendered_str)
    redirect_path = url_quote(redirect_prefix + "/newb/newb.html")
    return redirect(redirect_path)


@api_app.route("/api/bstatus/")
def api_bstatus(book_code: str = ...):
    """Serve _Book status (bstatus)_ functionality.

    **Query parameters:** `code` for database `boook_code`
    """
    ret_str = "nothing to say..."
    if (book_code is ...) or (book_code is None):
        book_code = request.args.get("code", type = str)
        if not book_code:
            abort(404, description = "No Book specified.")
            return
    my_book = MyBooks(
        db = db_books,
        book_code = book_code
    )
    book_data = my_book.getBook()
    if not book_data:
        abort(404, description = "Book not found, does not physically exist.")
        return
    # create Jinja patams with JSON & YAML navigation section
    nav_json = my_book.getBookNav(format = "json")
    nav_yaml = my_book.getBookNav(format = "yaml")
    nav = {
        "fjson": f"{nav_json}",
        "fyaml": f"{nav_yaml}"
    }
    # render bstatus template and write it as html served from static site menu
    rendered_str = render_template(
        "bstatus/bstatus_template.html",
        book_data = book_data,
        nav = nav
    )
    file_to_write = os.path.join(
        docs_prefix,
        "bstatus/bstatus.html"
    )
    with open(file_to_write, "w") as file:
        file.write(rendered_str)
    redirect_path = url_quote(redirect_prefix + "/bstatus/bstatus.html")
    return redirect(redirect_path)


@api_app.route("/api/edibi/", methods=["GET", "POST"])
def api_edibi(book_code: str = ...):
    """Serve _Book Edit Book Info (edibi)_ functionality for all subsequent operations (see argument `operation` for more details.

    **Query parameters:** `code` for database `boook_code`
    """
    if (book_code is ...) or (book_code is None):
        book_code = request.args.get("code", type = str)
        if not book_code:
            abort(404, description = "No Book specified.")
            return
    my_book = MyBooks(
        book_code = book_code
    )
    book_data = my_book.getBook()
    if not book_data:
        abort(404, description = "Book not found' Possible was not yet built.")    
    ret_str = f"Page for <b>edtb</b><br>"
    ret_str += f"Request for book with code <b>{book_code}</b><br>"
    # preload data from database
    form = bkf.BookInfo()
    form.code.data = book_data.get("code")
    form.short_desc.data = book_data.get("short_desc")
    form.description.data = book_data.get("description")
    form.copyright.data = book_data.get("copyright")
    form.site_author.data = book_data.get("site_author")
    form.notes.data = book_data.get("notes")
    form.closed.data = book_data.get("closed")
    # render template and write it as html served from static site menu
    redirect_path = render_and_write_output(
        "edibi/edibi_template.html",
        "edibi/edibi.html",
        book_data = book_data,
        form = form
    )
    return redirect(redirect_path)


@api_app.route("/api/edtb/")
@api_app.route("/api/edtb/<string:operation>/", methods=["GET", "POST"])
def api_edtb(
    operation: str = ...,
    book_code: str = ...
):
    """Serve _Book Edit (edtb)_ functionality for all subsequent operations (see argument `operation` for more details.

    **Query parameters:** `code` for database `boook_code`

    **Route parameters:**

    - `"operation"`: route part to specify operation to be performed as:
        - `""`: display Edit Book dedicated page
        - `"edibi"`: edit book info
        - `"orgb"`: edit book structure & navigation
        - TODO ...more operations
    """
    if (book_code is ...) or (book_code is None):
        book_code = request.args.get("code", type = str)
        if not book_code:
            abort(404, description = "No Book specified.")
            return
    if (operation is ...) or (operation is None):
        operation = "display"
    ret_str = f"Page for <b>edtb</b><br>"
    ret_str += f"Request for book with code <b>{book_code}</b><br>"
    #
    my_book = MyBooks(
        book_code = book_code
    )
    book_data = my_book.getBook()
    if not book_data:
        abort(404, description = "Book not found' Possible was not yet built.")
    orgb_data = my_book.getBookStruct(
        as_relpath = True
    )
    #
    if operation == "display":
        # render template and write it as html served from static site menu
        redirect_path = render_and_write_output(
            "edtb/edtb_template.html",
            "edtb/edtb.html",
            book_data = book_data,
            orgb_data = orgb_data
        )
        return redirect(redirect_path)
    #
    if operation == "edibi":
        # for this op there is a dedicated route so redirect to it
        _dest = "/api/edibi/?code=" + book_code
        redirect_path = FULL_EXT_URL + "/" + _dest
        return redirect(redirect_path)
    #
    if operation == "orgb":
        # for this op there is a dedicated route so redirect to it
        _dest = "/api/orgb/?code=" + book_code
        redirect_path = FULL_EXT_URL + "/" + _dest
        return redirect(redirect_path)
    #TODO maybe more operations
    ret_str += f"<br>{operation=}"
    return ret_strc


@api_app.route("/api/orgb/")
@api_app.route("/api/orgb/<string:operation>/", methods=["GET", "POST"])
def api_orgb(
    book_code: str = ...,
    section: str = ...,
    operation: str = ...
):
    """Serve _Book structure & navigation organization (orgb)_ functionality.

    **Query parameters:**

    - `code` for database `boook_code`
    - `section` for section code in editing it

    **Route parameters:**

    - `"operation"`: route part to specify operation to be performed as:
        - `""`: display Organization Book dedicated page
        - `savsect` sav2 an orgb it3mc type  section (directory)
        - `edisect` edit an orgb item of type section (directory)
        - `delsect` delete an orgb item-f any type
        - `uplditem` upload an orgb item (file)
    """
    if (book_code is ...) or (book_code is None):
        book_code = request.args.get("code", type = str)
        if not book_code:
            abort(404, description = "No Book specified.")
            return
    if (operation is ...) or (operation is None):
        operation = "display"
    ret_str = f"Page for <b>orgb</b><br>"
    ret_str += f"Request for book with code <b>{book_code}</b><br>"
    #
    my_book = MyBooks(
        book_code = book_code
    )
    book_data = my_book.getBook()
    if not book_data:
        abort(404, description = "Book not found' Possible was not yet built.")
    # load form
    form = bkorgbf.BookStructureItem()
    #
    if operation == "display":
        bk_list = []
        bk_list = my_book.getBookStruct(
            as_relpath = True
        )
        # format list as separeditems on line
        bk_list = "\n".join(bk_list)
        # render template and write it as html served from static site menu
        redirect_path = render_and_write_output(
            "orgb/orgb_template.html",
            "orgb/orgb.html",
            book_data = book_data,
            form = form,
            bk_list = bk_list
        )
        return redirect(redirect_path)
    #
    if operation == "savsect":
        if request.method == "POST" and form.validate():
            my_book.createBookItem(
                item_code = form.code.data,
                item_title = form.nav_name.data,
                item_summary = form.summary.data
            )
            if form.save_stay.data:
                # return to myself for display operation
                _dest = "/api/orgb/?code=" + book_code
                redirect_path = FULL_EXT_URL + "/" + _dest
                return redirect(redirect_path)
            if form.save_exit.data:
                # return to edtb for display operation
                _dest = "/api/edtb/?code=" + book_code
                redirect_path = FULL_EXT_URL + "/" + _dest
                return redirect(redirect_path)
    #TODO... test.point.here ...
    #
    if operation == "edisect":
        if (section is ...) or (section is None) or (section == ""):
            section = request.args.get("section", None, type = str)
            #TODO operation code here ...
        ret_str += f"<br>operation <b>{operation=}</b> and <b>{section=}</b> WIP..."
    #
    if operation == "delsect":
        if (section is ...) or (section is None) or (section == ""):
            section = request.args.get("section", None, type = str)
            #TODO operation code here ...
        ret_str += f"<br>operation <b>{operation=}</b> and <b>{section=}</b> WIP..."
    #
    if operation == "uplditem":
        if (section is ...) or (section is None) or (section == ""):
            section = request.args.get("section", None, type = str)
            #TODO operation code here ...
        ret_str += f"<br>operation <b>{operation=}</b> and <b>{section=}</b> WIP..."
    #
    ... #TODO maybe more operations
    return ret_str


@api_app.route("/api/prvb/")
def api_prvb(book_code: str = ...):
    """Serve _Book preview (prvb)_ functionality.
    **Query parameters:** `code` for database `boook_code`
    """
    if (book_code is ...) or (book_code is None):
        book_code = request.args.get("code", type = str)
        if not book_code:
            abort(404, description = "No Book specified.")
            return
    my_book = MyBooks(
        db = db_books,
        book_code = book_code
    )
    book_data = my_book.getBook()
    if not book_data:
        abort(404, description = "Book not found' Possible was not yet built.")
    book_redirect_url = my_book.getBookURL()
    return redirect(book_redirect_url)


@api_app.route("/api/bbld/")
@api_app.route("/api/bbld/<string:operation>/")
def api_bbld(
    operation: str = ...,
    book_code: str = ...,
    exit_code: int = ...
) -> str:
    """Serve _Book build (bbld)_ functionality.

    **Query parameters:**

    - `operation` fot build exact operation as:
        - "" display main building page
        - "startbld" start a build process in backgroud
        - "finbld" callbak when build process ends
    - Next parameters are relevant only for "finbld" operation (otherwise are ignored):
        - `code` for database `boook_code`
        - `exit_code` exit code of buildind process when calkback in called
    """
    if (book_code is ...) or (book_code is None):
        book_code = request.args.get("code", type = str)
        if not book_code:
            abort(404, description = "No Book specified.")
            return
    if (exit_code is ...) or (exit_code is None):
        exit_code = request.args.get("exit_code", type = int)
        if not exit_code:
            exit_code = 1  #  suposing faulted execution (ubix standard)
    if (operation is ...) or (operation is None) or (operation == ""):
        operation = "showbld"
    ret_str = f"Page for <b>bbld</b><br>"
    ret_str += f"Request for book with code <b>{book_code}</b><br>"
    ret_str += f" operation = {operation}<br>"
    ret_str += f" exit code = {exit_code}<br>"
    # create an instance of MyBooks
    my_book = MyBooks(
        db = db_books,
        book_code = book_code
    )
    book_data = my_book.getBook()
    if not book_data:
        abort(404, description = "Book not found, does not physically exist.")
        return # this is not reachable but is left for evidence
    #
    if operation == "showbld":  # display build page case
        # get console out of last build
        _file = book_data["last_build_location"]
        if _file is None:
            console_out = "Nu exista inca date"
            excode = "Nu exista inca date"
        else:
            _file += "/" + book_code + ".out.txt"
            console_out = None
            try:
                console_out = Path(_file).read_text()
            except:
                console_out = None
            if not console_out:
                ret_str += "<br><br>No build done ..."
            # get exit code of last build
            _file = book_data["last_build_location"]
            _file += "/" + book_code + ".excode.txt"
            excode = None
            try:
                excode = Path(_file).read_text()
            except:
                excode = None
            if not excode:
                ret_str += "<br><br>No build done ...."
            excode = int(str(excode)) if excode is not None else None
        # add new fields to dict with data used 9n render9ng temolate
        book_data["console_out"] = console_out
        book_data["excode"] = excode
        book_data["site_archive_file"] = my_book.getBookSitePackagePath()
        # render bbld_template and write it as html served from static site menu
        rendered_str = render_template(
            "bbld/bbld_template.html",
            book_data = book_data
        )
        file_to_write = os.path.join(
            docs_prefix,
            "bbld/bbld.html"
        )
        with open(file_to_write, "w") as file:
            file.write(rendered_str)
        redirect_path = url_quote(redirect_prefix + "/bbld/bbld.html")
        return redirect(redirect_path)
    #
    if operation == "finbld":  # callback for build finish case
        _build_date = str(datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S"))
        my_book.finishAfterBuild(
            build_date = _build_date,
            exit_code = exit_code
        )
        return ret_str
    #
    if operation == "startbld":  # start a build 9n background (call `bk_build.sh &` for this book)
        my_book.buildBook()
        redirect_path = url_quote(redirect_prefix + "/bbld/bbld_notification.html")
        return redirect(redirect_path)
    abort(404, description = "Operation unknown.")
    return


@api_app.route("/api/dplb/")
def api_dplb(book_code: str = ...):
    """Serve _Book delivery / download (dplb)_ functionality.

    **Query parameters:** `code` for database `boook_code`
    """
    if (book_code is ...) or (book_code is None):
        book_code = request.args.get("code", type = str)
        if not book_code:
            abort(404, description = "No Book specified.")
            return
    ret_str = f"Page for <b>dplb</b><br>"
    ret_str += f"Request for book with code <b>{book_code}</b><br>"
    my_book = MyBooks(
        db = db_books,
        book_code = book_code
    )
    _bk_site = my_book.getBookBuiltSite()
    if _bk_site is None:  # nothing to download
        return "Nu a fost inca construita (build) cartea..."
    return send_file(
        _bk_site,
        as_attachment = True
    )


@api_app.route("/api/bcat/")
def api_bcat():
    """Serve _Books catalog (bcat)_ functionality.
    """
    bcat_records = None
    bcat_records = db_books.getAll()
    if not (type(bcat_records) == type(list())):
        bcat_records = list().append(bcat_records)  # make it list if is not (when just 1 record)
    # render bcat template and write it as html served from static site menus
    rendered_str = render_template(
        "bcat/bcat_template.html",
        bcat_data = bcat_records
    )
    file_to_write = os.path.join(
        docs_prefix,
        "bcat/bcat.html"
    )
    with open(file_to_write, "w") as file:
        file.write(rendered_str)
    redirect_path = url_quote(redirect_prefix + "/bcat/bcat.html")
    return redirect(redirect_path)


@api_app.route("/api/jsonbcat/")
def jsonbcat():
    """Return Books Catalog as raw JSON format.
    """
    my_book = MyBooks(
        db = db_books,
        book_code = "_"
     )  # book code argument don't care in this function
    _bcatJSON = my_book.getBooksCatalogJSON(as_file = False)
    resp= Response(
        response = _bcatJSON,
        status = 200,
        mimetype="application/json"
    )
    return resp


@api_app.route("/api/version/")
def version():
    """Return Booklab application version as pure plain raw text (no html).
    """
    response = make_response(__version__, 200)
    response.mimetype = "text/plain"
    return response


@api_app.route("/")
def index():
    """Serve accessing application home page.
    This route is an alternate option way (but usually the expected one from an end user) to access static site main / home page.
    """
    redirect_path = w3lib.url.canonicalize_url(
        url_quote(redirect_prefix + "/index.html")
    )
    return redirect(redirect_path)


@api_app.route("/api/about/")
def about():
    """Construct and request for _About Booklab_ page.
    """
    rendered_str = render_template(
        "about/about_template.html",
        version = __version__
    )
    file_to_write = os.path.join(
        docs_prefix,
        "about/about.html"
    )
    with open(file_to_write, "w") as file:
        file.write(rendered_str)
    redirect_path = w3lib.url.canonicalize_url(
        url_quote(redirect_prefix + "/about/about.html")
    )
    return redirect(redirect_path)





