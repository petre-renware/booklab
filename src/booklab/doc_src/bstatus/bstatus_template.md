[TOC]

# Detalii despre carte

{% raw %}

Aici puteti consulta detaliile cartii **{{ book_data.short_desc }}** (cod `{{ book_data.code }}`).


## Date generale

* Cod: **`{{ book_data.code }}`**
* Titlu: `{{ book_data.short_desc }}`
* Descriere: `{{ book_data.description }}`
* Note: `{{ book_data.notes }}`
* Copyright: `{{ book_data.copyright }}`
* Autor: `{{ book_data.site_author }}`


## Date de stare

* **Carte inchisa editarii: `{{book_data.closed}}`**
* Creata de: `{{ book_data.created_by }}`
* Creata la data: `{{ book_data.created_date }}`
* Ultima actualizare: `{{book_data.last_update_date}}`
* Date despre ultima generare a carti (build):
    * Ultima generare carte: `{{book_data.last_build_date}}`
    * Codul de terminare a procesului: `{{book_data.last_build_exit_code}}`
    * Locatia fisierelor rezultate: `{{book_data.last_build_location}}`

## Date locatii

* **Locatia stocare: `{{book_data.store_location}}`**
* Locatia previzualizare: `{{book_data.preview_url}}`
  [(_Previzualizare_)](/booklab/api/prvb/?code={{ book_data.code }})
* Locatia publicare: `{{book_data.published_location}}`
* Sectiunea de navigare in carte: `{{book_data.nav_file_location}}`

## Date volumetrice

* Numar pagini fizice (fisiere): ...urmeaza... 
* Numar pagini logice (intrari in meniu): ...urmeaza...
* Numar fisiere poze: ...urmeaza...


## Actiuni

[Creare carte noua](/booklab/api/newb/){ .md-button .md-button--primary }
[Previzualizare](/booklab/api/prvb/?code={{ book_data.code }}){ .md-button .md-button--primary }

[Paginna Editare carte](/booklab/api/edtb/?code={{ book_data.code }}){ .md-button .md-button--primary }

[...to.mv.edtb... .Sectiuni carte](/booklab/api/orgm/?code={{ book_data.code }}){ .md-button .md-button--primary }

[Pagina Generare si Descarcare site carte](/booklab/api/bbld/showbld/?code={{ book_data.code }}){ .md-button .md-button--primary }

[Descarcare site carte](/booklab/api/dplb/?code={{ book_data.code }}){ .md-button .md-button--primary }

[Stergere carte](/booklab/api/delb/?code={{ book_data.code }}){ .md-button .md-button--danger }

## [Help](../help/880.30-BSTATUS_usage.md)


## Vedere avansata sectiunea nevigare

### Format JSON


```
{{ nav.fjson }}

```

### Format YAML

***NOTA:*** Acest fisier este generat automat in timpul executiei sistemului din 
fisierul JSON (de mai sus) care este considerat "primar / master".

```
{{ nav.fyaml }}
```




{% endraw %}




