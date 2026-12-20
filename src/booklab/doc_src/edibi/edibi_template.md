
# Editare informatii carte

Pentru cartea cu codul **{{ book_data.code }}** introduceti mai jos noileinformatii despre carte.

{% raw %}

{% from "/developer/form_macro.jinja" import render_field %}

<form action="/booklab/api/newb/" method="POST">
  {{ form.csrf_token }}
  {{ form.hidden_tag() }}
  <dl>
    {{ render_field(form.code) }}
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

