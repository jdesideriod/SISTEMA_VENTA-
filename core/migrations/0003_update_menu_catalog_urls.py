from django.db import migrations


def update_menu_catalog_urls(apps, schema_editor):
    MenuItem = apps.get_model('core', 'MenuItem')

    # Compatibilidad: en migrations el modelo retornado puede no exponer `all_objects`.
    # Usamos `objects` (filtra is_active=True automáticamente) porque estos items se cargan activos por seed.
    MenuItem.objects.filter(name='Categorías').update(
        url_name='catalog:categoria_list'
   
    )
    MenuItem.objects.filter(name='Productos').update(
        url_name='catalog:producto_list'
    )


def reverse_update_menu_catalog_urls(apps, schema_editor):
    MenuItem = apps.get_model('core', 'MenuItem')

    # Revertimos a vacío (los hijos del seed actual se cargan con url_name='')
    MenuItem.objects.filter(name='Categorías').update(url_name='')
    MenuItem.objects.filter(name='Productos').update(url_name='')


class Migration(migrations.Migration):
    dependencies = [
        ('core', '0002_seed_menu'),
    ]

    operations = [
        migrations.RunPython(update_menu_catalog_urls, reverse_update_menu_catalog_urls),
    ]

