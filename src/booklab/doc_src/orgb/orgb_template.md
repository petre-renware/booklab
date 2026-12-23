{% raw %}
# Structura (cuprins) carte 

Pentru cartea cu codul **{{ form.code.data }}** introduceti structura (cuprinsul) acesteia (consultati si sectiunea de indicatii de la sfirsitul acestei pagini).

{% from "/developer/form_macro.jinja" import render_field %}

<!-- NOTE: form returns to newb/ as it is able to overwrite book infoif it exists -->
<form action="/booklab/api/newb/" method="POST">
  {{ form.csrf_token }}
  {{ form.hidden_tag() }}
  <dl>
    {{ render_field(form.code, readonly="") }}
    {{ render_field(form.short_desc) }}
    {{ render_field(form.description) }}
    {{ render_field(form.copyright) }}
    {{ render_field(form.site_author) }}
    {{ render_field(form.notes) }}
    {{ render_field(form.closed) }}
  </dl>
  <p><input type=submit value=Save>
</form>



{% endraw %}


## Indicatii si ajutor

Aici gasiti o serie de indicatii utile in intelegerea structurii cartii prin prisma aplicatiei:

- radacina cartii este directorul acesteia ce este identic cu cimpul `cod` din informatiile despre carte
- orice capitol / sectiune a cartii va fi plasata intr-un director propriu plasat sub radacina cartii
- numele scurt (codul) capitolului va fi si numele directorului aferent asa ca limitati lunginea acestuia la un numar rezonabil de caractere (de ex maxim 10) astfel incit sa puteti gestiona usor cartea si manual in timp ce pastrati un nivel acceptabil de recunoastere ukterioara (readibility)
- evitti spatiile si caracterele soeciale in nuneke scurt (codul) capitolului si folositi caracterele normale ale alfabetului
- pentru spatiu in numele (codul) sectiunii atunci folositi caracterul `_` (underscore)
- ca recomandare generala a unei carti pastrati un singur nivel pentru sectiuni (capitole) adica evitati "capitole in capitole"
  pentru ca acestea vor constitui si meniul de navigare in partea din stinga (pe ecran) a acestei iar o structura stufoasa ierarhic
  va crea confuzie cititorului




