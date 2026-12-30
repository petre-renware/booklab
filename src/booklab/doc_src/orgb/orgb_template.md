{% raw %}
# Adaugare sectiune carte 

Pentru cartea cu codul **{{ book_data.code }}** introduceti o sectiube noua 
(pentru infornatii utile consultati si sectiunea de indicatii de la sfirsitul acestei pagini)

{% from "/developer/form_macro.jinja" import render_field %}

<form action="/booklab/api/orgb/savechapter/?code={{ book_data.code }}" method="POST">
  {{ form.csrf_token }}
  {{ form.hidden_tag() }}
  <dl>
    {{ render_field(form.code) }}
    <small>(Codul va fi folosit ca referinta in bara de navigare)</small>
    {{ render_field(form.nav_name) }}
    {{ render_field(form.summary) }}
    {{ form.save_stay }} {{ form.save_exit }}
  </dl>
</form>


---
## Structura existenta carte

<small>NOTA: Aceasta lista prezinta infornatia reletiv la directorul **doc_src/** aferent cartii.</small>

```
{{ bk_list }}
```


{% endraw %}


---
## Indicatii si ajutor

Aici gasiti o serie de indicatii utile in intelegerea structurii cartii prin prisma aplicatiei:

- radacina cartii este directorul acesteia ce este identic cu cimpul `cod` din informatiile despre carte
- orice capitol / sectiune a cartii va fi plasata intr-un director propriu plasat sub radacina cartii
- numele scurt (codul) capitolului va fi si numele directorului aferent asa ca limitati lunginea acestuia la un numar rezonabil de caractere (de ex maxim 20) astfel incit sa puteti gestiona usor cartea si manual in timp ce pastrati un nivel acceptabil de recunoastere ukterioara (readibility)
- evitti spatiile si caracterele soeciale in nuneke scurt (codul) capitolului si folositi caracterele normale ale alfabetului
- pentru spatiu in numele (codul) sectiunii atunci folositi caracterul `_` (underscore)
- ca recomandare generala a unei carti pastrati un singur nivel pentru sectiuni (capitole) adica evitati "capitole in capitole"
  pentru ca acestea vor constitui si meniul de navigare in partea din stinga (pe ecran) a acestei iar o structura stufoasa ierarhic
  va crea confuzie cititorului




