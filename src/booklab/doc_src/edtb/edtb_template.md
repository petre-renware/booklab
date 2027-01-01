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


## Actiuni

[Informatii generale](/booklab/api/edtb/edibi/?code={{ book_data.code }}){ .md-button .md-button--primary }

[Sectiune noua](/booklab/api/edtb/orgb/?code={{ book_data.code }}){ .md-button .md-button--primary }


## Editare sectiuni carte

<table>
  <thead>
    <tr>
      <th>Cod</th>
      <th>Actiuni</th>
    </tr>
  </thead>
  <tbody>
    {% for item in orgb_data %}
      <tr>
        <td>
          {{ book_data.code }}
        </td>
        <td>
<!-- TODO wip... action links -->
          <a href="/booklab/api/orgb/edisect/?code={{ book_data.code }}&section={{ item|e }}">...Editare</a>
          <a href="/booklab/api/orgb/uplditem/?code={{ book_data.code }}&section={{ item|e }}">...Incarcare materiale</a>
          <a href="/booklab/api/orgb/delsect/?code={{ book_data.code }}&section={{ item|e }}">...Stergere</a>
        </td>
      </tr>
    {% endfor %}
  </tbody>
</table>





{% endraw %}

