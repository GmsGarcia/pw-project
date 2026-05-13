import os
from django.core.files import File
from portfolio.models import Project   # adaptar ao modelo

for obj in Project.objects.all():
    if obj.imagem and obj.imagem.name:   # adaptar o nome do campo (neste caso ‚ "imagem")
        local_path = obj.imagem.path    # adequar

        if os.path.exists(local_path):
            with open(local_path, 'rb') as f:
                obj.imagem.save(                         # adequar
                    os.path.basename(local_path),
                    File(f),
                    save=True
                )
            print(f"Migrado: {obj}")

