**BookLab**

[TOC]


# CHANGELOG

<!-- release template
## tbd... [0.xx] - unreleased
### FEATURES
* ...required...
### RELEASE NOTES
* ...optional... (should be a link to relnotes/<this.version>_relnotes.txt)
### FIXED BUGS
* ...optional...
### DEPERECATED
* ...optional...
### REMOVED
* ...optional...
### CHANGELOG
* ...required
-->



## ... #TODO future things:
* tbd... Jupiter Notebooks
* tbd... ref command "Verificare" (code-name `bstatus`):
* tbd... upd book build/ to include also the full book archieve as subject to EXPORT to other system (the book complete directory as is now): <bk_code>.export.tar
* tbd... on build upd mkdoks.yml of book



## [0.14] - not released
### FEATURES
* Implement Book Organization (`orgb`) functionality
* Enhance Book Build (`bbld`) functionalitiy with book configuration (mkdocs.yaml) render
* Enhance Edit Book Info (`edibi`) functionalities with book configuration (mkdocs.yaml) render
### DEPRECATED
* nav items as specialized section in mkdocs.yml
### CHANGELOG
* [0.14b...] Enhance Edit Book Info (`edibi`) functionality with book configuration (mkdocs.yaml) render with book data
    - ... [0.14.dev...]
* [0.14b...] Enhance Edit Book Info (`edibi`) functionality with book configuration (mkdocs.yaml) render with book data
    - ... [0.14.dev...]
    - ... [0.14.dev...]
    - ... [0.14.dev...]
* [0.14b...] Book Organization (`orgb`) functionality
    - ... [0.14.dev...]
    - ... [0.14.dev...] del navigation JSON & YAML files as usless
        upd MyBooks class
    - ... [0.14.dev...]
    - ... [0.14.dev...]
    - ... [0.14.dev...]
    - [0.14.dev41] upd MyBooks.createBookSection() as:
        - (a) directory of section
        - (b) upd chapter_template.md for form field names
        - (c) clean code up here for 0.14.dev41 build
        - (... d) render index.md from chapter_template:l.md
        - (?) force a Book Build
    - [0.14.dev40] upd chapter_template.md from my_books/ to add summary field, also enlarge summay field in book_orgb_form.py
    - [0.14.dev39] upd orgb/ route to get query arg <section> fo rrequired operations
    - [0.14.dev38] fix bug in edtb_template.md ref displaying orgb item in table
    - [0.14.dev37] clear and draft skeleton for orgb/... routte + close edtb_template.md
    - [0.14.dev36] upd edtb_template.md for more intuitive operations
    - [0.14.dev35] clean code up here
    - [0.14.dev34] upd edtb_template.md set Jinja to populate table with book structure (aoso upd routes and books manager)
    - [0.14.dev33] upd draft edtb_template.md put a table with book structure
    - [0.14.dev32] enhance edtb UI presenting book structure in mainn page
    - [0.14.dev31] clean orgb code an "reduce" list of structure items to relative paths to book doc_src/ to improve visibility
    - [0.14.dev30] upd getBookStruct() to traverse recursively whole structure
    - [0.14.dev29] following items:
        - upd MyBooks new meth getBookStruct() to return book structure /dirs and files)
        - upd orgb/ route to list book existing structure dirs and files)
    - [0.14.dev28] clean orgb functionality code an dirs
    - [0.14.dev27] improve app scripst to manage booklabd server (.../scripts/server-run.sh)
    - [0.14.dev26] fix target file name for chapter in orgb funtionality
    - [0.14.dev25] cleanify orgb components
    - [0.14.dev24] fix MyBooks.createBookItem() src & trg variables to start from my_books/ dir as root directory od J9nja environnent set in books_manager.py
    - [0.14.dev23] upd MyBooks.createBookItem() set variables for source and target files for rendering
    - [0.14.dev22] upd index_template and book_orgb_form.py with more clear variable names and places
    - [0.14.dev21] upd bcat page to show cl0sed flag value
    - [0.14.dev20] upd index_template.md to be Jinja geberated with info in ORGB functionality
    - [0.14.dev19] PASS: fix + retest and finalize `index_template.md`
    - [0.14.dev18] FAILED: test and finalize `index_template.md`
    - [0.14.dev17] fix 0.14.dev16 copying errors
    - [0.14.dev16] upd my_books content & renamed bk_section_head.txt to `index_template.md`
    - [0.14.dev15] add `.../my_books/bk_section_head.txt` as descriptorto stay in front of index.html chapter / section document as alternative to navigation from  mkdocs.yaml config file
    - [0.14.dev14] upd `MyBooks.createBookItem()` create dir  `doc_src/` if does not exists
    - [0.14.dev13] upd `MyBooks.createBookItem()` set bk_web_root to `<bk_root>/doc_src/`
    - [0.14.dev12] clean bstatus page
    - [0.14.dev11] mk 1st `MyBooks.createBookItem()`
    - [0.14.dev10] upd MyBooks test if book closed before delete and forbid if
    - [0.14.dev9] clean code from previous updates
    - [0.14.dev8] upd orgb_template.md fix book_code sending
    - [0.14.dev7] upd orgb_template.md chg exit option from checkbox to a dedicated button and up route orgb/ to reflect that
    - [0.14.dev6] fix orgb_template.md for "Adaugare" button presentation in UI
    - [0.14.dev5] upd orgb_template.md with defined form fields in 0.14.dev4 issue
    - [0.14.dev4] mk `BookStructureItem` for ORGB functionality `.../booklabd/book_orgb_form.py`
    - [0.14.dev3] clean edtb_template
    - [0.14.dev2] upd route orgb/ add route parameter <`operaion/`> as string to differentiate required operation
    - [0.14.dev1] mk 1st draft of `orgb_template.md`
    - [0.14.dev0] init environnent, routes, documentation, static site, action plan


## [0.13] - 22.dec.2026
### FEATURES
* Implement Edit Book Info (`edibi`) functionality
### FIXED BUGS
* View bookcs catalog as raw JSON format in dynammic mode (just in time)
### CHANGELOG
* [0.13b14] Edit Book info (`edibi`) functionality as part of 'edtm/' functionaloty
    - [0.13.dev14] clean edtb_template.md and upd system design doc for this new functionality
    - [0.13.dev13] clean code for  edibi/ and edibi_template and fix redirect addressing from edtb/edibi/
    - [0.13.dev12] fix edibi_template for readonly field code
    - [0.13.dev11] upd edibi/ route for form loading as in newb/ (NOTE: template will keep submit action ref to newb/ being able to perform book info overwrite if exists)
    - [0.13.dev10] clean edibi/ route
    - [0.13.dev9] clean edtb/ route
    - [0.13.dev8] clean edibi_template.md and fix gross errors of rendering
    - [0.13.dev7] mk 1st draft `edibi` route both in static and dynamic server
    - [0.13.dev6] upd edtb page & operation coresponding pages / routes
    - [0.13.dev5] clear code and in routes generalize `render_and_write()` as a function to render from string and writeoutput to a html fike for another static web server
    - [0.13.dev4] upd route edtb/ with getting book data (instanciate MyBook)
    - [0.13.dev3] upd MyBook to default parameter `db_books` from JSON catalog in its directory
    - [0.13.dev2] upd route `edtb/` operation "" (show edtb page)
    - [0.13.dev1] upd route `edtb/` operation "" (show pagee)
    - [0.13.dev0] prepare UI environment in bstatus/ link to a detailed edtb/ page


## [0.12] - 16.dec.2026
### FEATURES
* Implement Delivery / Download Book (`dpvb`) functionality
* Implement Book Delete (`bdel`) functionality
### FIXED BUGS
* View bookcs catalog as raw JSON format in dynammic mode (just in time)
### CHANGELOG
* [0.12b27] Delivery Book (`dplb`) functionality
    - [0.12.dev26] upd route dplb/
    - [0.12.dev25] 1st drat route dplb/ to send file from book build/ directory - use new method getBookBuiltSite()
    - [0.12.dev24] upd MyBooks to return link to .../build/<book_code>.site.tar file as method `getBookBuiltSite()`
* [0.12b23] Delete Book (`delb`) functionality (+ release in development branch)
    - [0.12.dev22] update system design doc for this new functionality
    - [0.12.dev21] upd route delb/ "finish" operation
    - [0.12.dev20] clean finished code
    - [0.12.dev19] upd MyBook `deleteBook() close "finish" book operation
    - [0.12.dev18] upd MyBook `deleteBook() close "start" book operation
    - [0.12.dev17] upd MyBook `deleteBook() introduce argument <operation: start / finish>`
    - [0.12.dev16] final `bk_delete.sh`
    - [0.12.dev15] upd `bk_delete.sh` check if book code provided as argument 1
    - [0.12.dev14] upd `bk_delete.sh` move in MyBooks root to avoid self deletion which could create errors
    - [0.12.dev13] 1st `bk_delete.sh`in book_template
    - [0.12.dev12] upd route delb/: introduce parameters for start and finish to run async 
    - [0.12.dev11] fix mispeliing errs
    - [0.12.dev10] mk drsft MyBook `deleteBook()` method to `deleteBook()`
    - [0.12.dev9] mk d4aft route `delb/` to delete a book
    - [0.12.dev8] upd bsatus/ layout to accomodate `Delete Book` button
* [0.12b7] Fix books catalog view as raw JSON format in dynammic mode (just in time)
    - [0.12.dev6] upd route jsonbcat/ to format response as JSON mime-type
    - [0.12.dev5] upd static site for "developers -> catalog as JSON" to call route created
    - [0.12.dev4] mk route `jsonbcat/` that returns Books catalog as JSON
    - [0.12.dev3] upd MyBooks new method to return Books Catalog as raw JSON or as file reference
    - [0.12.dev2] fix developer/ link to bokks catalog to a hard link instead od symbolic one as is now
    - [0.12.dev1] bcat just chg to ref developer JSON version instead of including here the file and developer version send the file as string instead including
    - [0.12.dev0] clean old test data, upd action plan


## [0.11] - 05.dec.2026
### FEATURES
* Implement New Book (`newb`) functionality
### F9X3D BUGS
* `example` book with wrong saved name and not build book
### CHANGELOG
* [0.11b36] New Book functionality
    - [0.11.dev35] upd newb/ route
        * [b] clean code
        * [a] mk in an action plan
    - [0.11.dev34] upd MyBooks.createPhysicalBook() fix to update catalog when book exists
    - [0.11.dev33] clean MyBooks code
    - [0.11.dev32] upd MyBooks.createPhysicalBook() update books catalog with new book
        * [c] upd the locations part of book catalog dict
        * [b] upd prepare prev structure to rdy to accomodate new book data
        * [a] copy in code the books_catalog structure / fields
    - [0.11.dev31] 6th MyBooks.createPhysicalBook() to save book with exit code of book pfy creation
    - [0.11.dev30] 5th MyBooks.createPhysicalBook() to save book
    - [0.11.dev29] 2nd draft MyBooks.createPhysicalBook() to save book
    - [0.11.dev28] 1st draft MyBooks.createPhysicalBook() to save book
    - [0.11.dev27] upd book_form.py and newb/ route toinclude a code for new book (directory where will reside)
        * [b] fixed error, need cleaning code
        * [a] ERR: does not enter in POST
    - [0.11.dev26] review & upd book_form.py fields for validatord 
    - [0.11.dev25] upd routes.py with skeleton for edit book info
    - [0.11.dev24] clean routes.py code
    - [0.11.dev23] finalize book form and close it
    - [0.11.dev22] fix newb book form for misspelling errs
    - [0.11.dev21] new_template.md fix presentation errors
    - [0.11.dev20] MyBooks and routes.py enhance logic comments
    - [0.11.dev19] 1st newb/ route coding
    - [0.11.dev18] logic of newb/ route
    - [0.11.dev17] protect `bnew` markdown files with raw-endraw escape seqfir first mkdocs compilation
    - [0.11.dev16] mk HTML form for new book (doc_src/newb/newb_template.md)
    - [0.11.dev15] book_form.py add a Submit / Save button
    - [0.11.dev14] fix `form_macro.jinja`
    - [0.11.dev13] `form_macro.jinja` Jinja macro for form fields in ...doc_src/developers/
    - [0.11.dev12] mi 3rd `book_form.py` by adding realneccesary book fields
    - [0.11.dev11] mk 2nd `book_form.py` by adding import for nrwfield types (TextAreaField, DateTimeField)
    - [0.11.dev10] mk 1st `book_form.py`
    - [0.11.dev9] fix bug with example book name wrong typed
    - [0.11.dev8] 1st booklabd module book_form.py containing book fields and rules to collect info
    - [0.11.dev7] install Flask WTF package
    - [0.11.dev6] new route for developers that returns catalog as JSON
* [0.11a5] prepare environment
    - [0.11.dev4] clean book_template/ and my_books/
    - [0.11.dev3] clean static site for obsolete data
    - [0.11.dev2] upd routes.bbld/finbld/ route to add to finish date hour min and sec>
    - [0.11.dev1] upd bk_build.sh to create directory /builds if not exits
    - [0.11.dev0] update action plan


## [0.10] - 08.nov.2026
### FEATURES
* Implement Book build (`bbld`) functionality
* Update `book_template` for book configuration template (mkdocs_template.yml)
* Disppay data from last build (console out, exit code, date of build)
* Implement core part of `booklab_cli` submodules __init()__ & parameter_types
### CHANGELOG
* [0.10b95] clean project and generate all deliverables for 0.10 version
    - [0.10.dev94] upd booklabd/routes.py mk route api/bbld/startbld/
    - [0.10.dev93] finalize upd bbld/bbld_template.md to show human data when there is no build
        * [a] upd My_Books class create method getBookSitePackagePath() to return physical full absolute path to book site archive
    - [0.10.dev92] upd bbld/bbld_template.md to show human data when there is no build
    - [0.10.dev91] upd `MyBooks.buildBook()` upd to run command in background
    - [0.10.dev90] mk `MyBooks.buildBook()`
    - [0.10.dev89] create a page to show last build and a butt to start a build in background
        * [a] 1st draft routes.py for page rendering
        * [b] a test draft of `...doc_src/bbld_template.md`
        * [c] review & clean routes.py regarding case when no buils exiats anymore
    - [0.10.dev88] upd boklabd route `.../bblab/finbld/` to update database ;JSON file)
    - [0.10.dev87] fix bstatus page for display format bugs
    - [0.10.dev86] upd bstatus for new build fields
    - [0.10.dev85] review & upd my_books/book_manager.py for finish a book build (method `finishAfterBuild()`)
        * [a] create skeleton for method `f0nishAfterBuild()
        * [b] update `books_catalog.JSON` add keys for last build: date, exit_code, location
        * [c] wr JSON db with data from [b]
        * [d] review & clean books_manager.py code
    - [0.10.dev84] backbone (partially functional) for routes.py for route `/api/bbld/` make parameter `<string: operation>` to indicate build operation desired as:
        * `""`, `"showbld"` indicate to show Buiod functionality main page
        * `"startbld"` to launch a build process in backgroud
        * `"finbld"` callback when buildin process finish
    - [0.10.dev83] prepared static site directory `bbld/` for book build. File `bbld_template.md` need to be upd for build functionality
    - [0.10.dev82] clean, upd to filename as book_code  & close bk_build.sh
    - [0.10.dev81] final updated bk_build at end call url `/booklab/api/finbld/?code=<bk-code>`,exit_code=<exit code>
    - [0.10.dev80] partial updated bk_build at end call url `/booklab/api/finbld/?code=<bk-code>`,exit_code=<exit code>
    - [0.10.dev79] upd `booklbd` created skeleton for route `/api/finbld/`
    - [0.10.dev78] updated bk_build.sh created variable <BOOK_CODE> with book code to be use ib url callings
    - [0.10.dev77] updated bk_build.sh after run mkdocs if exit_code is 1, create a tar archive from own docs site and write in builds/ using the same filename as previously stated abd extension `.site.tar`
    - [0.10.dev76] documented builds/ directory with a short REAMDE.txt file and updated action plan as TODOs in bk_build.sh and here
    - [0.10.dev75] updated `bk_build.sh` to write nkdocs exit code to a file with the same name as console out but with extention `.excode.txt`
    - [0.10.dev74] updated `bk_buikd.sh` to return the exit code of mkdocs run
    - [0.10.dev73] updated `bk_build.sh` console output file name to `<yymmdd>h<hhmm>.out.txt`
    - [0.10.dev72] updated `bk_build.sh` to redirect stdout & srderr to `./builds/<date_time_hh_mm.stdout.txt>` final solution
    - [0.10.dev71] updated `bk_build.sh` to redirect stdout to `./builds/<date-time>.stdout.txt` - 1st attempt
    - [0.10.dev70] create book `builds/` directory to keep book builds stdout output files
    - [0.10.69] removed `pex` package
* [0.10a68] `booklab` clean code & documentation.
  Improve site technical info for own development, extend, customize purposes.
    - [0.10.dev67] `static site` create nav entry for routes-map doc (developer/810.05a-booklab_app_routes.md)
    - [0.10.dev66]  make routes gen script pdm call for it
    - [0.10.dev65] `static site` made script that list all system routes 
    - [0.10.dev64] install `pex` & activate `zipapp` Python standard PEX packaging  utilities as dev-environment and create a draft `src/booklab.pyz` as first proof of concept
    - [0.10.dev63] `booklab_cli.parameter_types` finalize and "fix" skeleton
    - [0.10.dev62] `booklab_cli.parameter_types` enhaced skeleton with "Annotate" params in Typer style
    - [0.10.dev61] `booklab_cli.parameter_types` document skeleton
    - [0.10.dev60] `booklab_cli.parameter_types` defined skeleton
    - [0.10.dev59] `booklab_cli` define core part of submodule __init()__
    - [0.10.dev58] `booklabd.routes` protect all routes request args with arg type and for invalid inputs in URI
    - [0.10.dev57] `conf.gunicorn_config` document variables and add a dictionary with all of then (to be used in code to load them)
    - [0.10.dev56] `pyproject.tonl` define package entry point and project.scripts section
    - [0.10.dev55] `pyproject.toml` and other project management / admin
    - [0.10.dev54] `my_books.books_manager` module
* [0.10a53] `Results` add a `console_out` field + getter that construct it from "exit_text"
    - [0.10.dev52] capture console print to console_out
    - [0.10.dev51] rename "exit_html" to "console_out"
    - [0.10'dev50] prepare "exit_html" to create a markdown result ad code-block (ie, using ``` tag)
    - [0.10.dev49] make skeleton for propeety "exit_html" just as getter
    - [0.10.dev48] import rich library in class Results to make it "independent" of `my_books.books_manager` module
* [0.10a47] `MyBooks` clean & upd code +
    make a "results from process" dataclass to be used by all methods that need to return at least POSIX pattern like (exit code, stdout, stderr)
    - [0.10.dev46] upd "renderBookConfig()" method to use Results instance variable (`self.results`)
    - [0.10.dev45] use "Results()" in "MyBook" as instance & class variable `results` with None default values
    - [0.10.dev44] create `Results` dataclass as type in module "books_manager"
    - [0.10.dev43] `MyBooks` upd all docstr to apecifi latteral effects of some methods (for ex updating files)
    - [0.10.dev42] `MyBooks.renderBookConfig()` clean and upd docatring and make text output result more clear ref error message details
    - [0.10.dev41] review & update method signature and docstring
    - [0.10.dev40] `booklab` package upd docstring after 0.10a39
* [0.10a39] `MyBooks.renderBookConfig()` and generate mkdoks.yml (step 2)
    - [0.10.dev38] write out mkdocs.yml file
    - [0.10.dev37] upd warning line of nav section with server current datetime
    - [0.10.dev36] MyBooks.__init()__ test if navigation file exists
    - [0.10.dev35] bugfix MyBooks.__init()__ @ self.db_book_nav and tst with False in renderBookConfig()
    - [0.10.dev34] chk and clean code in scope
    - [0.10.dev33] protect for config template file miising
    - [0.10.dev32] protect written code against rendering errors that will not print from web app bu will block app with a vague msg
    - [0.10.dev31] render_template using dedicated env (set out file as self.getBookPath() os.join "mkdoks.yml" and transform -> Path())
    - [0.10.dev30] set tmplate as "book_code/mkdocs_template.yml"
    - [0.10.dev29] make a copy of "book_template/mkdocs.yml"
* [0.10a28] `MyBooks.renderBookConfig()` clean and improve step 1:
    - [0.10.dev27] local book_data["nav"] insert a warning comment like in wrBookNav()
    - [0.10.dev26] chg "wrBookNav()" with "getBookNav(format="yaml")" and copy it to book_data["nav"]
    - [0.10.dev25] `MyBooks` add new attribute for  Jinja environment with rendering path in my books root
    - [0.10.dev24] add packaga `jinja2` dependency
    - [0.10.dev23] step-1 use "getBookData()" to bring all oth req data for render "mkdocs_template.yml"
    - [0.10.dev22] review `mkdocs_template.yml` upd Jinja code for nav section with a complete YAML str as returned by getBookNav("yaml") method
    - [0.10.dev21] drop steps execution mechanism (exec all or nothing) and drop step start parameter
    - [0.10.dev20] eliminate step 3 (will be subject of other method) 
* [0.10a19] `MyBookss` object clean
    - [0.10.dev18] rename `MyBooks` to `MyBooks`
    - [0.10.dev17] `MyBooks` rename MY_BOOKS_PATH attribute to MY_BOOKS_ROOT and comment all class variables
    - [0.10.dev16] `MyBooks` clean MY_BOOKS_PATH attribute and make it equal to MY_BOOKS_ROOT created on booklabd init
    - [0.10.dev15] `MyBooks` drop "book_path" attribute because exists mwthod `getBookPath()` that do that
* [0.10a14] upd README.md with pj GitHub
* [0.10a13] `MyBooks.wrBookNav()` tst before finish if YAML file can be open for read and return accordingly
* [0.10a12] `MyBooks` refactored to drop "Flask app" attribute. Updated routes.py all MyBook calls.
* [0.10a11] `MyBooks.renderBookConfig()` step 1 finished


## [0.9] - 28.oct.2025
### FEATURES
* Update `book_template`
### FIXED BUGS
* @ [0.9a35.post0]
### CHANGELOG
* [0.9.dev38] `routes.py` fix bugs in /api/prvb/ ref MyBook.getBookURL() merhod name
* [0.9a35.post0] bugfixes
    - [0.9.dev37] `MyBook.getBook()` fix bug when book nav JSON file is missing (use case: book does not physicallt exists)
    - [0.9.dev36] review & upd `MyBooks.renderBookConfig()` logic
* [0.9a35] enhance, clean & improve `MyBooks` & `booklabd` components
    - [0.9.dev34] review & upd mkdocs_template.yml
    - [0.9.dev33] `MyBook.getNavData()` upd to assure returning of unicode string
    - [0.9.dev32] `booklabd.routes.publisher.py` 3rd party module to use view functions normal args and extract them from reqiest query params if exists (similar to route parameters)
    - [0.9.dev31] `MyBook.renderBookConfig()` skeleton
    - [0.9.dev30] upd all package scripts to activate venv using/with  PDM (ie run result of "pdm venv activate")
    - [0.9.dev29] review & upd: book_navigation.json, book_navigation.yml
    - [0.9.dev28] static site upd mkdocs.yml with super fences for code blocks syntax highlighting
      & apply to my_books/book_template/mkdocs_template.yml
    - [0.9.dev27] static site bstatus add TOC & change the 2 advanced view titles from bold to headind 3 to be cvisible on TOC
    - [0.9.dev26] static site bstatus add book_navigation as json & yaml views in page, 
    - [0.9.dev25] `MyBook.getBookURL()` refactor to `getBookPreviewURL()` 
    - [0.9.dev24] bcat show catalog as JSON view in bottom of page for "advanced users"
* [0.9a23] static site refactor navigation
    - [0.9.dev22] new `/developer` page and and move from /help all specific files
    - [0.9.dev21] static site: refactor "Help" entry move all tech info to a new top entry "Pentru Dezvoptatori"
* [0.9a20] `my_books/book_template` book navigation YAML and bstatus info
    - [0.9.dev19] `bstatus`update  with book_navigation.json location. Upd MyBook.getBook() set nav_file_location key
    - [0.9.dev18] new method `MyBBook.wrBookNav()` to write "book_navigation.yml" in same dir where is "book_navigation.json"
    - [0.9.dev17] fix errs in mkdocs_template.yml ref Jinja include statement
    - [0.9.dev16] `my_books/book_template` update mkdocs_template.yml ref nav section rendering from external dedicated file
* [0.9a15] `MyBook` navigation structure
    - [0.9.dev14] `MyBook.getBookNav(format)` upd to get data as YAML
    - [0.9.dev13] `MyBook.getBookNav(format)` upd to get data as JSON
    - [0.9.dev12] `MyBook.getBookNav(format)` add conditions to return according to `format` parameter
    - [0.9.dev11] clean code and start use rich lib for debug prints
    - [0.9.dev10] `MyBook.getBookNav(format)` upd to get  data as dict
    - [0.9.dev9] `MyBook` add skeleton for method `getBookNav(format)` to get navigation data as json & yaml format to use AS-IS for Jinja corresponding param in "mkdocs_template.yml"
    - [0.9.dev8] add python-dotenv support and .flaskenv file
    - [0.9.dev7] review & update "book_navigation.json" to be pysodb c0mpliant
    - [0.9.dev6] clean code of [0.9.dev3]
    - [0.9.dev5]`MyBook` add property to keep pysondb reference to "book_navigation.json"
* [0.9a4] `booklabd` mk route `/api/version/` that return Booklab-app version as pute plain text, no HTML as found 9n booklab.__version__ variable
* [0.9a2] static site updated about_template.html for links to application refrences and with a new section for displayng http endpoints
* [0.9a1] `booklab_cli` create a skeleton of modules
* [0.9.dev0] update README.md file to differentiate for changelog link entries. Make an entry for stable version and one for dev version, both getting file from GitHib


## [0.8] - 15.oct.2025
Update `my_book` config, `book_template` functionalities:
* [0.8a34] clean project structure and test package
* [0.8a33] enhance 0.8a932 err page with console output of execution (stdout + stderr).
    - Jinja variable `console_out`
    - plus symlinked pyproject.toml in/to booklab package root
* [0.8a32] create in static site an entry dedicated to display a errors page with a list of errors. SPECS:
    - entry: `/errors/errors_template.md`
    - Jinja variable: `errors: list`
* [0.8.dev31] create a minimal struct of `book_template` containig:
    - ck "not-edit" files for warning-comment inside
    - book guide entry in book_navigation.json
    - doc_src/assets/pictures/wip.jpg picture
    - review & upd all materials for typing errors
* [0.8.dev30] review & update `mkdocs_template.yml`, create 2 variables with data:
     - `book_data` to keep data from books_catalog.json
     - `book_nav` to keep data from boik_navigation.json
* [0.8.dev29] mv `booklab/booklib/my_books.py` to `booklab/books_manager.py`
* [0.8.dev28] admin prj improve scrips/ module
* [0.8.dev27] created in book directory (`bk-pages-pool/`) a "place" where to upload files (book pages) and latter use to move in book (doc_src/)
* [0.8.dev26] clean bstatus_template keeping only books-relevant info
* [0.8b25] update bstatus_template and books_catalog.json
    - [0.8a25] test & prep to publish
    - [0.8.dev25] update doc_src/bstatus_template.md & MyBook.getBook() to show new field
    - [0.8.dev24] insert key "preview_url" to  data/book_catalog.json (like "store_location" key)
* [0.8b23] test & fix [0.8a23]
* [0.8a23] update my_books/books_catalog.json for "store_location" key and upd MyBook.getBook() method to fill in this key "on the fly" (not update of source json data)
* [0.8.dev22] update my_books/books_catalog.json making full flat structure: drop "status" key and move its keys one level up + "location" key that will be obtained through MyBook class
* [0.8.dev21] updateded project README.md with installation steps
* [0.8.dev20] fix db_init.py to return None for db_ystem (was dropped) to remain for future use and. Move this file to booklab root
* [0.8a19] MyBook.getBookPath() to chk if directory exists and if not return None
* [0.8.dev18] reorg project: drop dir data/ and mv books_catalog.json to my_books/. Update booklab.__init__.py for DATA_ROOT directory and db_init
* [0.8b17] MyBook: method `getBookPreviewURL()` to return MY_BOOK_URL and update routes.py function api_prvb()
* [0.8b16] create MyBook class methods that return paths and urls:
    - build doc + package + publish them
    - [0.8a16] use MyBoook property MY_BOOK_URL in routes.py on route /api/prvb/ (ie, book preview) to redirect to book site
    - [0.8.dev16] MY_BOOK_URL for root url to current book `EXTERNAL-<SERVER_NAME>/external-prefix_path/my-books/<book-code>/docs/`
* [0.8.dev15] clean project and improve adresability:
    - use `w3lib.url` to normalize urls at their construction in booklabd/routes.py
    - rollback commut [0.8.dev14] but replace /preview/ eith /my-books/
    - MY_BOOK_PATH as root (path) of a book directory
* [0.8.dev14] upd nginx config, let just /api/ location (but, in fact,is not needed)
* [0.8.dev13] booklab: MY_BOOKS_ROOT pointing to location where end user books location: .../src/booklab/my_books/
* [0.8b12] my_books:
    - fixed bstatus page with small formatting / display inconsistency between same info groups
    - upd `/api/bstatus/` & `/api/prvb/` to use MyBook.getBook method instrad of function getBook
    - move actual function `getBook` as method of class myBook
    - add class var `db` to have web app initialized database objec6
    - boklib: create my_books.MyBook class that manage my books. At init get a book code, Flak application that will use object and set them as instance variables
* [0.8a11] all scripts moved from booklab/ in booklab/scrpts/ directory
* [0.8.dev10] server-run.sh: upd PID save dir from /tmp to ~ and make file hidden
* [0.8.dev9] server-run.sh. upd loading config file to load it as Python module
* [0.8.dev8] server-run.sh: upd config file name and location + get at its load the PACKAGE_ROOT
* [0.8a7] booklab data & template: move "navigation" item entierly into a new JSON in book_template --> `book_navigation.json`
* [0.8a6] booklab static-site bcat_template.html
    - drop column ref actions
    - column book_code value, make as link to existing bcat_status
* [0.8.dev5] fixed 0.8.dev4 ref server-run.sh bug at restart option, PID file location
* [0.8.dev4] updated booklab/server-run.sh to run and load config file regardless of crt dir where is launchrd
* [0.8a2] make a script that generate API doc (ref PDM scripts) the append str "[TOC]" at the beginning (script "booklab/gen-api-doc.sh")
* [0.8a1] static site: review "About menu", clean it and make a page "About Booklab" with version, licence, author(s)
* [0.8a0] create script `src/booklab/master_site_build.sh/` to mkdocs-build the Booklab static site and hard-link resulted docs/ ditectory to project root (to be published  by GitHub on its servers)
* [0.8.dev3] enhance booklab/data/books_catalog.json book navigation structure with a right dict usable in nav section generation of mkdocs.yml
* [0.8.dev2] update booklab/data/books_catalog.json with a section dedicated to book navigation structure (orgm functionality) targeted to go in book configuration file (mkd9ks.yml)
* [0.8.dev1] create and update booklab/my_books/book_template/mkdocs_template.yml with Jinja fields to reflect current book config by rendering it at book build
* [0.8.dev0] review & plan-for all command scrips from book template (btmpl)


## [0.7] - 27.sep.2025
Implement  `prvb` and update `book_template` (aka `btmpl`) functionalities:
* [0.7rc0] test, build doc, build package, publish
* [0.7a2] 250927 routes.py:
    * code for preview route (`/api/prvb/`) for a book resulted static-site as route /preview/<my_book_code>/docs/
    * make a new `prefix_URL_path` dedicated to `my_books` as **`<SERVER PREFIX URL>/preview/`**
* [0.7a1] routes.py: make route `/api/bbld/` as TODO-skeleton for book build (cmd mkdocs build)
* [0.7a0] bstatus_template: change Edit action, disable it for closed books && mk cmd link for build book
* [0.7.dev6] created in my_books/book_template shell `bk_build.sh` that build mkdocs site. Shell self-auto change directory to the book directory for which it exists assuring a correct building with mkdoks build cmd
* [0.7.dev5] copy Booklab mkdocs.yml to make a test of my 1st book generation and manual preview of it
* [0.7.dev4] my_books/: continue skeleton with directories `doc_src/`& `docs/` with minimum files to be kept on git and to be useful
* [0.7.dev3] configure nginx for /preview route/ pointing to .../booklab/my_books/  
* [0.7.dev2] define and set directory layout for book TMPLT (ie, book `code` from books_catalog.json`) directory under package book_template. This will become the "structure" created for any new book
* [0.7.dev1] refactor sub-package `book_template` to sub-package `my_books` containig it
* [0.7.dev0] create a new sub-package boooklab.book_template to be used for a new book creation as base template "decorated" with Jinja params
* [0.7b0] 250924 clean project and permanetly keep a copy of `.../src/booklab/docs/` in project root


## [0.6] - 24.sep.2025
Refactor WSGI app (booklabd), move static site (docs/) from booklab project root to package root
* [0.6b1] 250924 drop /<PROJECT ROOT>/docs/ dir & update booklab code to change all hard-coded (in clear) file-path refs to `data/` with `api_app.static_path` variable
* [0.6b0] 250924
    * update booklab code to use PACKAGE_ROOT instead of PROJECT_ROOT when define paths to static/docs
    * update booklab.__init__.py STATIC_SITE_ROOT with new location under paxkage root
* [0.6a0] 250923
    * move static site inside booklab package. Keep name as `docs/`
    * make a sym-link in project root directory to preseve publishing through GitHub
    * move doc-src and mkdocs.yaml to make right compilation in new directory where moved


## [0.5] - 22.sep.2025
Implement `bstatus` functionality:
* [0.5rc1] make menu link in "technical area" to data/book_catalog.json (see 0.5a0)
* [0.5rc0] 250922
    *  update all redirects using EXT_PATH
    * created gh-workflow to publish booklab package on PyPi
    * bstatus_template.md increase "clarity" of cmd  buttons
* [0.5b3] 250921
    * update bstatus_template to a presentable firm of information
    * import external URLs at booklab.__init__.py level
    * construct a FULL_EXT_URL from parts
    * create booklab-config-file  `.../booklab/conf/booklab_ext_url.py` for external access URL parts
* [0.5b2] 250919 render bstatus_tenplate.md as a first proof of concept and test
* [0.5b1] create lib function `getBook(bk_code)`
* [0.5b0] `booklab` refactor: move db_init.py from module `booklabd` to module `booklib`
* [0.5a2] 250917 create `booklab.booklib` module for Booklab app general purpose functions
* [0.5a1] 250917
    * bcat/bcat_template.md -copy-to-> bstatus_bstat_template.md
    * update page header and explana in text
* [0.5a0] 250917
    * clean all technical documentation and modules docstring
    * update 810-DSGN with `bstatus` component and change text CGI with WSGI
* [0.5.dev2] 250916 update `books_catalog.json` with data requured by `bstatus` functionality
* [0.5.dev1] 250916 clean prj docstrings and dirs & files
* [0.5.dev0] 250916 init 0.5 version


## [0.4] - 16.sep.2025
First booklabd as Flask web app to serve `/api/.../` routes:
* [0.4rc4] 250916 static site: upd with a note/chapter ref "Demo public site" where explain that public site contains data from more users and respect them managing only your data
* [0.4rc3] 250915 FIRST OPS DRAFT: booklabd make all opers `/api/xxx/` routes showing `code` query param and `wip.md` page and comment to get querry parameters
* [0.4rc2] 250913
    * booklabd index route, keep that w.<any_path> and for param as "" (blank) go to docs/index otherwise display act msg except url_for to see what user tried to access
    * booklabd-run.sh improved operating interface / commands follow POSIX specs
* [0.4rc1] 250912
    * static site: `bcat_template.md` upd all ops refs with full booklabd addressing to correspunding dir index.html preserving query parameters
    * all ops dirs uncomment `index.html` meta tag and upd right /api/... address
    * static stite: copy custom CSS from bcat/ to all book ops dir-pages
* [0.4rc0] 250911-a on static site:
    * all book opers except bcat & newb make index auto redirect to bcat (duplicate index.html from .../bcat/)
    * upd root page ref to ops keep only /bcat/ and /new/
* [0.4b14] 250910-b static site: create all book-operations directories with a fake index.html copy from /bcat/index.html and a "_todo...txt" file to mark that need updated
* 250910-a cleaned project
* [0.4b13] 250910-a static site: left nav keep as operations only "Catalog carti" and "Creare carte"
* [0.4b12] 250909-c bugfix ref [0.4b10] need to update docs/bcat/bcat.js that control in table dropdown. Drop it and replace with a simple links list
- 250909-b cleaned project
* [0.4b11] 250909-a fixed mkdocs to run and dropped PDF creation for pages
* [0.4b10] upd site /bcat/bcat_template.md dropdown in table mk unique its ID with book_code because is the same button regardless of table row
    - closed as NOT acceptable. Need future review and mkdocs upd config to be able to run w/o errors
* [0.4b9] make gunicorn to save PID & make command `k` to kill it ++ cmd `s` to show gunicorn processes pid
* [0.4b8] 250908 booklab.__init__.py create api_app.config[...] for all directory constants
* [0.4b7] 250908 booklabd.routes.py create `/` route to be able to access booklab app also with simple / not obly by /docs/
* [0.4b6] 250908 booklabd created route "/" for static site root to avoid "/docs/" =ath but dosn't work because is set by host proxy ...
* [0.4b5] 250907 configure Flask proxy middleware to eliminate need of `/booklab/` specify in module URL redirections:
    - closed as NOT acceptable. let code as comment in `booklabd.app_init.py`. need to determine where specify # of proxies
* [0.4b4] 250905-a upd booklabd app to right access static site when addressed from booklabd (ex when access menu from /api/bcat page)
* [0.4b3] 250904-b booklabd create index route "/" to server static site as being. TEST.OK except CSS theme rendering
* 250904-a upd nginx conf with prixy params to be used for a clean proxy (not "hiding" source info)
* 250902-b upd bcat/index.html to redirect to booklabd route
* 250902-a clean project files
* 250901-c booklabd.templates render bcat
* 250901-b update version string and set Flask root directory as project dir (to be able to address docs/ dir as template dir)


## |0.4b2] - 01.sep.2025
Create database (aka `db*`) objects for JSON files and a test `/api/bcat` route:
* 250901-a a test route for /api/bcat/ to write sone data in books catalog
* 250831-c init the `db` objects to JSON databases:
    * `init_db.py` module and ref it in `__init__.py`
    * `db_books` for booklab.DATA_ROOT --> books_catalog.json
    * `db_system` for booklab.DATA_ROOT --> app_info.json
* 250831-b `booklab.booklabd.__init__` imported working directories (created in prev change)
* 250831-a `booklab.__init__` create constants: PACKAGE _ROOT, DATA_ROOT, CONF_ROOT
* 250830-b make gunicorn config python module in `booklab.conf` module (as new one)
* 250830-a config for for gunicorn in serving `booklabd` server web app. file is symlinked to project root to be correct executed with pdm run as tool script


## [0.4b1] - 29.aug.2025
Update Flask structure to be able to have exposed basic objects (app, db, ...l and to be served by gunicorn as daemin:
* 250829-d cleaned and update `booklabd` code. Prep route `/api/bcat/` with a sample test return
* 250829-c updated `booklab/booklabd-run.sh` to listen on `port 8000` and to reload when app files changes
* 250829-b made `bklab_srv` PDM script to start booklabd server. TEST.OK
* 250829-a updated `booklab/booklabd-run.sh` to allow exec as daemon if arg#1 id "d"
* 250828-a created `booklab/booklabd-run.sh` to start booklad web server on _port 5003_
* 250827-a installed `gunicorn` as pj depedency. TEST run from pj root with obj `booklab.booklabd:api_app` TEST.PASS
* 250826-d booklabd.api_app set `static_folder` to same as tenplates (booklab static site ref <PJ-ROOT>/docs/)
* 250826-c booklabd.api_app set `templates` dir to point to `<PJ-ROOT>/docs/`
* 250826-b started booklab/booklabd-run.py intended to run web application. TESTED.OK address of `api_app` object
* 250826-a booklabd/routes.py created a route for /api/bcat/. Run OK. Need test efective route exec in browser


## [0.4a1] - 25.aug.2025
Create basic Flask structure:
* 250825 tested pyproject.toml PDM run script `build_doc` created to generate booklab technical documentation
* 250825 booklabd created `api_app` web app object in __init.py__. Impoeted `routes.py` where tested web app object addressibg = OK. tbd: d3fine routes
* 250825 improved pyprojects.toml with automation tools. NEED TEST, let commented
* 240825 created booklabd.app_init.py
* 250824 upd version and import req packages for Flask and old CGI structure (to access JSON files as a database)


## [0.3a1] - 24.aug.2025
Create raw structure of booklab package:
* 250824 created basic Flask dirs in `.../booklabd/`
* 250823 created  `.../booklabd/templates` directory for Flask/Quart rendering with files as symlinks to static site from `docs/` (genetated by mkdocs)
* 250823 release 0.3.dev2 into development branch and update version to 0.3a1


## [0.3.dev2] - 23.aug.2025
Restructure and clean project for PDM package management:
* 250823 updated `pyproject.toml` to get version from booklab package __init.py__.__version__
* 250823 clraned root project dorectory of not usable now files
* 250823 copied from old CFI model the route-directory `.../bcat/` for Jinja templates
* 250822 updated pyproject.toml with PDM backend
* 250822 copied from old CGI model various useful files (requirements.txt, py templates, ...) to /src/.../old-misc-files/
* 250822 moved old `cgi-bin/` directoey to reuse code
* 250822 wip cleaning old pj structure and move to new one all intended to keep or reuse
* 250821 copied KSON databases from old cgi-bin to new booklab dirs
* 250821 update project structure to python std. created basic init, main, version python files with empty content to be updated
* 250820 switched project on PDM management


## [0.3.1] - 03.oct.2023
BCAT group commands:
* 231023piu_b updated `RELNOTE.md` and published site
* 231023piu_a group commands in a dropdown
* 231022piu_a update `bcat.md`
    * [x] clean the `table HTML` section, drop `markdown` attribute and use normal link HTML tags
    * [x] add new command "Verificare" (status check / code-name `bstatus`)
* 231021piu_a small fixes in 'bcat.md`


## [0.2] - sep.2023
First version of BCAT (book catalog) and TMPL (book template)


## [0.1] - aug.2023
First System Design





