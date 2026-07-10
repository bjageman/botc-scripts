from django.contrib.postgres.operations import TrigramExtension
from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("scripts", "0046_script_imported_likes_script_imported_favourites"),
    ]

    operations = [
        TrigramExtension(),
    ]
