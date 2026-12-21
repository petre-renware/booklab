{% raw %}
# Editare informatii carte 

Pentru cartea cu codul **{{ form.code.data }}** introduceti mai jos noile informatii despre carte.

{% from "/developer/form_macro.jinja" import render_field %}

<!-- NOTE: form returns to newb/ as it is able to overwrite book infoif it exists -->
<form action="/booklab/api/newb/" method="POST">
  {{ form.csrf_token }}
  {{ form.hidden_tag() }}
  <dl>
    {{ render_field(form.code, type="hidden") }}`{{ form.code.data }}`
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

