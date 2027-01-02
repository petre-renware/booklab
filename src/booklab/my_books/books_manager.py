import os
import pysondb
import w3lib.url
import json
import pylibyaml
import yaml  # NOTE: mandatory to import after pylibyank
import rich
from rich import print as rprint
from rich.console import Console as rConsole
from rich.markdown import Markdown as rMarkdown
from pathlib import Path
import jinja2 as j2
import datetime
from dataclasses import dataclass
from typing import Type
from flask import Flask
from werkzeug.urls import quote as url_quote
import subprocess
import glob

from booklab import MY_BOOKS_ROOT
from booklab import EXT_PATH
from booklab import FULL_EXT_URL


@dataclass(frozen = True)
class Results:
    """Define a result model (type) frequently used as return set by MyBook methods.

    Class as data type (model) is defined _frozen_ to protect change its instance
    attribites once created. This is usefull when used as member in other
    objects to protect them to be altered outside the object.
    """
    exit_code: None | bool = None  # Exit code of run method. Usual is the same as method returns.
    exit_text: None | str = None  # Output text of last run method (equivalent of stdout when run a console process).

    @property
    def console_out(self) -> None | str:
        """Return `exit_text` rendered to console format as printed on a simple usual / dumb terminal.
        """
        from rich.console import Console as rConsole
        from rich.markdown import Markdown as rMarkdown
        _console = rConsole()
        _value = rMarkdown(
            "``` console\n" +
            self.exit_text +
            "\n````"
        )
        with _console.capture() as _capture:
            _console.print(_value)
        _value = _capture.get()
        return _value


class MyBooks:
    """
    Class that manage end user books.

    - _Mandatory requirements:_
        - _rendering:_ any Jinja renderings will be made 
          "from string" (ie, using Flask `render_from_string()` which is included)
          or by creating a local Jinja environment.
    """
    MY_BOOKS_URL_prefix: str = "/my-books/"  # URL prefix to add when accesing a book local (generated) site.
    MY_BOOK_URL: str = None  # Instantiated book URL to local (generated) site.
    MY_BOOKS_ROOT: str = MY_BOOKS_ROOT  # Confusing name ? just duplicate the global one in class namespace.
    book_code: str = None  # Instanciated book code.
    db_books_catalog: pysondb = None  # Books catalog data controller.
    db_book_nav: pysondb = None  # Books navigation data controller.
    jinja_env = None  # Jinja environment usable for my_books rendering needs.
    results: Type[Results] = Results(
        exit_code = None,
        exit_text = None,
    )  # Keep result of last run method (for methods that should return composite result).


    def __init__(self,
        db: pysondb = ...,
        book_code: str = ...
    ) -> None:
        """Init an instance of class MyBooks.
        """
        self.MY_BOOKS_ROOT = MY_BOOKS_ROOT  # Confusing name ? just duplicate the global one in class namespace
        self.book_code = book_code
        #
        if db is ...:
            _db_file = str(MY_BOOKS_ROOT) + "/" + "books_catalog.json"
            self.db_books_catalog = pysondb.getDb(_db_file)
        else:
            self.db_books_catalog = db      
        #
        self.MY_BOOK_URL = w3lib.url.canonicalize_url(
            url_quote(
                str(FULL_EXT_URL)
                + str(MyBooks.MY_BOOKS_URL_prefix)
                + str(self.book_code)
                + "/docs/"
            )
        )
        #
        self.db_book_nav = None
        if (_this_bk_path := self.getBookPath()):
            file_dbnav = os.path.join(_this_bk_path, "book_navigation.json")
            if os.path.isfile(file_dbnav):
                self.db_book_nav = pysondb.db.getDb(file_dbnav)
        #
        self.jinja_env = j2.Environment(
            loader = j2.PackageLoader(
                package_name = "booklab.my_books",
                package_path = "."
            ),
            autoescape = j2.select_autoescape()
        )
        #
        self.results = Results(
            exit_code = None,
            exit_text = None
        )


    def getBook(self) -> dict | None:
        """Check for a given book code that is not None, exists in database and is exactly 1 record.

        Return:
            dict: with found record or 
            None: if any of conditiona is not met
        """
        if not self.book_code or not isinstance(self.book_code, str):
            return None
        # Check if record exists and is only one.
        bk_rec = None
        bk_rec = self.db_books_catalog.getBy({"code": self.book_code})
        if bk_rec:
            if isinstance(bk_rec, list):
                # There is more than 1 record and keep only the first one.
                bk_rec = bk_rec[0]
            elif isinstance(bk_rec, dict):
                # Do nothing, record is in right format.
                pass
            else:
                # Unknown record type so exit with None.
                return None
            # Upd key "store_location".
            bk_rec["store_location"] = self.getBookPath()
            # When location exists append `/`to ckear state it as directory otherwise let it unchanged.
            if bk_rec["store_location"]:
                bk_rec["store_location"] += "/"
            # Upd key "preview_url".
            bk_rec["preview_url"] = self.getBookURL()
            if self.db_book_nav:  # Chk if nav definition exisys (as json data-file).
                nav_file = self.db_book_nav.filename
                bk_rec["nav_file_location"] = nav_file
            else:
                bk_rec["nav_file_location"] = None
            # Return updated record.
            return bk_rec
        else:
            return None


    def getBookNav(
            self,
            format: str = None
    ) -> None | dict | str:
        """Get book navigation.

        Navigation info is retrieved from `book_navigation.json` data-file
        and is identified by `self.db_book_nav` pysondb handler.

        Return:
            dict: using `format = "dict"` (default option)
            str: JSON string using `format = "json"`
            str: YAML string using `format = "yaml"`
            None: if not known format
        """
        if not self.db_book_nav:
            return None
        bk_nav_raw_data = self.db_book_nav.getAll()
        bk_nav_data = dict()
        bk_nav_data["nav"] = bk_nav_raw_data
        # Check format param and return accordingly.
        if not format or format is ...:
            format = "dict"  # Default value if not specified or set as None.
        if format == "dict":
            return bk_nav_data
        if format == "json":
            json_nav_data = json.dumps(bk_nav_data, indent=2)
            json_nav_data = f"{json_nav_data}"
            return json_nav_data
        if format == "yaml":
            yaml_nav_data = yaml.safe_dump(bk_nav_data)
            yaml_nav_data = f"{yaml_nav_data}"
            return yaml_nav_data
        return None  # If get here its a bug due to logic error.


    def wrBookNav(self) -> bool:
        """Write out file "book_navigation.yml".

        Return:
            True: if file was written
            False: if file was not written or cannot be read regardless why (usual problem is source file)

        _Lateral effects:_

        - _on disk:_ create / update current book navigation definition file in YAML format (`book_navigation.yml`).
        """
        if not self.db_book_nav:
            return False
        out_file = self.db_book_nav.filename
        out_file = out_file.replace(".json", ".yml")
        out_file = Path(out_file)
        WARNING_CONTENT = (
            "# `nav` section AUTO GENERATED @run-time. DO NOT MODIFY it.\n"
        )
        if not (yaml_content := self.getBookNav(format="yaml")):
            return False
        yaml_content = WARNING_CONTENT + yaml_content
        try:  # Write file.
            out_file.write_text(yaml_content)
        except:
            return False
        try:  # Test if file can be read.
            with out_file.open("r") as f:
                _c = f.read()
            return True
        except:
            return False
        return True


    def getBookPath(self) -> str:
        """Get absolute path of current book root directory.
        """
        my_book_path = os.path.abspath(
            str(self.MY_BOOKS_ROOT) + \
            "/" + self.book_code
        )
        if os.path.isdir(my_book_path):
            return my_book_path
        else:
            return None


    def getBookStruct(self,
        as_relpath: bool = False
    ) -> list:
        """Get book structure: directories and files.

        Arguments:

        `as_relpath`: return items as relative paths to book `doc_src/` directory (meaning shorter names for better visibility)
        """
        my_book_site_path = os.path.abspath(
            str(self.MY_BOOKS_ROOT) + \
            "/" + self.book_code + \
            "/doc_src/"
        )
        bk_struct = []
        _tmp_bk_struct = glob.glob(
            my_book_site_path + "/**",
            recursive=True
        )
        # format list to mark directories
        for _item in _tmp_bk_struct:
            if as_relpath:
                _item = os.path.relpath(
                    _item,
                    start = my_book_site_path
                )
            bk_struct.append(_item)
        return sorted(bk_struct)


    def getBookURL(self) -> str:
        """Get preview URL (redirectable as is) for current book_code.
        """
        return self.MY_BOOK_URL


    def getBooksCatalogJSON(self,
        as_file: bool = False
    ) -> str:
        """Returns Books catalog as raw JSON.

        Arguments:

        `as_file` specify to return only file reference to catalog as absolute path
        """
        _catalog_file = str(MY_BOOKS_ROOT) + "/books_catalog.json"
        if as_file:  # just file refrence as absolute path
            return _catalog_file
        else:  # read content and return
            _data = None
            with open(_catalog_file, "r") as f:
                _data = f.read()
            _data = str(_data)
            return _data


    def getBookSitePackagePath(self) -> str:
        """Get book site archive full absolute path.
        """
        _bk_site_arch_file = self.getBookPath()
        if _bk_site_arch_file:
            _bk_site_arch_file += "/" + self.book_code + ".site.tar"
        else:
            return None
        if os.path.isfile(_bk_site_arch_file):  # chk if fike exists
            return None
        return _bk_site_arch_file


    def renderBookConfig(self) -> Results:
        """Render current book configuration file.
        Produce file `mkdocs.yml` as being the configuration file to build the book.
        File is writen in book root directory.

        Returns:

        - `Results object` reference to `self.results`

        _Lateral effects:_

        - _on disk:_ update current book configuration file (`mkdocs.yml`).
        """
        exit_text = "*** Start book configuration file (mkdocs.yml) rendering"
        book_data = None
        # Get book data for rendering.
        book_data = self.getBook()
        if not book_data:  # If book is not present in catalog force exit.
            exit_text += "\nEROARE: Cartea nu exista in catalog"
            self.results = Results(
                exit_code = False,
                exit_text = exit_text
            )
            return self.results
        # Get book navigation d2finition / configuration
        if not self.db_book_nav:  # If book nav does not exists force exit.
            exit_text += "\nEROARE: Cartea nu are navigarea definita (book_navigation.json)."
            self.results = Results(
                exit_code = False,
                exit_text = exit_text
            )
            return self.results
        # Prepare nav(igation) confuguration.
        exit_text += "\nDate generale incarcate din catalog."
        book_data["nav"] = None
        exit_code = self.getBookNav(format = "yaml")
        if not exit_code:  # If nav config cannot be obtained as YAML then force exit.
            exit_text += "\nEROARE: Cartea nu are navigare definita (book_navigation.json)."
            self.results = Results(
                exit_code = False,
                exit_text = exit_text
            )
            return self.results
        else:  # Rationale: ret of getBookNav() can be None or got value.
            book_data["nav"] = exit_code
            _crtdt = datetime.datetime.now()
        WARNING_CONTENT = f"# nav section AUTO GENERATED @{_crtdt:%Y-%m-%d %H:%M:%S}. DO NOT MODIFY it.\n"
        book_data["nav"] = \
            WARNING_CONTENT \
            + book_data["nav"]
        exit_text += "\nDate navigare incarcate."
        # Render mkdocs_template.yml.
        exit_text += "\nRandare temmplate configurate carte"
        template_cfg_file = "mkdocs_template.yml"
        to_render_file = self.book_code + "/" + template_cfg_file
        #---TST if template file exists.
        _tst1 = os.path.isfile(
            os.path.join(
                self.getBookPath(),
                template_cfg_file
            )
        )
        if not _tst1:
            exit_text += "\nEROARE: Template configurare carte inexistent (mkdocs_template.yml)."
            self.results = Results(
                exit_code = False,
                exit_text = exit_text
            )
            return self.results
        #---EOF ck config template existance. Can continue safe.
        out_file = os.path.join(
            self.getBookPath(),
            "mkdocs.yml",
        )
        out_file = Path(out_file)
        book_cfg = self.jinja_env.get_template(to_render_file)
        try:
            book_cfg = book_cfg.render(book_data = book_data)
        except:
            exit_text += "\nEROARE: randarea mkdocs_template.yml esuata."
            self.results = Results(
                exit_code = False,
                exit_text = exit_text
            )
            return self.results
        else:  # Try block executed correctly.
            exit_text += f"\nRandare template configurare carte executata"
        #
        exit_text += "\nScrierea fisierului mkdocs.yml."
        try:
            out_file.write_text(book_cfg)
        except:
            exit_text += "EROARE: scrierea fisierului mkdocs.yml esuata."
            self.results = Results(
                exit_code = False,
                exit_text = exit_text
            )
            return self.results
        else:  # Try block executed correctly.
            exit_text += f"\nScrierea fisierului mkdocs.yml executata."
        ## If got here, everithing was ok so return True and all result outputs.
        self.results = Results(
            exit_code = True,
            exit_text = exit_text
        )
        return self.results


    def buildBook(self) -> None:
        """Build (mkdocs build) current boook.

        Build current book (ie, `mkdocs build`) in its own directory.
        Method suppose that mkdocs.yml file is good / clear and book content directory (doc_src/) documents are ok and "as-expected",
        that meaning the method just need to run `mkdocs build`, collect output and return.

        Building process will be done through `bk_build.sh` script located in book root directory.
        Script is launched in background and at finish will self-request
        route `/api/bbld/finbld/ ..:` sending all neccesary query parameters.

        _Lateral effects:_

        - _on disk:_ create / update current book static site directory ...my_books/...//builds/`).
        """
        _cmd_path = str(MY_BOOKS_ROOT) + "/" + str(self.book_code) + "/"
        _cmd = _cmd_path + "bk_build.sh &"
        subprocess.run(
            _cmd,
            shell = "True",
            cwd = _cmd_path)
        return


    def finishAfterBuild(self,
        build_date: str,
        exit_code: int
    ):
        """Update JSON books database after a build.

        _Lateral effects:_

        - _on disk:_ update current books catalog file (`books_catalog.jsob`).
        """
        # get JSON record
        book_data = self.getBook()
        if not book_data:  # If book is not present in catalog force exit.
            exit_text += "\nEROARE: Cartea nu exista in catalog"
            self.results = Results(
                exit_code = False,
                exit_text = exit_text
            )
            return self.results
        # construct dixt with data tb.updated
        data_to_wr = {
            "last_build_date": build_date,
            "last_build_exit_code": exit_code,
            "last_build_location": self.getBookPath() + "/builds/"
        }
        self.db_books_catalog.updateById(
            book_data["id"],
            data_to_wr
        )
        return


    def getBookBuiltSite(self,
    ) -> str | None:
        """Returns the archive of site built basically in order to be downloaded
        This method wiill return the absolute path of file.
        """
        _site_archieve = None
        _site_archieve = self.getBookPath()
        if not _site_archieve:
            return None
        _site_archieve += "/builds/" \
            + self.book_code \
            + ".site.tar"
        if os.path.exists(_site_archieve):
            return _site_archieve
        else:
            return None


    def createPhysicalBook(self,
        bk_code: str,
        bk_info: dict
    ) -> Results:
        """Create physical book directory as copy of "book_template".

        Arguments:

        `bk_code` book code directory target where book will be created
        `bk_info` contains book info aquired by web or cli app

        Returns:

        `Reeults` object referinng `exit_code` as result of 
          creating physical book and `exit_text` as dictionary structure
          of new book

        _Lateral effects:_

        - _on disk:_ creates new directory & filrs on disk represing current book physical location.
        """
        # ATTN: both paths MUST be ENDED w /
        _source_bk = str(MY_BOOKS_ROOT) + "/book_template/"  # as book_template pate
        _target_bk = str(MY_BOOKS_ROOT) + "/" + bk_code + "/"  # from book_info short description
        _cmd = "cp -R " + _source_bk + " " + _target_bk
        _cmd_path = str(MY_BOOKS_ROOT) + "/"
        _excode = subprocess.run(
            _cmd,
            shell = "True",
            cwd = _cmd_path
        ).returncode
        # update books_catalog.json
        _crt_date = str(
            datetime.datetime.utcnow().strftime("%Y-%m-%d")
        )
        bk_catalog_entry = dict()
        bk_catalog_entry = {
            "code": bk_code,
            "created_date": _crt_date,
            "created_by": "same as Author",
            "last_update_date": None,
            "last_build_date": None,
            "last_build_exit_code": None,
            "last_build_location": None,
            "store_location": None,
            "preview_url": None,
            "published_location": None,
            "nav_file_location": None
        }
        bk_catalog_entry |= bk_info
        rslt = Results(
            exit_code = _excode,
            exit_text = bk_catalog_entry
        )
        # add or update record to catalog
        _existing_bk_data = self.getBook()
        if not _existing_bk_data:  # add book
            self.db_books_catalog.add(bk_catalog_entry)
        else:  # update book
            _bk_ID = _existing_bk_data["id"] #preserve id
            self.db_books_catalog.updateById(_bk_ID, bk_catalog_entry)
        return rslt


    def deleteBook(self,
        operation: str = "start"
    ) -> bool:
        """Delete a book from catalog and physical location.
        _NOTE_: book is deleted only if flag closed IS NOT set.

        Arguments:

        - `operation` requested operation as:
            - "start" async physically delete book (directory where is located)
            - "finish" delete book from catalog

        Returns:

        - `False | None` if from any reason item was not created

        _Lateral effects:_

        - _on disk:_ update current books catalog file
            (`books_catalog.jsob`) and remove directory for the book.
        """
        bk_data = self.getBook()
        if not bk_data:
            return False
        # chk if book is closed and if exit without dropping it
        if bk_data.get("closed", True):  # any value different that False suppose ir is True
            return False
        bk_id = bk_data["id"]
        _cmd_path = str(MY_BOOKS_ROOT) + "/"
        #
        if operation == "start":
            _cmd = _cmd_path + \
                "bk_delete.sh " + \
                self.book_code + \
                " &"
            _ex_code = subprocess.run(
                _cmd,
                shell = "True",
                cwd = _cmd_path
            ).returncode
            return bool(_ex_code)
        #
        if operation == "finish":
            if os.path.exists(_cmd_path + self.book_code):
                print("Finish DELETE operation - book exists as physycal path. Please recrete it to add in catalog.")
                return False
            self.db_books_catalog.deleteById(bk_id)
            return True
        return None  # unexpected exit


    def createBookItem(self,
        item_code: str,
        item_title: str,
        item_summary: str
    ) -> bool:
        """Create a book structure item in ORGB functionality.
        For item will be created:

            - its directory under book root
            - an `index html` fike to continue editing its content
            - a navigation menu entry (with name as `<item_code>`)

        Returns:

        - `False | None` if from any reason item was not created

        _Lateral effects:_

        - _on disk:_ update current book structure
        """
        bk_data = self.getBook()
        if not bk_data:
            return False
        # chk if book is closed and if exit without dropping it
        if bk_data.get("closed", True):  # any value different that False suppose ir is True
            print("**ATTN acces denied. Book is closed for updates.")
            return False
        bk_id = bk_data["id"]
        bk_root = self.getBookPath() + "/"
        bk_web_root = bk_root + "/doc_src/"
        if not os.path.isdir(bk_web_root):
            print("**ATTN dir web_root missing. It will be created now...")
            subprocess.run(
                "mkdir " + bk_web_root,
                shell = "True",
                cwd = bk_root
            )
        # mk source and target rendering process
        src_render = "./chapter_template.md"
        trg_dir = "./" \
            + bk_data["code"] \
            + "/doc_src/" \
            + item_code
        trg_render = trg_dir \
            + "/index.md"
        _cwd = str(MY_BOOKS_ROOT)
        #TODO wip.here...
        print(f"\n{src_render=}\n") #...tst
        print(f"\n{trg_render=}\n") #...tst
        # create book item diretory
        subprocess.run(
            "mkdir -p " + trg_dir,
            shell = "True",
            cwd = _cwd
        )
        # create index.html as start prebuilt template
        #TODO wip.here...
        ...
        # create nav entry
        ...
        # wr a dedicated JSON file in bk_root
        ...
        return True  # if got here everything is OK




