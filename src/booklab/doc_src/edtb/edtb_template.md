# Editare carte
{% raw %}

Aici puteti edita cartea **{{ book_data.short_desc }}** (cod `{{ book_data.code }}`):

- sa editati informatiile generale ale cartii
- sa definiti (structurati) cuprinsul cartii si meniul de navigare
- sa incarcati continut / materiale ale cartii


## tbd... butoane care mai trebuie

- Configurare (mkdocs.yml) carte
- Incarcare continut materiale (in dir `pool/`)
- Transfer continut materiale din `pool/` catre sectiunea dorita
- Editare continut materiale


## Structura carte

<table>
    <thead>
        <tr>
            <th>Cod</th>
            <th>Tip</th>
        </tr>
    </thead>
    <tbody>
        {% for item in orgb_data %}
        <tr>
            <td>
<!- 
TODO for link must make corespondong route
attn 2nd param is PATH so protect it
-->
                <a href="/booklab/api/orgb/edisect/?code={{ book_data.code }},section={{ item }}">{{ item }}</a>
            </td>
            <td>?...tbd link route</td>
        </tr>
        {% endfor %}
    </tbody>
</table>


## Actiuni

[Informatii generale](/booklab/api/edtb/edibi/?code={{ book_data.code }}){ .md-button .md-button--primary }

[Sectiune noua](/booklab/api/edtb/orgb/?code={{ book_data.code }}){ .md-button .md-button--primary }
[...Editare sectiuni](/booklab/api/edtb/orgb/xxx/?code={{ book_data.code }}){ .md-button .md-button--primary }
<!-- #TODO corectezi ruta la butt de sus -->

[...Incarcare materiale sectiune](/booklab/api/edtb/orgb/xxx/?code={{ book_data.code }}){ .md-button .md-button--primary }
<!-- #TODO corectezi ruta la butt de sus -->




{% endraw %}

