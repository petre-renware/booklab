# Editare carte
{% raw %}

Aici puteti edita cartea **{{ book_data.short_desc }}** (cod `{{ book_data.code }}`):

- sa editati informatiile generale ale cartii
- sa definiti (structurati) cuprinsul cartii si meniul de navigare
- sa incarcati continut / materiale ake cartii

Butoane care trebuie: (...drop.this.at.final.release...)

- Navigare carte (cred ca la fel ca mai sus...)
- Incarcare continut materiale (in dir `pool/`)
- Transfer continut materiale din `pool/` catre sectiunea dorita
- Editare continut materiale
- ...

[Informatii generale carte](/booklab/api/edtb/edibi/?code={{ book_data.code }}){ .md-button .md-button--primary }

[...nxt Sectiuni carte (organizare carte)](/booklab/api/edtb/orgb/?code={{ book_data.code }}){ .md-button .md-button--primary }




{% endraw %}

